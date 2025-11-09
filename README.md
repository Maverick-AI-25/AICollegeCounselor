# AI College Counselor

The AI College Counselor is a multi-agent AI guidance tool for high school students. It provides personalized guidance on the college application process, from building a 4-year strategic profile to writing essays and preparing for interviews.

## System Architecture

The application is built with the following technologies:

*   **Backend:** Google Agent Development Kit (ADK)
*   **Frontend:** React, Material-UI
*   **Database:** Firestore
*   **Authentication:** Firebase Authentication
*   **Payments:** Stripe

The backend consists of a set of AI agents built with the Google ADK. These agents are served by a FastAPI server. The frontend is a React application that interacts with the backend through a RESTful API.

## Setup and Installation

To set up and run the application locally, follow these steps:

1.  **Clone the repository:**
    ```
    git clone https://github.com/Maverick-AI-25/AICollegeCounselor.git
    ```
2.  **Set up the backend:**
    *   Create a Python virtual environment:
        ```
        python3 -m venv backend/.venv
        ```
    *   Activate the virtual environment:
        ```
        source backend/.venv/bin/activate
        ```
    *   Install the required packages:
        ```
        pip install -r backend/requirements.txt
        ```
    *   Set up your Firebase project and download a service account key.
    *   Set the `GOOGLE_APPLICATION_CREDENTIALS` environment variable to the path of your service account key.
    *   Set your Stripe API keys as environment variables.
3.  **Set up the frontend:**
    *   Install the required packages:
        ```
        npm install --prefix frontend
        ```
    *   Set up your Firebase project and add your Firebase configuration to `frontend/src/firebase.js`.
    *   Set your Stripe publishable key in `frontend/src/App.js`.
4.  **Run the application:**
    *   Start the backend server:
        ```
        uvicorn backend.aic_agent.main:app --host 0.0.0.0 --port 8000 --reload
        ```
    *   Start the frontend server:
        ```
        npm start --prefix frontend
        ```

## API Documentation

The backend API is documented using Swagger UI. To access the documentation, start the backend server and navigate to `http://localhost:8000/docs`.

## Admin Dashboard

The Admin Dashboard allows administrators to manage users and subscriptions, and to use the admin-only essay generator. To access the Admin Dashboard, you will need to be authenticated as an admin user.
