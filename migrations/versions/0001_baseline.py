"""Baseline: application metadata. Domain tables arrive in Step 3."""
import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None


def upgrade():
    op.create_table("app_meta", sa.Column("key", sa.String(64), primary_key=True),
                    sa.Column("value", sa.String(255), nullable=False))


def downgrade():
    op.drop_table("app_meta")
