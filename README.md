# Expense Tracker API

A lightweight, RESTful API built with Flask and SQLAlchemy for tracking personal expenses. This project demonstrates backend development fundamentals, including database modeling, CRUD operations, and API routing.

## Features
- **Add Expenses**: POST endpoint to store title, amount, and category.
- **View Expenses**: GET endpoint to retrieve all saved expenses in JSON format.
- **Data Persistence**: Uses SQLite to ensure data remains saved between sessions.

## Tech Stack
- **Language**: Python 3
- **Framework**: Flask
- **Database**: SQLite (via SQLAlchemy)

## Architecture Overview
The application follows a standard RESTful architecture, separating concerns into models, application logic, and data storage.

[Image of client-server architecture diagram]

## Setup Instructions

1.  **Clone the repository**:
    ```bash
    git clone [your-repository-url]
    cd expense-tracker-api
    ```

2.  **Install dependencies**:
    ```bash
    pip install flask flask-sqlalchemy requests
    ```

3.  **Run the application**:
    ```bash
    python app.py
    ```

## API Endpoints
- `GET /expenses`: Returns a JSON list of all expenses.
- `POST /add`: Accepts JSON data to add a new expense.

## Project Evidence
- **API Functional Output**: A browser returning JSON data from the `/expenses` endpoint.
- **Terminal Status**: The development server running and listening for requests.