"""
YatraBuddy ML API Server

FastAPI server for serving travel recommendations
using the hybrid recommendation system.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import json
from datetime import datetime

from models.hybrid import HybridRecommender, create_recommender
from data.destinations import (
    get_all_destinations,
    CATEGORIES,
    BUDGET_TIERS,
    GROUP_TYPES,
    INTERESTS,
    get_season
)

# Initialize FastAPI app
app = FastAPI(
    title="YatraBuddy ML API",
    description="AI-Powered Travel Recommendation System API",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize recommender (global)
recommender: Optional[HybridRecommender] = None


# Pydantic models for request/response
class RecommendationRequest(BaseModel):
    user_type: str = Field(..., description="solo/couple/family/friends")
    budget_tier: str = Field(..., description="budget/moderate/premium/luxury")
    duration: str = Field(..., description="weekend/3days/week")
    interests: List[str] = Field(default_factory=list, description="User interests")
    n_recommendations: int = Field(default=5, ge=1, le=20)
    exclude_destinations: List[str] = Field(default_factory=list)
    include_hidden_gems: bool = Field(default=True)


class Destination(BaseModel):
    id: str
    name: str
    description: str
    distance_km: float
    drive_time_hours: float
    categories: List[str]
    budget_tier: str
    best_season: List[str]
    rating: float
    review_count: int
    avg_hotel_price: int
    activities: List[str]
    kid_friendly: int
    safety_score: int
    highlights: List[str]
    state: str


class RecommendationResponse(BaseModel):
    destination_id: str
    destination_name: str
    state: str
    distance_km: float
    drive_time_hours: float
    categories: List[str]
    budget_tier: str
    avg_hotel_price: int
    rating: float
    review_count: int
    highlights: List[str]
    description: str
    image_url: str
    kid_friendly: int
    safety_score: int
    match_percentage: int
    final_score: float
    content_score: float
    collab_score: float
    rating_score: float
    popularity_score: float
    season_bonus: float


class ModelInfo(BaseModel):
    content_weight: float
    collab_weight: float
    rating_weight: float
    popularity_weight: float
    current_season: str
    n_destinations: int
    is_trained: bool


# Startup event
@app.on_event("startup")
async def startup_event():
    """Initialize the recommender on startup"""
    global recommender
    print("\n" + "=" * 60)
    print("🚀 Starting YatraBuddy ML API Server")
    print("=" * 60)
    
    try:
        recommender = create_recommender()
        print("\n✅ Recommender initialized successfully!")
    except Exception as e:
        print(f"\n❌ Error initializing recommender: {e}")
        raise


# Health check
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to YatraBuddy ML API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "recommender_ready": recommender is not None and recommender.is_trained
    }


# Get recommendations
@app.post("/recommendations", response_model=List[RecommendationResponse])
async def get_recommendations(request: RecommendationRequest):
    """
    Get personalized travel recommendations
    
    Send user preferences and get AI-powered destination recommendations.
    """
    if not recommender or not recommender.is_trained:
        raise HTTPException(status_code=503, detail="Recommender not initialized")
    
    # Validate inputs
    if request.user_type not in ["solo", "couple", "family", "friends"]:
        raise HTTPException(status_code=400, detail="Invalid user_type")
    
    if request.budget_tier not in ["budget", "moderate", "premium", "luxury"]:
        raise HTTPException(status_code=400, detail="Invalid budget_tier")
    
    if request.duration not in ["weekend", "3days", "week"]:
        raise HTTPException(status_code=400, detail="Invalid duration")
    
    # Get recommendations
    try:
        results = recommender.recommend(
            user_type=request.user_type,
            budget_tier=request.budget_tier,
            duration=request.duration,
            interests=request.interests,
            n_recommendations=request.n_recommendations,
            exclude_dests=request.exclude_destinations,
            include_hidden_gems=request.include_hidden_gems
        )
        
        # Convert to response format
        recommendations = []
        for r in results:
            recommendations.append(RecommendationResponse(
                destination_id=r["destination_id"],
                destination_name=r["destination_name"],
                state=r["state"],
                distance_km=r["distance_km"],
                drive_time_hours=r["drive_time_hours"],
                categories=r["categories"],
                budget_tier=r["budget_tier"],
                avg_hotel_price=r["avg_hotel_price"],
                rating=r["rating"],
                review_count=r["review_count"],
                highlights=r["highlights"],
                description=r["description"],
                image_url=r.get("image_url", ""),
                kid_friendly=r["kid_friendly"],
                safety_score=r["safety_score"],
                match_percentage=r["match_percentage"],
                final_score=r["final_score"],
                content_score=r["content_score"],
                collab_score=r["collab_score"],
                rating_score=r["rating_score"],
                popularity_score=r["popularity_score"],
                season_bonus=r["season_bonus"]
            ))
        
        return recommendations
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating recommendations: {str(e)}")


# Get all destinations
@app.get("/destinations", response_model=List[Destination])
async def get_destinations(category: Optional[str] = None):
    """Get all available destinations, optionally filtered by category"""
    destinations = get_all_destinations()
    
    if category:
        destinations = [d for d in destinations if category in d["categories"]]
    
    return [Destination(
        id=d["id"],
        name=d["name"],
        description=d["description"],
        distance_km=d["distance_km"],
        drive_time_hours=d["drive_time_hours"],
        categories=d["categories"],
        budget_tier=d["budget_tier"],
        best_season=d["best_season"],
        rating=d["rating"],
        review_count=d["review_count"],
        avg_hotel_price=d["avg_hotel_price"],
        activities=d["activities"],
        kid_friendly=d["kid_friendly"],
        safety_score=d["safety_score"],
        highlights=d["highlights"],
        state=d["state"]
    ) for d in destinations]


# Get single destination
@app.get("/destinations/{dest_id}")
async def get_destination(dest_id: str):
    """Get details of a specific destination"""
    destinations = get_all_destinations()
    
    for d in destinations:
        if d["id"] == dest_id:
            return d
    
    raise HTTPException(status_code=404, detail="Destination not found")


# Get model info
@app.get("/model/info", response_model=ModelInfo)
async def get_model_info():
    """Get information about the trained models"""
    if not recommender:
        raise HTTPException(status_code=503, detail="Recommender not initialized")
    
    info = recommender.get_model_info()
    return ModelInfo(**info)


# Get metadata
@app.get("/metadata")
async def get_metadata():
    """Get metadata about available options"""
    return {
        "categories": CATEGORIES,
        "budget_tiers": BUDGET_TIERS,
        "group_types": GROUP_TYPES,
        "interests": INTERESTS,
        "current_season": get_season()
    }


# Feedback endpoint
class FeedbackRequest(BaseModel):
    destination_id: str
    user_type: str
    budget_tier: str
    liked: bool


@app.post("/feedback")
async def submit_feedback(feedback: FeedbackRequest):
    """
    Submit feedback for a recommendation
    
    This can be used to improve future recommendations.
    In production, this would store feedback in a database.
    """
    # In production, store this in a database
    print(f"Feedback received: {feedback.destination_id} - {'liked' if feedback.liked else 'disliked'}")
    
    return {
        "status": "success",
        "message": "Feedback recorded",
        "destination_id": feedback.destination_id,
        "liked": feedback.liked
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
