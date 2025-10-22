"""add content column to example table

Revision ID: 33164fff3a4a
Revises: cbe6d41bfed9
Create Date: 2025-10-22 12:00:28.417420

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '33164fff3a4a'
down_revision: Union[str, Sequence[str], None] = 'cbe6d41bfed9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() :
    op.add_column('example' , sa.Column('content' , sa.String() , nullable = False))

    pass


def downgrade() -> None:
    op.drop_column('example' , 'content')
    pass
