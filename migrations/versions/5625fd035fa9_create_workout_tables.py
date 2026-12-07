"""create workout tables

Revision ID: 5625fd035fa9
Revises: 
Create Date: 2026-12-06 23:58:38.339617

"""
from alembic import op
import sqlalchemy as sa


revision = '5625fd035fa9'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('exercises',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('name', sa.String(length=100), nullable=False),
    sa.Column('category', sa.String(length=100), nullable=False),
    sa.Column('equipment_needed', sa.Boolean(), nullable=False),
    sa.CheckConstraint('length(trim(category)) > 0', name='check_exercise_category'),
    sa.CheckConstraint('length(trim(name)) > 0', name='check_exercise_name'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('name', name='unique_exercise_name')
    )
    op.create_table('workouts',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('date', sa.Date(), nullable=False),
    sa.Column('duration_minutes', sa.Integer(), nullable=False),
    sa.Column('notes', sa.Text(), nullable=True),
    sa.CheckConstraint('duration_minutes > 0', name='check_workout_duration'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_table('workout_exercises',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('workout_id', sa.Integer(), nullable=False),
    sa.Column('exercise_id', sa.Integer(), nullable=False),
    sa.Column('reps', sa.Integer(), nullable=True),
    sa.Column('sets', sa.Integer(), nullable=True),
    sa.Column('duration_seconds', sa.Integer(), nullable=True),
    sa.CheckConstraint('duration_seconds IS NULL OR duration_seconds > 0', name='check_exercise_duration'),
    sa.CheckConstraint('reps IS NOT NULL OR sets IS NOT NULL OR duration_seconds IS NOT NULL', name='check_exercise_details'),
    sa.CheckConstraint('reps IS NULL OR reps > 0', name='check_reps'),
    sa.CheckConstraint('sets IS NULL OR sets > 0', name='check_sets'),
    sa.ForeignKeyConstraint(['exercise_id'], ['exercises.id'], ),
    sa.ForeignKeyConstraint(['workout_id'], ['workouts.id'], ),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('workout_id', 'exercise_id', name='unique_workout_exercise')
    )


def downgrade():
    op.drop_table('workout_exercises')
    op.drop_table('workouts')
    op.drop_table('exercises')
