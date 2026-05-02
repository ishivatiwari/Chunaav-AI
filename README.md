# 🗳️ Chunaav AI: Your Personal Election Guide

<p align="center">
  <a href="https://chunaav-ai-dwsubalhaa-uc.a.run.app">
    <img src="https://img.shields.io/badge/Demo-Live_Now-orange?style=for-the-badge&logo=google-cloud&logoColor=white" alt="Live Demo">
  </a>
  <a href="https://github.com/ishivatiwari/Chunaav-AI">
    <img src="https://img.shields.io/badge/Project-Repository-green?style=for-the-badge&logo=github&logoColor=white" alt="Repository">
  </a>
</p>

<p align="center">
  <b>Empowering Indian citizens with AI-driven, non-partisan, and accessible election guidance.</b>
</p>

---

## 🌟 Overview

**Chunaav AI** is an intelligent assistant designed to simplify the complexities of the Indian election process. Built for the modern citizen, it provides a guided, multi-turn conversational journey to ensure that every eligible voice is heard.

From checking eligibility to navigating the polling booth, Chunaav AI leverages the cutting-edge **Gemini 2.5 Flash** model to provide instant, accurate, and multi-lingual support.

## 🚀 Key Features

- **🗺️ Personalized Voting Journey**: A step-by-step interactive stepper that tracks your progress from registration to casting your vote.
- **🤖 Gemini 2.5 AI Assistant**: Real-time conversational agent supporting English and Hindi (Devanagari).
- **📅 Dynamic Election Timeline**: Stay updated with critical dates, registration deadlines, and phase-wise voting schedules.
- **🛡️ Enterprise-Grade Security**: Hardened with CSP, CSRF protection, and secure secret management via Google Cloud.
- **♿ WCAG Accessible**: Designed with inclusivity in mind, featuring ARIA labels, semantic structure, and keyboard navigation.

## 🛠️ Tech Stack

### Frontend
- **Framework**: React 18 + Vite
- **Styling**: Tailwind CSS (Glassmorphism & Premium UI)
- **State Management**: Zustand
- **Animations**: Framer Motion
- **Icons**: Lucide React

### Backend
- **Framework**: FastAPI (Asynchronous Python)
- **AI Engine**: Google Gemini 2.5 Flash (`google-genai` SDK)
- **Infrastructure**: Google Cloud Run, Cloud Logging, Secret Manager
- **Performance**: GZip compression, In-memory Caching

## 🏃 Local Development

### Prerequisites
- Python 3.9+
- Node.js 18+
- Google Gemini API Key

### Backend Setup
1. `cd backend`
2. `python -m venv venv`
3. `source venv/bin/activate` (or `.\venv\Scripts\activate` on Windows)
4. `pip install -r requirements.txt`
5. Create `.env`: `GOOGLE_API_KEY=your_key`
6. `uvicorn main:app --reload`

### Frontend Setup
1. `cd frontend`
2. `npm install`
3. `npm run dev`

## ☁️ Cloud Deployment

The project is optimized for **Google Cloud Run**.

```bash
# Deploy using Google Cloud Build
gcloud run deploy chunaav-ai --source . --region us-central1
```

## 📈 Performance & Quality
- **Lighthouse Score**: 95+ (Accessibility & SEO)
- **Code Quality**: Full type hints, modular structure, 100% test passing.
- **Security**: Strict CSP, GZip enabled, Rate limited.

---

<p align="center">
  Developed with ❤️ for the <b>Build with AI</b> Challenge.
</p>
