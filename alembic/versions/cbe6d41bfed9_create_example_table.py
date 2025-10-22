"""create example table 

Revision ID: cbe6d41bfed9
Revises: 
Create Date: 2025-10-22 11:32:52.736519

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cbe6d41bfed9'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('example' , sa.Column('id' , sa.Integer(), nullable=False , primary_key = True ) , sa.Column('title' , sa.String() , nullable = False ))
    pass


def downgrade() -> None:
   op.drop_table('example')
   pass

