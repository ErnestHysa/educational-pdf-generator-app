# Educational PDF Generator

The Educational PDF Generator is a full-stack web application that empowers users to create engaging, interactive, and customized educational materials for children, with a special focus on accommodating special educational needs (SEN).

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Frontend Components](#frontend-components)
- [Setup and Installation](#setup-and-installation)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Custom Lesson Generation**: Create lessons on any topic, tailored to specific age groups.
- **Interactive Activities**: Automatically generate quizzes, matching games, riddles, and more.
- **SEN Optimization**: Content can be optimized for children with ADHD, autism, and other special educational needs.
- **PDF Export**: Download lessons as print-ready PDF files.
- **User Management**: A simple user system for managing content creators.

## Project Structure

The project is a monorepo with a backend and frontend:

- `backend/`: A Python Flask application that serves the API and handles the core logic of lesson generation.
- `frontend/`: A React-based single-page application that provides a user-friendly interface for creating lessons.

## API Endpoints

The backend exposes a RESTful API for managing users and lessons.

| Method | Endpoint                    | Description                                |
|--------|-----------------------------|--------------------------------------------|
| GET    | `/api/users`                | Retrieve a list of all users.              |
| POST   | `/api/users`                | Create a new user.                         |
| GET    | `/api/users/<id>`           | Retrieve a single user by their ID.        |
| PUT    | `/api/users/<id>`           | Update a user's information.               |
| DELETE | `/api/users/<id>`           | Delete a user.                             |
| POST   | `/api/generate-lesson`      | Start the lesson generation process.       |
| GET    | `/api/lesson-status/<id>`   | Get the status of a lesson generation.     |
| GET    | `/api/download/<id>`        | Download a generated lesson as a PDF.      |
| GET    | `/api/preview/<id>`         | Get a JSON preview of a generated lesson.  |

## Frontend Components

The frontend is built with React and is composed of several key components:

- **`App.jsx`**: The main application component that manages state and routing.
- **`LessonForm.jsx`**: A form for users to input the parameters for their desired lesson.
- **`ProgressIndicator.jsx`**: A component that displays the progress of the lesson generation.
- **`LessonResult.jsx`**: A component that shows the results of the lesson generation and provides download/preview options.

## Setup and Installation

### Prerequisites

- Python 3.8+
- Node.js (LTS version)
- `pnpm` package manager

### Backend

1.  Navigate to the `backend` directory:
    ```bash
    cd backend
    ```
2.  Create and activate a virtual environment:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  Install the required packages:
    ```bash
    pip install -r requirements.txt
    ```
4.  Run the backend server:
    ```bash
    python src/main.py
    ```

### Frontend

1.  Navigate to the `frontend` directory:
    ```bash
    cd frontend
    ```
2.  Install the dependencies:
    ```bash
    pnpm install
    ```
3.  Run the frontend development server:
    ```bash
    pnpm dev
    ```

## Usage

Once both the backend and frontend servers are running, you can access the application in your browser at `http://localhost:5173`. From there, you can use the form to generate a new educational lesson.

## Contributing

Contributions are welcome! Please fork the repository and open a pull request with your changes.

## License

This project is licensed under the MIT License.
