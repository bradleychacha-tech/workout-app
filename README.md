# Workout Application Backend

## Project Description

This is a Flask REST API for a workout tracking application.

The application allows trainers to create workouts, manage exercises, and add exercises to different workouts.

It uses Flask, SQLAlchemy, SQLite, and Marshmallow.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite
- Pipenv

## Project Structure

- app.py - Contains the Flask application and API routes.
- models.py - Contains the database models and relationships.
- schemas.py - Handles serialization and validations.
- seed.py - Adds example data to the database.
- migrations/ - Contains database migration files.

## Installation Instructions

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Enter the project folder:

   cd workout-app

3. Install dependencies:

   pipenv install

4. Activate the virtual environment:

   pipenv shell

5. Initialize migrations:

   flask --app app db init

   Run this only when migrations have not already been created.

6. Create a migration:

   flask --app app db migrate -m "create workout tables"

7. Apply migrations:

   flask --app app db upgrade

8. Seed the database:

   python seed.py

## Running the Application

Run:

flask --app app run

The application will run at:

http://127.0.0.1:5000

## API Endpoints

### Workouts

| Method | Endpoint | Description |
|---|---|---|
| GET | /workouts | Get all workouts |
| GET | /workouts/<id> | Get one workout |
| POST | /workouts | Create a workout |
| DELETE | /workouts/<id> | Delete a workout |

### Exercises

| Method | Endpoint | Description |
|---|---|---|
| GET | /exercises | Get all exercises |
| GET | /exercises/<id> | Get one exercise |
| POST | /exercises | Create an exercise |
| DELETE | /exercises/<id> | Delete an exercise |

### Workout Exercises

| Method | Endpoint | Description |
|---|---|---|
| POST | /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises | Add an exercise to a workout |

## Validations

The application includes:

- Database table constraints.
- Model-level validations.
- Marshmallow schema validations.
- Prevention of duplicate exercises in the same workout.
- Validation of workout duration, reps, sets, and exercise details.

## Author

Bradley
