"""add priority to tasks

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-12
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy import inspect

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = inspect(bind)
    columns = [c["name"] for c in inspector.get_columns("tasks")]

    if "priority" not in columns:
        op.add_column(
            "tasks",
            sa.Column(
                "priority",
                sa.String(20),
                nullable=False,
                server_default="normal",
            ),
        )


def downgrade() -> None:
    op.drop_column("tasks", "priority")