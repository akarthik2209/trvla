"""
Content-Based Filtering using TF-IDF and Cosine Similarity

This model recommends destinations based on user interests by:
1. Creating feature vectors from destination attributes
2. Building user profile from selected interests
3. Computing cosine similarity between user profile and destinations
"""

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict, Any
import pickle
from pathlib import Path

# Interest to category mapping
INTEREST_TO_CATEGORY = {
    "Nature & Scenic Views": ["hill_station", "lake", "nature", "waterfall"],
    "Adventure & Trekking": ["trekking", "adventure", "wildlife"],
    "Beach & Relaxation": ["beach", "lake"],
    "Heritage & History": ["heritage", "spiritual"],
    "Wildlife & Safari": ["wildlife", "nature"],
    "Spiritual & Temples": ["spiritual", "heritage"],
    "Coffee & Plantations": ["coffee"],
    "Waterfalls": ["waterfall", "nature"],
    "City & Shopping": ["city", "heritage"],
    "Offbeat & Hidden Gems": ["offbeat", "nature"],
}

# Group type to category preference weights
GROUP_TYPE_PREFERENCES = {
    "solo": {"trekking": 25, "offbeat": 30, "adventure": 25, "hill_station": 20, "beach": 15},
    "couple": {"hill_station": 25, "beach": 25, "nature": 20, "heritage": 15, "coffee": 20},
    "family": {"heritage": 30, "wildlife": 25, "hill_station": 15, "beach": 20, "lake": 15},
    "friends": {"beach": 25, "adventure": 30, "wildlife": 20, "hill_station": 15, "waterfall": 15},
}

# Budget tier to price range mapping
BUDGET_RANGES = {
    "budget": (0, 3000),
    "moderate": (3000, 6000),
    "premium": (6000, 10000),
    "luxury": (10000, float('inf')),
}

# Duration preferences (optimal distance ranges)
DURATION_RANGES = {
    "weekend": (0, 150),
    "3days": (100, 350),
    "week": (250, float('inf')),
}


