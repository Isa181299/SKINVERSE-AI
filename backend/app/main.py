import asyncio
import hashlib
import hmac
import os
import secrets
from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone
from uuid import uuid4

from fastapi import Depends, FastAPI, Header, HTTPException, Query, Request, Response, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .catalog import CatalogueProduct, Market, ProductCategory, list_catalogue_products
from .auth import (
    clear_auth_cookie,
    get_current_user,
    hash_password,
    set_auth_cookie,
    verify_password,
)
from .database import Base, SessionLocal, engine, get_db
from .models import SkinProfile, User
from .recommendations import build_recommendations
from .schemas import (
    AccountDeleteRequest,
    AuthMessage,
    LoginRequest,
    ProfileCreate,
    ProfileCreated,
    ProfileDeleted,
    RegisterRequest,
    RecommendationRequest,
    RecommendationResponse,
    UserResponse,
)


async def purge_expired_profiles():
    while True:
        with SessionLocal() as db:
            db.execute(
                delete(SkinProfile).where(
                    SkinProfile.expires_at < datetime.now(timezone.utc)
                )
            )
            db.commit()
        await asyncio.sleep(3600)


@asynccontextmanager
async def lifespan(_: FastAPI):
    # Alembic migrations must be applied before deployment.
    Base.metadata.create_all(bind=engine)
    cleanup_task = asyncio.create_task(purge_expired_profiles())
    try:
        yield
    finally:
        cleanup_task.cancel()
        try:
            await cleanup_task
        except asyncio.CancelledError:
            pass


app = FastAPI(
    title="SKINVERSE AI API",
    description="API for skincare education and personalization. Not a medical diagnostic service.",
    version="0.3.0",
)

allowed_origins = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["Content-Type", "X-Profile-Token"],
)

@app.middleware("http")
async def enforce_browser_origin(request: Request, call_next):
    if request.method in {"POST", "PUT", "PATCH", "DELETE"}:
        origin = request.headers.get("origin")
        if origin and origin not in allowed_origins:
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content={"detail": "Request origin is not allowed."},
            )
    return await call_next(request)


@app.get("/health", tags=["system"])
async def health_check():
    return {"status": "ok", "service": "skinverse-api", "version": "0.3.0"}


@app.get("/api/v1", tags=["system"])
async def api_root():
    return {
        "name": "SKINVERSE AI",
        "status": "account-authentication-prototype",
        "message": "Skincare education and personalization API",
        "medical_diagnosis": False,
    }


@app.post(
    "/api/v1/auth/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["authentication"],
)
def register(
    payload: RegisterRequest,
    response: Response,
    db: Session = Depends(get_db),
):
    email = str(payload.email).strip().lower()
    if db.scalar(select(User).where(User.email == email)):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists.",
        )
    user = User(
        id=str(uuid4()),
        email=email,
        password_hash=hash_password(payload.password),
    )
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists.",
        )
    db.refresh(user)
    set_auth_cookie(response, user.id)
    return user


@app.post(
    "/api/v1/auth/login",
    response_model=UserResponse,
    tags=["authentication"],
)
def login(
    payload: LoginRequest,
    response: Response,
    db: Session = Depends(get_db),
):
    email = str(payload.email).strip().lower()
    user = db.scalar(select(User).where(User.email == email))
    if user is None or not verify_password(payload.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email or password is incorrect.",
        )
    set_auth_cookie(response, user.id)
    return user


@app.get("/api/v1/auth/me", response_model=UserResponse, tags=["authentication"])
def current_account(request: Request, db: Session = Depends(get_db)):
    return get_current_user(request, db)


@app.post("/api/v1/auth/logout", response_model=AuthMessage, tags=["authentication"])
def logout(response: Response):
    clear_auth_cookie(response)
    return AuthMessage(authenticated=False, message="You have been signed out.")


