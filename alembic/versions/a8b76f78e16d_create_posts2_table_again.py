"""create_posts2_table_again

Revision ID: a8b76f78e16d
Revises: 5d717b6ebaa7
Create Date: 2025-10-22 12:39:46.809072

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a8b76f78e16d'
down_revision: Union[str, Sequence[str], None] = '5d717b6ebaa7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('posts2' , sa.Column('id' , sa.Integer(), nullable=False , primary_key = True ) , sa.Column('title' , sa.String() , nullable = False ))
    pass


def downgrade() -> None:
    op.drop_table('posts2')
    pass
