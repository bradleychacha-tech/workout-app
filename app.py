from flask import Flask, request, jsonify
from flask_migrate import Migrate
from sqlalchemy.exc import IntegrityError

from models import db, Workout, Exercise, WorkoutExercise

from schemas import (
    WorkoutSchema,
    ExerciseSchema,
    WorkoutExerciseInputSchema
)


app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///workout.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

migrate = Migrate(app, db)


# Create schema objects
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_exercise_schema = WorkoutExerciseInputSchema()


# HOME ROUTE
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the Workout Application API"
    })


# GET ALL WORKOUTS
@app.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()

    return jsonify(workouts_schema.dump(workouts)), 200


# GET ONE WORKOUT
@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = db.session.get(Workout, id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    return jsonify(workout_schema.dump(workout)), 200


# CREATE A WORKOUT
@app.route("/workouts", methods=["POST"])
def create_workout():
    data = request.get_json() or {}

    try:
        workout_data = workout_schema.load(data)

        workout = Workout(
            date=workout_data["date"],
            duration_minutes=workout_data["duration_minutes"],
            notes=workout_data.get("notes")
        )

        db.session.add(workout)
        db.session.commit()

        return jsonify(workout_schema.dump(workout)), 201

    except Exception as error:
        db.session.rollback()

        from marshmallow import ValidationError

        if isinstance(error, ValidationError):
            return jsonify({"errors": error.messages}), 400

        if isinstance(error, IntegrityError):
            return jsonify({"error": "Invalid workout data"}), 400

        if isinstance(error, ValueError):
            return jsonify({"error": str(error)}), 400

        raise error


# DELETE A WORKOUT
@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = db.session.get(Workout, id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    db.session.delete(workout)
    db.session.commit()

    return jsonify({"message": "Workout deleted successfully"}), 200


# GET ALL EXERCISES
@app.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()

    return jsonify(exercises_schema.dump(exercises)), 200


# GET ONE EXERCISE
@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = db.session.get(Exercise, id)

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    return jsonify(exercise_schema.dump(exercise)), 200


# CREATE AN EXERCISE
@app.route("/exercises", methods=["POST"])
def create_exercise():
    data = request.get_json() or {}

    try:
        exercise_data = exercise_schema.load(data)

        exercise = Exercise(
            name=exercise_data["name"],
            category=exercise_data["category"],
            equipment_needed=exercise_data["equipment_needed"]
        )

        db.session.add(exercise)
        db.session.commit()

        return jsonify(exercise_schema.dump(exercise)), 201

    except Exception as error:
        db.session.rollback()

        from marshmallow import ValidationError

        if isinstance(error, ValidationError):
            return jsonify({"errors": error.messages}), 400

        if isinstance(error, IntegrityError):
            return jsonify({"error": "Exercise name already exists"}), 400

        if isinstance(error, ValueError):
            return jsonify({"error": str(error)}), 400

        raise error


# DELETE AN EXERCISE
@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = db.session.get(Exercise, id)

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    db.session.delete(exercise)
    db.session.commit()

    return jsonify({"message": "Exercise deleted successfully"}), 200


# ADD AN EXERCISE TO A WORKOUT
@app.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"]
)
def add_exercise_to_workout(workout_id, exercise_id):

    workout = db.session.get(Workout, workout_id)
    exercise = db.session.get(Exercise, exercise_id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    data = request.get_json() or {}

    try:
        details = workout_exercise_schema.load(data)

        workout_exercise = WorkoutExercise(
            workout_id=workout_id,
            exercise_id=exercise_id,
            reps=details.get("reps"),
            sets=details.get("sets"),
            duration_seconds=details.get("duration_seconds")
        )

        db.session.add(workout_exercise)
        db.session.commit()

        return jsonify({
            "message": "Exercise added to workout successfully",
            "id": workout_exercise.id,
            "workout_id": workout_id,
            "exercise_id": exercise_id,
            "reps": workout_exercise.reps,
            "sets": workout_exercise.sets,
            "duration_seconds": workout_exercise.duration_seconds
        }), 201

    except Exception as error:
        db.session.rollback()

        from marshmallow import ValidationError

        if isinstance(error, ValidationError):
            return jsonify({"errors": error.messages}), 400

        if isinstance(error, IntegrityError):
            return jsonify({
                "error": "This exercise is already in the workout or the data is invalid"
            }), 400

        if isinstance(error, ValueError):
            return jsonify({"error": str(error)}), 400

        raise error


if __name__ == "__main__":
    app.run(debug=True)
