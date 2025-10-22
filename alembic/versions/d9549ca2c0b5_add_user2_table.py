"""add user2 table

Revision ID: d9549ca2c0b5
Revises: 33164fff3a4a
Create Date: 2025-10-22 12:13:34.263766

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd9549ca2c0b5'
down_revision: Union[str, Sequence[str], None] = '33164fff3a4a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('users2' , sa.Column('id' , sa.Integer() , nullable=False), 
                    sa.Column('email' , sa.String() , nullable= False) , 
                    sa.Column('password' , sa.String() , nullable = False ) , 
                    sa.PrimaryKeyConstraint('id') ,
                     sa.UniqueConstraint('email') )
    
    pass


def downgrade() -> None:
    op.drop_table('users2')
    pass
