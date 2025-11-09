#!/bin/bash

# Set your GCP project ID
PROJECT_ID="your-gcp-project-id"

# Set the name of your Cloud Run service
SERVICE_NAME="ai-college-counselor"

# Set the region for your Cloud Run service
REGION="us-central1"

# Build the frontend
npm install --prefix frontend
npm run build --prefix frontend

# Build the Docker image for the backend
docker build -t gcr.io/$PROJECT_ID/$SERVICE_NAME .

# Push the Docker image to Google Container Registry
docker push gcr.io/$PROJECT_ID/$SERVICE_NAME

# Deploy the Docker image to Cloud Run
gcloud run deploy $SERVICE_NAME \
  --image gcr.io/$PROJECT_ID/$SERVICE_NAME \
  --platform managed \
  --region $REGION \
  --allow-unauthenticated
