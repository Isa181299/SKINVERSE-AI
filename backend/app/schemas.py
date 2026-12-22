from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class RegisterRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: EmailStr
    password: str = Field(min_length=10, max_length=128)


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class UserResponse(BaseModel):
    id: str
    email: EmailStr
    created_at: datetime


class AccountDeleteRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    password: str = Field(min_length=1, max_length=128)


class AuthMessage(BaseModel):
    authenticated: bool
    message: str


class ProfileCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    consent_to_storage: Literal[True]
    goal: Literal["hydration", "texture", "tone", "simple", "learn"]
    skin_feel: Literal["dry", "oily", "combination", "balanced", "unsure"]
    sensitivity: Literal["often", "sometimes", "rarely", "unsure"]
    routine: Literal["none", "basic", "regular"]


class ProfileCreated(BaseModel):
    profile_id: str
    access_token: str
    expires_at: datetime
    message: str = Field(
        default="Profile saved. Keep the access token private to delete this profile."
    )


class ProfileDeleted(BaseModel):
    deleted: bool
    message: str


class RecommendationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    locale: Literal["en", "es"] = "es"
    goal: Literal["hydration", "texture", "tone", "simple", "learn"]
    skin_feel: Literal["dry", "oily", "combination", "balanced", "unsure"]
    sensitivity: Literal["often", "sometimes", "rarely", "unsure"]
    routine: Literal["none", "basic", "regular"]


class SelectionSource(BaseModel):
    name: str
    url: str
    reviewed_at: str


class RoutineRecommendation(BaseModel):
    step: str
    timing: Literal["morning", "evening", "both"]
    title: str
    reason: str
    guidance: str
    selection_criteria: str
    criterion_id: str
    selection_sources: list[SelectionSource]
    knowledge_reviewed_at: str
    selection_limitations: str


class RecommendationResponse(BaseModel):
    title: str
    summary: str
    recommendations: list[RoutineRecommendation]
    safety_note: str
