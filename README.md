# Chunaav AI Assistant

An intelligent, user-friendly platform that helps citizens understand the election process in a simple, interactive, and engaging way.

## Features
- **Personalized Voting Journey**: Guides you through Eligibility, Registration, Documents, and Voting.
- **AI Agent**: Ask questions in English or Hindi and get instant, accurate answers about the election process.
- **Smart Timeline**: Keep track of important election dates.

## Tech Stack
- **Frontend**: React, Vite, Tailwind CSS, Zustand, Framer Motion
- **Backend**: FastAPI, LangChain, Google Gemini Pro
- **Deployment**: Docker, Google Cloud Run

## Local Development Setup

### Backend
1. `cd backend`
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `.\venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
4. Install dependencies: `pip install -r requirements.txt`
5. Create a `.env` file in the `backend` directory and add your Google API key:
   ```
   GOOGLE_API_KEY=your_key_here
   ```
6. Run the server: `uvicorn main:app --reload --port 8000`

### Frontend
1. `cd frontend`
2. Install dependencies: `npm install`
3. Run the development server: `npm run dev`

## Docker Deployment
To run the full stack via Docker:
1. Ensure you have a `.env` file in the root directory with `GOOGLE_API_KEY`.
2. Run `docker-compose up --build`
3. The app will be available at `http://localhost:8000`

## Google Cloud Run Deployment
1. Build the image: `docker build -t gcr.io/YOUR_PROJECT_ID/chunaav-ai .`
2. Push the image: `docker push gcr.io/YOUR_PROJECT_ID/chunaav-ai`
3. Deploy to Cloud Run:
   ```bash
   gcloud run deploy chunaav-ai \
     --image gcr.io/YOUR_PROJECT_ID/chunaav-ai \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated \
     --set-env-vars="GOOGLE_API_KEY=your_api_key"
   ```
