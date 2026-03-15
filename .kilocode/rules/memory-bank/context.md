# Active Context: YatraBuddy - ML Travel Recommendation System

## Current State

**Application Status**: ✅ Live - Full-stack ML travel recommendation system

YatraBuddy now has:
- **Frontend**: Next.js web app with React (TypeScript)
- **Backend**: Python ML API with FastAPI

## Recently Completed

### Frontend (Next.js)
- [x] Built complete travel destination database (75+ destinations from Bangalore)
- [x] Created ML-style recommendation engine with hybrid scoring
- [x] Implemented 4-step onboarding quiz (group, budget, duration, interests)
- [x] Built destination cards with match scores, filters, and feedback
- [x] Added filter panel (distance, drive time, categories)
- [x] Implemented feedback system (thumbs up/down)
- [x] Applied dark theme travel aesthetic

### Backend (Python ML)
- [x] Created Python ML project structure
- [x] Built Content-Based Filtering (TF-IDF + Cosine Similarity)
- [x] Built Collaborative Filtering (SVD Matrix Factorization)
- [x] Created Hybrid Ensemble with weighted score fusion
- [x] Created FastAPI server with REST endpoints
- [x] Added model metadata and feedback endpoints

## Current Structure

### Frontend (`/src/`)
| File/Directory | Purpose |
|----------------|---------|
| `src/data/destinations.ts` | Destination database (75+ places) |
| `src/lib/recommendations.ts` | JS recommendation engine |
| `src/components/OnboardingQuiz.tsx` | 4-step preference quiz |
| `src/components/DestinationCard.tsx` | Recommendation cards |
| `src/components/FilterPanel.tsx` | Distance/category filters |
| `src/app/page.tsx` | Main app page |

### Backend (`/python-ml/`)
| File/Directory | Purpose |
|----------------|---------|
| `requirements.txt` | Python dependencies |
| `src/data/destinations.py` | Destination data loader |
| `src/models/content_based.py` | TF-IDF content filtering |
| `src/models/collaborative.py` | SVD collaborative filtering |
| `src/models/hybrid.py` | Hybrid ensemble model |
| `src/main.py` | FastAPI server |

## ML Architecture

### Content-Based Filtering
- TF-IDF vectorization on destination text features
- Cosine similarity between user profile and destinations
- Weighted scoring: content (35%) + budget (25%) + duration (20%) + group (20%)

### Collaborative Filtering
- SVD matrix factorization with 20 latent factors
- Synthetic user generation for cold-start
- User embeddings from group type + budget

### Hybrid Ensemble
- Weighted fusion: Content (45%) + Collab (30%) + Rating (15%) + Popularity (10%)
- Season-aware re-ranking
- Hidden gem bonus for lesser-known destinations

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Welcome message |
| `/health` | GET | Health check |
| `/recommendations` | POST | Get recommendations |
| `/destinations` | GET | List all destinations |
| `/destinations/{id}` | GET | Get destination details |
| `/model/info` | GET | Model metadata |
| `/metadata` | GET | Available options |
| `/feedback` | POST | Submit feedback |

## Tech Stack

### Frontend
- Next.js 16 with App Router
- TypeScript
- Tailwind CSS 4
- Bun package manager

### Backend (Python)
- FastAPI
- scikit-learn (TF-IDF, SVD)
- NumPy, Pandas
- SciPy (sparse matrices)

## Running the Backend

```bash
cd python-ml

# Install dependencies
pip install -r requirements.txt

# Run the server
python src/main.py

# Or with uvicorn
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## Session History

| Date | Changes |
|------|---------|
| Initial | Template created with base setup |
| Mar 15, 2026 | Built YatraBuddy MVP (Frontend) |
| Mar 15, 2026 | Added Python ML Backend with TF-IDF + SVD |

## Pending / Future

- [ ] Connect frontend to Python API
- [ ] Add real user data collection
- [ ] Add itinerary generator (Phase 2)
- [ ] Add LLM chatbot (Phase 2)
- [ ] Add OTA price integration