@app.get("/api/v1/auth/export", tags=["authentication"])
def export_account(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    profiles = db.scalars(
        select(SkinProfile)
        .where(SkinProfile.user_id == user.id)
        .order_by(SkinProfile.created_at.desc())
    ).all()
    return {
        "account": {"id": user.id, "email": user.email, "created_at": user.created_at},
        "skin_profiles": [
            {
                "profile_id": profile.id,
                "goal": profile.goal,
                "skin_feel": profile.skin_feel,
                "sensitivity": profile.sensitivity,
                "routine": profile.routine,
                "created_at": profile.created_at,
                "expires_at": profile.expires_at,
            }
            for profile in profiles
        ],
    }


@app.delete("/api/v1/auth/me", response_model=AuthMessage, tags=["authentication"])
def delete_account(
    payload: AccountDeleteRequest,
    request: Request,
    response: Response,
    db: Session = Depends(get_db),
):
    user = get_current_user(request, db)
    if not verify_password(payload.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Password confirmation failed.",
        )
    db.execute(delete(SkinProfile).where(SkinProfile.user_id == user.id))
    db.delete(user)
    db.commit()
    clear_auth_cookie(response)
    return AuthMessage(authenticated=False, message="Your account and linked profile data have been deleted.")


@app.get("/api/v1/profiles/me", tags=["profiles"])
def my_profile(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    profile = db.scalar(
        select(SkinProfile)
        .where(SkinProfile.user_id == user.id)
        .order_by(SkinProfile.created_at.desc())
    )
    if profile is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No profile found.")
    return {
        "profile_id": profile.id,
        "goal": profile.goal,
        "skin_feel": profile.skin_feel,
        "sensitivity": profile.sensitivity,
        "routine": profile.routine,
        "expires_at": profile.expires_at,
    }


@app.post(
    "/api/v1/recommendations",
    response_model=RecommendationResponse,
    tags=["recommendations"],
)
def get_recommendations(payload: RecommendationRequest):
    """Return explainable, non-diagnostic routine education from stated preferences."""
    return build_recommendations(payload.model_dump())


@app.get(
    "/api/v1/catalogue",
    response_model=list[CatalogueProduct],
    tags=["catalogue"],
)
def get_catalogue(
    market: Market | None = None,
    category: ProductCategory | None = None,
    q: str | None = Query(default=None, max_length=100),
    limit: int = Query(default=24, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    """List verified cosmetic products; pending and rejected records stay private."""
    products = list_catalogue_products(
        market=market,
        category=category,
        query=q,
        limit=limit,
        offset=offset,
    )
    return products


@app.post(
    "/api/v1/profiles",
    response_model=ProfileCreated,
    status_code=status.HTTP_201_CREATED,
    tags=["profiles"],
)
def create_profile(
    payload: ProfileCreate,
    request: Request,
    db: Session = Depends(get_db),
):
    now = datetime.now(timezone.utc)
    profile_id = str(uuid4())
    access_token = secrets.token_urlsafe(32)
    expires_at = now + timedelta(days=30)
    current_user = None
    if request.cookies.get("skinverse_access_token"):
        current_user = get_current_user(request, db)

    profile = SkinProfile(
        id=profile_id,
        user_id=current_user.id if current_user else None,
        access_token_hash=hashlib.sha256(access_token.encode("utf-8")).hexdigest(),
        goal=payload.goal,
        skin_feel=payload.skin_feel,
        sensitivity=payload.sensitivity,
        routine=payload.routine,
        created_at=now,
        expires_at=expires_at,
    )
    db.add(profile)
    db.commit()
    return ProfileCreated(
        profile_id=profile_id,
        access_token=access_token,
        expires_at=expires_at,
    )


@app.delete(
    "/api/v1/profiles/{profile_id}",
    response_model=ProfileDeleted,
    tags=["profiles"],
)
def delete_profile(
    profile_id: str,
    x_profile_token: str = Header(default="", alias="X-Profile-Token"),
    db: Session = Depends(get_db),
):
    profile = db.get(SkinProfile, profile_id)
    if profile is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profile not found.",
        )
    supplied_hash = hashlib.sha256(x_profile_token.encode("utf-8")).hexdigest()
    if not x_profile_token or not hmac.compare_digest(
        profile.access_token_hash, supplied_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid profile access token.",
        )
    db.delete(profile)
    db.commit()
    return ProfileDeleted(deleted=True, message="Your profile has been deleted.")
