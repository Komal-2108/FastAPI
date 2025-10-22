"""add foreign key to example table 

Revision ID: 5d717b6ebaa7
Revises: d9549ca2c0b5
Create Date: 2025-10-22 12:28:58.138989

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5d717b6ebaa7'
down_revision: Union[str, Sequence[str], None] = 'd9549ca2c0b5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts2' , sa.Column('owner_id' , sa.Integer() , nullable=False))
    op.create_foreign_key('posts2_users2_fk' , source_table="posts2" , referent_table="users2" , local_cols=['owner_id'] , remote_cols=['id'] , ondelete='CASCADE')
    pass


def downgrade() -> None:
    op.drop_constraint('posts2_users2_fk' , table_name="posts2")
    op.drop_column('posts2' , 'owner_id')
    pass
