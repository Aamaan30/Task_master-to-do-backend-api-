from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '1754651400_init'
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table(
        'users',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('email', sa.String(length=255), nullable=False, unique=True),
        sa.Column('password_hash', sa.String(length=255), nullable=False),
        sa.Column('is_active', sa.Boolean, nullable=False, server_default=sa.text('1')),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('(CURRENT_TIMESTAMP)'))
    )

    op.create_table(
        'todos',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('description', sa.String(length=2000)),
        sa.Column('is_completed', sa.Boolean, nullable=False, server_default=sa.text('0')),
        sa.Column('due_date', sa.DateTime(timezone=True)),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('(CURRENT_TIMESTAMP)')),
        sa.Column('owner_id', sa.Integer, sa.ForeignKey('users.id'), nullable=True),
    )

def downgrade() -> None:
    op.drop_table('todos')
    op.drop_table('users')