class ContentBasedFilter:
    """
    Content-Based Filtering for Travel Recommendations
    
    Uses TF-IDF vectorization on destination text features
    and cosine similarity for matching.
    """
    
    def __init__(self):
        self.tfidf_vectorizer = None
        self.destination_vectors = None
        self.destinations_df = None
        self.is_trained = False
        
    def _create_destination_text(self, dest: Dict[str, Any]) -> str:
        """Create text representation of a destination for TF-IDF"""
        text_parts = [
            dest.get("description", ""),
            dest.get("name", ""),
            " ".join(dest.get("categories", [])),
            " ".join(dest.get("activities", [])),
            " ".join(dest.get("highlights", [])),
            dest.get("state", ""),
        ]
        return " ".join(text_parts)
    
    def _create_user_profile_text(self, interests: List[str], group_type: str) -> str:
        """Create text representation of user profile"""
        # Map interests to categories
        categories = []
        for interest in interests:
            if interest in INTEREST_TO_CATEGORY:
                categories.extend(INTEREST_TO_CATEGORY[interest])
        
        # Add group type preferences
        group_prefs = GROUP_TYPE_PREFERENCES.get(group_type, {})
        group_categories = list(group_prefs.keys())
        
        # Combine and repeat for higher weight
        text = " ".join(categories * 2 + group_categories * 3)
        return text
    
    def train(self, destinations: List[Dict[str, Any]]) -> None:
        """Train the content-based model"""
        print("Training Content-Based Filtering Model...")
        
        # Create DataFrame
        self.destinations_df = pd.DataFrame(destinations)
        
        # Create text features for each destination
        texts = [self._create_destination_text(dest) for dest in destinations]
        
        # Initialize TF-IDF Vectorizer
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=500,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=1,
            max_df=0.95
        )
        
        # Fit and transform destination texts
        self.destination_vectors = self.tfidf_vectorizer.fit_transform(texts)
        
        self.is_trained = True
        print(f"Trained on {len(destinations)} destinations")
        print(f"Feature dimension: {self.destination_vectors.shape[1]}")
    
    def predict(
        self,
        interests: List[str],
        group_type: str = "solo",
        budget_tier: str = "moderate",
        duration: str = "weekend",
        n_recommendations: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Get content-based recommendations
        
        Args:
            interests: List of user interests
            group_type: solo/couple/family/friends
            budget_tier: budget/moderate/premium/luxury
            duration: weekend/3days/week
            n_recommendations: Number of recommendations
            
        Returns:
            List of recommendations with scores
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        # Create user profile text
        user_profile_text = self._create_user_profile_text(interests, group_type)
        
        # Transform user profile
        user_vector = self.tfidf_vectorizer.transform([user_profile_text])
        
        # Calculate cosine similarity
        similarities = cosine_similarity(user_vector, self.destination_vectors).flatten()
        
        # Get scores for each destination
        scores = []
        for idx, (dest, sim_score) in enumerate(zip(self.destinations_df.itertuples(), similarities)):
            # Apply budget filter
            budget_match = self._budget_score(dest.avg_hotel_price, budget_tier)
            
            # Apply duration filter
            duration_score = self._duration_score(dest.distance_km, duration)
            
            # Apply group type score
            group_score = self._group_type_score(dest.categories, group_type)
            
            # Combine scores (weighted)
            final_score = (
                sim_score * 0.35 +      # Content similarity
                budget_match * 0.25 +     # Budget match
                duration_score * 0.20 +   # Duration match
                group_score * 0.20        # Group type match
            )
            
            scores.append({
                "destination_id": dest.id,
                "destination_name": dest.name,
                "content_score": float(sim_score),
                "budget_score": float(budget_match),
                "duration_score": float(duration_score),
                "group_score": float(group_score),
                "final_score": float(final_score),
                "distance_km": dest.distance_km,
                "rating": dest.rating,
            })
        
        # Sort by final score
        scores.sort(key=lambda x: x["final_score"], reverse=True)
        
        return scores[:n_recommendations]
    
    def _budget_score(self, price: float, budget_tier: str) -> float:
        """Calculate budget match score"""
        min_price, max_price = BUDGET_RANGES.get(budget_tier, (0, float('inf')))
        
        if min_price <= price <= max_price:
            return 1.0
        elif price < min_price:
            # Cheaper than budget - good!
            return 0.8
        else:
            # More expensive - penalty
            excess = (price - max_price) / max_price
            return max(0, 1.0 - excess)
    
    def _duration_score(self, distance: float, duration: str) -> float:
        """Calculate duration match score"""
        min_dist, max_dist = DURATION_RANGES.get(duration, (0, float('inf')))
        
        if min_dist <= distance <= max_dist:
            return 1.0
        elif distance < min_dist:
            # Too close - still okay for weekend
            return 0.7
        else:
            # Too far - penalty
            excess = (distance - max_dist) / max_dist
            return max(0, 1.0 - excess * 0.5)
    
    def _group_type_score(self, categories: List[str], group_type: str) -> float:
        """Calculate group type preference score"""
        prefs = GROUP_TYPE_PREFERENCES.get(group_type, {})
        
        max_score = 0
        for cat in categories:
            if cat in prefs:
                max_score = max(max_score, prefs[cat] / 30.0)  # Normalize to 0-1
        
        return max_score
    
    def save(self, path: str) -> None:
        """Save model to disk"""
        model_data = {
            'tfidf_vectorizer': self.tfidf_vectorizer,
            'destination_vectors': self.destination_vectors,
            'destinations_df': self.destinations_df,
            'is_trained': self.is_trained,
        }
        with open(path, 'wb') as f:
            pickle.dump(model_data, f)
        print(f"Model saved to {path}")
    
    def load(self, path: str) -> None:
        """Load model from disk"""
        with open(path, 'rb') as f:
            model_data = pickle.load(f)
        
        self.tfidf_vectorizer = model_data['tfidf_vectorizer']
        self.destination_vectors = model_data['destination_vectors']
        self.destinations_df = model_data['destinations_df']
        self.is_trained = model_data['is_trained']
        print(f"Model loaded from {path}")


# Training function
def train_content_model(destinations: List[Dict[str, Any]], save_path: str = None):
    """Train and optionally save the content-based model"""
    model = ContentBasedFilter()
    model.train(destinations)
    
    if save_path:
        model.save(save_path)
    
    return model


if __name__ == "__main__":
    # Quick test
    from data.destinations import get_all_destinations
    
    destinations = get_all_destinations()
    model = train_content_model(destinations)
    
    # Test prediction
    test_prefs = {
        "interests": ["Nature & Scenic Views", "Coffee & Plantations"],
        "group_type": "couple",
        "budget_tier": "moderate",
        "duration": "weekend"
    }
    
    recommendations = model.predict(**test_prefs)
    
    print("\n=== Content-Based Recommendations ===")
    for rec in recommendations[:5]:
        print(f"{rec['destination_name']}: {rec['final_score']:.3f}")
