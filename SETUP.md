# YatraBuddy - ML Travel Recommendation System

## Quick Setup

### 1. Frontend (Next.js)

```bash
# Create folder
mkdir yatrabuddy
cd yatrabuddy

# Initialize Next.js
npx create-next-app@latest frontend --typescript --tailwind --eslint --app

# Or using bun
bunx create-next-app@latest frontend --typescript --tailwind --eslint --app

cd frontend
```

Then copy these files:
- `src/app/page.tsx` - Main app
- `src/app/layout.tsx` - Layout  
- `src/app/globals.css` - Global styles
- `src/components/OnboardingQuiz.tsx` - Quiz component
- `src/components/DestinationCard.tsx` - Card component
- `src/components/FilterPanel.tsx` - Filter component
- `src/data/destinations.ts` - Destinations data
- `src/lib/recommendations.ts` - Recommendation logic

### 2. Backend (Python ML)

```bash
mkdir python-backend
cd python-backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn numpy pandas scikit-learn scipy pydantic python-multipart

# Create files:
# - src/main.py (FastAPI server)
# - src/models/content_based.py
# - src/models/collaborative.py
# - src/models/hybrid.py
# - src/data/destinations.py

# Run server
python -m uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## Project Structure

```
yatrabuddy/
├── frontend/                 # Next.js Frontend
│   ├── src/
│   │   ├── app/            # Pages
│   │   ├── components/     # React components
│   │   ├── data/           # Destination data
│   │   └── lib/            # Utilities
│   └── package.json
│
└── python-backend/         # Python ML Backend
    ├── src/
    │   ├── main.py         # FastAPI server
    │   ├── models/         # ML models
    │   └── data/           # Data loaders
    └── requirements.txt
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Health check |
| POST | /recommendations | Get recommendations |
| GET | /destinations | List destinations |
| GET | /model/info | Model info |

## Example Request

```json
POST /recommendations
{
  "user_type": "couple",
  "budget_tier": "moderate",
  "duration": "weekend",
  "interests": ["Nature & Scenic Views", "Coffee & Plantations"],
  "n_recommendations": 5
}
```
