# Zenith Food AI 🚀

A next-gen, AI-first hyperlocal food delivery platform built with spatial computing and microservices.

## 🏗️ Architecture
- **Frontend**: Next.js 16 (App Router), TailwindCSS 4, Three.js (WebGL), Framer Motion.
- **Backend**: FastAPI Microservices (Auth, Order, Restaurant, AI Intelligence).
- **Data**: MongoDB (Primary), Redis (Cache), Kafka (Events).
- **AI**: Recommendation Engine, Demand Forecasting, Route Optimization.

## 🚀 Getting Started

### Prerequisites
- Docker & Docker Compose
- Node.js 18+
- Python 3.10+

### Step 1: Start Infrastructure (Recommended)
```bash
docker-compose up -d
```

### Step 2: Run Backend Services (Individual)
Navigate to each service in `backend/` and run:
```bash
uvicorn main:app --reload --port 800x
```

### Step 3: Run Frontend
```bash
cd frontend
npm install
npm run dev
```

## ✨ Key Features
- **Spatial Restaurant Explorer**: 3D interactive browsing of local eateries.
- **AI Mood Detection**: Predicts cravings based on time, weather, and history.
- **Holographic Menus**: 3D digitized food previews (coming soon).
- **Hyper-Route Optimization**: RL-based delivery window minimization.

---
**Zenith Food AI** - Built with Antigravity 🛸
