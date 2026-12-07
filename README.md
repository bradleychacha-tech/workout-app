# Workout Application Backend

## Description

This is a Flask API for managing workouts and exercises.

Users can create workouts, add exercises to workouts, view records, and delete them.

## Technologies Used

- Python
- Flask
- SQLAlchemy
- SQLite
- Marshmallow
- Pipenv

## Project Files

- `app.py` - Contains the API routes.
- `models.py` - Contains the database models.
- `schemas.py` - Handles data validation.
- `seed.py` - Adds sample data.
- `migrations/` - Contains database migration files.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/bradleychacha-tech/workout-app.git
```

2. Open the project folder:

```bash
cd workout-app
```

3. Install dependencies:

```bash
pipenv install
```

4. Activate the environment:

```bash
pipenv shell
```

## Database Setup

Run the following commands:

```bash
flask --app app db upgrade
```

Add sample data:

```bash
python seed.py
```

## Run the Application

```bash
flask --app app run
```

Open:

http://127.0.0.1:5000

## API Endpoints

### Workouts

| Method | Endpoint | Description |
|---|---|---|
| GET | `/workouts` | View all workouts |
| GET | `/workouts/<id>` | View one workout |
| POST | `/workouts` | Create a workout |
| DELETE | `/workouts/<id>` | Delete a workout |

### Exercises

| Method | Endpoint | Description |
|---|---|---|
| GET | `/exercises` | View all exercises |
| GET | `/exercises/<id>` | View one exercise |
| POST | `/exercises` | Create an exercise |
| DELETE | `/exercises/<id>` | Delete an exercise |

### Workout Exercises

| Method | Endpoint | Description |
|---|---|---|
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout |

## Validations

The application checks:
- Workout duration.
- Exercise details.
- Reps and sets.
- Duplicate exercises.
- Required information.

## Testing

You can test the API using Postman or curl.

## Author

Bradley