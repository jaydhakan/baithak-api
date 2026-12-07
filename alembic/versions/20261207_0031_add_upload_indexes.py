"""add upload indexes

What and why: two indexes for the upload that ends a Kachuful game (p95 ~450 ms on the 5,000-game
load set against a 120 ms budget).
- `ix_activity_achievement_id`: `activity.achievement_id` cascades from `achievements` but had no
  index, so every un-earned achievement scanned the whole feed (~210 ms per delete).
- `ix_sikke_entries_bounty_game_earned_at` (partial, bounties only): the upload now reconciles
  only the ISO weeks it touched, reading that week's stored bounties.
Rollback: `alembic downgrade -1` drops both; the queries still work, scanning instead.

Revision ID: 0031
Revises: 0030
Create Date: 2026-12-07
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0031"
down_revision: str | None = "0030"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_index("ix_activity_achievement_id", "activity", ["achievement_id"])
    op.create_index(
        "ix_sikke_entries_bounty_game_earned_at",
        "sikke_entries",
        ["game", "earned_at"],
        postgresql_where=sa.text("kind = 'bounty'"),
    )


def downgrade() -> None:
    op.drop_index("ix_sikke_entries_bounty_game_earned_at", table_name="sikke_entries")
    op.drop_index("ix_activity_achievement_id", table_name="activity")
