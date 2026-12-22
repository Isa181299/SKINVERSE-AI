"""Add user accounts and optional ownership for skin profiles.

Revision ID: 20261222_01
Revises:
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy import inspect

revision = "20261222_01"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    bind = op.get_bind()
    inspector = inspect(bind)
    tables = inspector.get_table_names()

    if "users" not in tables:
        op.create_table(
            "users",
            sa.Column("id", sa.String(length=36), primary_key=True),
            sa.Column("email", sa.String(length=254), nullable=False),
            sa.Column("password_hash", sa.String(length=255), nullable=False),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        )
        op.create_index("ix_users_email", "users", ["email"], unique=True)

    inspector = inspect(bind)
    if "skin_profiles" not in inspector.get_table_names():
        op.create_table(
            "skin_profiles",
            sa.Column("id", sa.String(length=36), primary_key=True),
            sa.Column("access_token_hash", sa.String(length=64), nullable=False),
            sa.Column("goal", sa.String(length=32), nullable=False),
            sa.Column("skin_feel", sa.String(length=32), nullable=False),
            sa.Column("sensitivity", sa.String(length=32), nullable=False),
            sa.Column("routine", sa.String(length=32), nullable=False),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        )

    profile_columns = {column["name"] for column in inspect(bind).get_columns("skin_profiles")}
    if "user_id" not in profile_columns:
        with op.batch_alter_table("skin_profiles") as batch_op:
            batch_op.add_column(sa.Column("user_id", sa.String(length=36), nullable=True))
            batch_op.create_foreign_key(
                "fk_skin_profiles_user_id_users",
                "users",
                ["user_id"],
                ["id"],
                ondelete="SET NULL",
            )
    indexes = {index["name"] for index in inspect(bind).get_indexes("skin_profiles")}
    if "ix_skin_profiles_user_id" not in indexes:
        op.create_index("ix_skin_profiles_user_id", "skin_profiles", ["user_id"])


def downgrade():
    bind = op.get_bind()
    inspector = inspect(bind)
    if "skin_profiles" in inspector.get_table_names():
        indexes = {index["name"] for index in inspector.get_indexes("skin_profiles")}
        if "ix_skin_profiles_user_id" in indexes:
            op.drop_index("ix_skin_profiles_user_id", table_name="skin_profiles")
        constraints = inspector.get_foreign_keys("skin_profiles")
        for constraint in constraints:
            if constraint.get("name") == "fk_skin_profiles_user_id_users":
                with op.batch_alter_table("skin_profiles") as batch_op:
                    batch_op.drop_constraint("fk_skin_profiles_user_id_users", type_="foreignkey")
                    batch_op.drop_column("user_id")
    if "users" in inspector.get_table_names():
        op.drop_index("ix_users_email", table_name="users")
        op.drop_table("users")
