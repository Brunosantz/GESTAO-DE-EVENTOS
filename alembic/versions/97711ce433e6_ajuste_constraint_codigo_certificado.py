"""ajuste constraint codigo certificado

Revision ID: 97711ce433e6
Revises: 8e12ef9a37a6
Create Date: 2026-11-30 21:06:47.649001
"""

from typing import Sequence, Union
from alembic import op

revision: str = "97711ce433e6"
down_revision: Union[str, Sequence[str], None] = "8e12ef9a37a6"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.drop_constraint(
        "certificados_codigo_key",
        "certificados",
        type_="unique"
    )


def downgrade() -> None:
    op.create_unique_constraint(
        "certificados_codigo_key",
        "certificados",
        ["codigo"]
    )