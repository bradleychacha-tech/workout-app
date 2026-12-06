from marshmallow import Schema, fields, validates, validates_schema, ValidationError, validate


# Basic exercise information
class ExerciseSimpleSchema(Schema):
    id = fields.Int()
    name = fields.Str()
    category = fields.Str()
    equipment_needed = fields.Bool()


# Basic workout information
class WorkoutSimpleSchema(Schema):
    id = fields.Int()
    date = fields.Date()
    duration_minutes = fields.Int()
    notes = fields.Str(allow_none=True)


# Information about an exercise inside a workout
class WorkoutExerciseForWorkoutSchema(Schema):
    id = fields.Int()
    reps = fields.Int(allow_none=True)
    sets = fields.Int(allow_none=True)
    duration_seconds = fields.Int(allow_none=True)

    exercise = fields.Nested(ExerciseSimpleSchema)


# Information about a workout inside an exercise
class WorkoutExerciseForExerciseSchema(Schema):
    id = fields.Int()
    reps = fields.Int(allow_none=True)
    sets = fields.Int(allow_none=True)
    duration_seconds = fields.Int(allow_none=True)

    workout = fields.Nested(WorkoutSimpleSchema)


# Schema used when creating exercises
class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)

    name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    category = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    equipment_needed = fields.Bool(required=True)

    workout_exercises = fields.Nested(
        WorkoutExerciseForExerciseSchema,
        many=True,
        dump_only=True
    )

    @validates("name")
    def validate_name(self, value, **kwargs):
        if not value.strip():
            raise ValidationError("Exercise name cannot be empty")

    @validates("category")
    def validate_category(self, value, **kwargs):
        if not value.strip():
            raise ValidationError("Exercise category cannot be empty")


# Schema used when creating workouts
class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)

    date = fields.Date(required=True)
    duration_minutes = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )
    notes = fields.Str(allow_none=True)

    workout_exercises = fields.Nested(
        WorkoutExerciseForWorkoutSchema,
        many=True,
        dump_only=True
    )


# Schema used when adding an exercise to a workout
class WorkoutExerciseInputSchema(Schema):
    reps = fields.Int(allow_none=True, validate=validate.Range(min=1))
    sets = fields.Int(allow_none=True, validate=validate.Range(min=1))
    duration_seconds = fields.Int(
        allow_none=True,
        validate=validate.Range(min=1)
    )

    @validates_schema
    def validate_details(self, data, **kwargs):
        if all(
            data.get(field) is None
            for field in ("reps", "sets", "duration_seconds")
        ):
            raise ValidationError(
                "Provide at least one of reps, sets or duration_seconds"
            )
