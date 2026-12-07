from app import app
from models import db, Workout, Exercise, WorkoutExercise
from datetime import date


with app.app_context():

    # Create exercises if they do not exist
    squat = Exercise.query.filter_by(name="Squats").first()

    if squat is None:
        squat = Exercise(
            name="Squats",
            category="Strength",
            equipment_needed=False
        )
        db.session.add(squat)

    pushup = Exercise.query.filter_by(name="Push-ups").first()

    if pushup is None:
        pushup = Exercise(
            name="Push-ups",
            category="Strength",
            equipment_needed=False
        )
        db.session.add(pushup)

    treadmill = Exercise.query.filter_by(name="Treadmill Running").first()

    if treadmill is None:
        treadmill = Exercise(
            name="Treadmill Running",
            category="Cardio",
            equipment_needed=True
        )
        db.session.add(treadmill)

    db.session.flush()

    # Create a workout if it does not exist
    workout = Workout.query.filter_by(
        date=date(2026, 12, 1),
        notes="Morning fitness session"
    ).first()

    if workout is None:
        workout = Workout(
            date=date(2026, 12, 1),
            duration_minutes=45,
            notes="Morning fitness session"
        )
        db.session.add(workout)
        db.session.flush()

    # Add exercises to the workout
    squat_added = WorkoutExercise.query.filter_by(
        workout_id=workout.id,
        exercise_id=squat.id
    ).first()

    if squat_added is None:
        squat_added = WorkoutExercise(
            workout_id=workout.id,
            exercise_id=squat.id,
            reps=12,
            sets=3
        )
        db.session.add(squat_added)

    pushup_added = WorkoutExercise.query.filter_by(
        workout_id=workout.id,
        exercise_id=pushup.id
    ).first()

    if pushup_added is None:
        pushup_added = WorkoutExercise(
            workout_id=workout.id,
            exercise_id=pushup.id,
            reps=15,
            sets=3
        )
        db.session.add(pushup_added)

    treadmill_added = WorkoutExercise.query.filter_by(
        workout_id=workout.id,
        exercise_id=treadmill.id
    ).first()

    if treadmill_added is None:
        treadmill_added = WorkoutExercise(
            workout_id=workout.id,
            exercise_id=treadmill.id,
            duration_seconds=600
        )
        db.session.add(treadmill_added)

    db.session.commit()

    print("Database seeded successfully!")
