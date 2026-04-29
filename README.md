🇮🇳 Chunaav AI Assistant

Chunaav AI is an intelligent, multi-agent AI platform designed to simplify the election process for citizens through interactive guidance, personalized journeys, and real-time assistance.

It transforms complex election procedures into clear, step-by-step actions, making democratic participation more accessible for everyone.

🚀 Built with Agentic AI, powered by Google Gemini, and deployed on Google Cloud Run.

✨ Key Features
🧭 Personalized Voting Journey
Guided, step-by-step flow:
Eligibility → Registration → Documents → Voting
Progress tracking for a smooth user experience
Designed especially for first-time voters
🤖 AI-Powered Assistant
Ask questions in English or Hindi
Instant, contextual answers about:
Election process
Registration steps
Voting methods
Powered by advanced LLM (Gemini Pro)
📅 Smart Election Timeline
Track important events:
Registration deadlines
Voting dates
Helps users understand “What should I do next?”
🧠 How It Works

Chunaav AI uses a multi-agent architecture to deliver accurate and personalized guidance:

Conversation Agent → Understands user queries
Journey Agent → Creates personalized voting flows
Timeline Agent → Manages election schedules
Knowledge Agent → Retrieves structured election data (RAG)
Localization Agent → Supports multilingual interaction
🧰 Tech Stack
Frontend
React (Vite)
Tailwind CSS
Zustand (state management)
Framer Motion (animations)
Backend
FastAPI
LangChain (agent orchestration)
Google Gemini Pro (LLM)
DevOps & Cloud
Docker
Google Cloud Run
⚙️ Local Development Setup
🔹 Backend

Navigate to backend:

cd backend

Create virtual environment:

python -m venv venv
Activate environment:

Windows:

.\venv\Scripts\activate

Mac/Linux:

source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Create .env file inside backend:

GOOGLE_API_KEY=your_key_here

Run backend server:

uvicorn main:app --reload --port 8000
🔹 Frontend

Navigate to frontend:

cd frontend

Install dependencies:

npm install

Start development server:

npm run dev
🐳 Docker Setup

Run the entire application using Docker:

Create a .env file in root:

GOOGLE_API_KEY=your_key_here

Build and start services:

docker-compose up --build

Access the app:

http://localhost:8000
☁️ Google Cloud Run Deployment
1. Build Docker Image
docker build -t gcr.io/YOUR_PROJECT_ID/chunaav-ai .
2. Push Image
docker push gcr.io/YOUR_PROJECT_ID/chunaav-ai
3. Deploy to Cloud Run
gcloud run deploy chunaav-ai \
  --image gcr.io/YOUR_PROJECT_ID/chunaav-ai \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars="GOOGLE_API_KEY=your_api_key"
🧪 Example Use Cases
👤 First-time voter → Gets guided onboarding
⏰ Missed registration → Receives next steps
⚡ Quick query → Instant AI answers
🇮🇳 Hindi-speaking user → Localized assistance
🔒 Safety & Accuracy
Provides simplified election guidance
Encourages verification with official election sources
Designed to minimize misinformation
🚀 Future Enhancements
🔗 Integration with official election APIs
📍 State-wise real-time election data
🔔 Smart reminders & notifications
📱 Mobile application
📊 User analytics dashboard
🤝 Contributing

Contributions are welcome!

Fork the repository
Create a feature branch
Commit your changes
Open a Pull Request

👨‍💻 Author

Shiva Tiwari
AI Engineer | Agentic AI | Cloud Developer

⭐ Support the Project

If you found this useful:

⭐ Star the repository
🍴 Fork it
📢 Share it
💡 Final Note

Chunaav AI is more than just a chatbot — it’s a step toward making elections understandable, accessible, and user-friendly through AI.
