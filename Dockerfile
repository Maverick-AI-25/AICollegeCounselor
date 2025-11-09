# Use the official Python image.
# https://hub.docker.com/_/python
FROM python:3.12-slim

# Set the working directory to /app
WORKDIR /app

# Copy the backend code and requirements file to the container
COPY backend/ /app/backend

# Install the dependencies
RUN pip install --no-cache-dir -r /app/backend/requirements.txt

# Expose the port that the app runs on
EXPOSE 8000

# Run the application
CMD ["uvicorn", "backend.aic_agent.main:app", "--host", "0.0.0.0", "--port", "8000"]
