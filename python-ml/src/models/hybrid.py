"""
Hybrid Ensemble Model

Combines Content-Based Filtering and Collaborative Filtering
with weighted score fusion for optimal recommendations.
"""

import numpy as np
from typing import List, Dict, Any, Optional
import json

from models.content_based import ContentBasedFilter, train_content_model
from models.collaborative import CollaborativeFilter, train_collaborative_model
from data.destinations import get_all_destinations, get_season, DESTINATIONS


class HybridRecommender:
    """
    Hybrid Travel Recommendation System
    
    Combines:
    - Content-Based Filtering (TF-IDF + Cosine Similarity)
    - Collaborative Filtering (SVD Matrix Factorization)
    
    With weighted score fusion and re-ranking by context.
    """
    
    def __init__(
        self,
        content_weight: float = 0.5,
        collab_weight: float = 0.3,
        rating_weight: float = 0.1,
        popularity_weight: float = 0.1
    ):
        """
        Initialize hybrid recommender
        
        Args:
            content_weight: Weight for content-based scores
            collab_weight: Weight for collaborative filtering scores
            rating_weight: Weight for destination rating
            popularity_weight: Weight for review count/popularity
        """
        self.content_weight = content_weight
        self.collab_weight = collab_weight
        self.rating_weight = rating_weight
        self.popularity_weight = popularity_weight
        
        self.content_model = None
        self.collaborative_model = None
        self.destinations = None
        self.season = None
        self.is_trained = False
    
    def train(self, save_models: bool = False) -> None:
        """Train both content-based and collaborative models"""
        print("=" * 60)
        print("Training Hybrid Recommendation System")
        print("=" * 60)
        
        # Load destinations
        self.destinations = get_all_destinations()
        self.season = get_season()
        
        print(f"\nLoaded {len(self.destinations)} destinations")
        print(f"Current season: {self.season}")
        
        # Train Content-Based Model
        print("\n[1/2] Training Content-Based Model...")
        self.content_model = train_content_model(
            self.destinations,
            save_path="models/content_model.pkl" if save_models else None
        )
        
        # Train Collaborative Filtering Model
        print("\n[2/2] Training Collaborative Filtering Model...")
        self.collaborative_model = train_collaborative_model(
            self.destinations,
            n_users=1000,
            save_path="models/collab_model.pkl" if save_models else None
        )
        
        self.is_trained = True
        print("\n" + "=" * 60)
        print("Training Complete!")
        print("=" * 60)
    
    def recommend(
        self,
        user_type: str = "solo",
        budget_tier: str = "moderate",
        duration: str = "weekend",
        interests: List[str] = None,
        n_recommendations: int = 5,
        exclude_dests: List[str] = None,
        include_hidden_gems: bool = True
    ) -> List[Dict[str, Any]]:
        """
        Get hybrid recommendations
        
        Args:
            user_type: solo/couple/family/friends
            budget_tier: budget/moderate/premium/luxury
            duration: weekend/3days/week
            interests: List of user interests
            n_recommendations: Number of recommendations
            exclude_dests: List of destination IDs to exclude
            include_hidden_gems: Whether to include hidden gems
            
        Returns:
            List of recommendations with detailed scores
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        if interests is None:
            interests = []
        
        if exclude_dests is None:
            exclude_dests = []
        
        # Get content-based recommendations
        content_recs = self.content_model.predict(
            interests=interests,
            group_type=user_type,
            budget_tier=budget_tier,
            duration=duration,
            n_recommendations=len(self.destinations)
        )
        
        # Get collaborative filtering recommendations
        collab_recs = self.collaborative_model.predict(
            user_type=user_type,
            budget_tier=budget_tier,
            interests=interests,
            exclude_rated=exclude_dests,
            n_recommendations=len(self.destinations)
        )
        
        # Create lookup dictionaries
        content_dict = {r["destination_id"]: r for r in content_recs}
        collab_dict = {r["destination_id"]: r for r in collab_recs}
        
        # Get destination info
        dest_info = {d["id"]: d for d in self.destinations}
        
        # Combine scores
        combined_scores = []
        
        for dest_id in dest_info.keys():
            if dest_id in exclude_dests:
                continue
            
            dest = dest_info[dest_id]
            
            # Get individual scores
            content_score = content_dict.get(dest_id, {}).get("final_score", 0)
            collab_score = collab_dict.get(dest_id, {}).get("collab_score", 0)
            
            # Normalize content score (0-1 range)
            content_norm = min(1.0, content_score)
            
            # Normalize collab score (0-1 range)
            collab_norm = min(1.0, max(0, (collab_score + 1) / 2))
            
            # Rating score (normalized 0-1)
            rating_norm = dest["rating"] / 5.0
            
            # Popularity score (log of review count, normalized)
            popularity_norm = min(1.0, np.log10(dest["review_count"] + 1) / 5.0)
            
            # Season bonus
            season_bonus = self._get_season_bonus(dest)
            
            # Calculate final weighted score
            final_score = (
                content_norm * self.content_weight +
                collab_norm * self.collab_weight +
                rating_norm * self.rating_weight +
                popularity_norm * self.popularity_weight +
                season_bonus * 0.1  # 10% season bonus
            )
            
            combined_scores.append({
                "destination_id": dest_id,
                "destination_name": dest["name"],
                "state": dest["state"],
                "distance_km": dest["distance_km"],
                "drive_time_hours": dest["drive_time_hours"],
                "categories": dest["categories"],
                "budget_tier": dest["budget_tier"],
                "avg_hotel_price": dest["avg_hotel_price"],
                "rating": dest["rating"],
                "review_count": dest["review_count"],
                "highlights": dest["highlights"],
                "description": dest["description"],
                "image_url": dest.get("image_url", ""),
                "kid_friendly": dest["kid_friendly"],
                "safety_score": dest["safety_score"],
                "content_score": round(content_norm, 3),
                "collab_score": round(collab_norm, 3),
                "rating_score": round(rating_norm, 3),
                "popularity_score": round(popularity_norm, 3),
                "season_bonus": round(season_bonus, 3),
                "final_score": round(final_score, 3),
            })
        
        # Sort by final score
        combined_scores.sort(key=lambda x: x["final_score"], reverse=True)
        
        # Apply hidden gem bonus (boost less popular destinations)
        if include_hidden_gems:
            combined_scores = self._apply_hidden_gem_bonus(combined_scores)
        
        # Get top N
        recommendations = combined_scores[:n_recommendations]
        
        # Add match percentage
        max_score = max(r["final_score"] for r in recommendations) if recommendations else 1
        for rec in recommendations:
            rec["match_percentage"] = min(99, int(rec["final_score"] / max_score * 100))
        
        return recommendations
    
    def _get_season_bonus(self, destination: Dict[str, Any]) -> float:
        """Calculate seasonal bonus"""
        best_seasons = destination.get("best_season", [])
        
        if "all_year" in best_seasons:
            return 0.15
        elif self.season in best_seasons:
            return 0.2
        elif self.season == "monsoon" and "winter" in best_seasons:
            # Monsoon is good for waterfalls
            if "waterfall" in destination.get("categories", []):
                return 0.15
            return 0.0
        else:
            return -0.1  # Penalty for wrong season
    
    def _apply_hidden_gem_bonus(
        self,
        recommendations: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Boost hidden gems (less popular but good destinations)"""
        # Check if top recommendations already include hidden gems
        top_5_ids = [r["destination_id"] for r in recommendations[:5]]
        
        # Find hidden gems in the full list
        hidden_gems = [
            r for r in recommendations
            if r["review_count"] < 3000 and r["destination_id"] not in top_5_ids
        ]
        
        if hidden_gems:
            # Replace the last recommendation with a hidden gem
            hidden_gem = hidden_gems[0]
            
            for i, rec in enumerate(recommendations):
                if rec["final_score"] < hidden_gem["final_score"]:
                    recommendations.insert(i, hidden_gem)
                    recommendations.pop()
                    break
        
        return recommendations
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get information about the trained models"""
        return {
            "content_weight": self.content_weight,
            "collab_weight": self.collab_weight,
            "rating_weight": self.rating_weight,
            "popularity_weight": self.popularity_weight,
            "current_season": self.season,
            "n_destinations": len(self.destinations) if self.destinations else 0,
            "is_trained": self.is_trained,
        }


def create_recommender() -> HybridRecommender:
    """Create and train a new recommender"""
    recommender = HybridRecommender(
        content_weight=0.45,
        collab_weight=0.30,
        rating_weight=0.15,
        popularity_weight=0.10
    )
    recommender.train()
    return recommender


if __name__ == "__main__":
    recommender = create_recommender()
    
    test_request = {
        "user_type": "couple",
        "budget_tier": "moderate",
        "duration": "weekend",
        "interests": ["Nature & Scenic Views", "Coffee & Plantations"],
    }
    
    print("\n" + "=" * 60)
    print("Test Recommendation Request:")
    print(json.dumps(test_request, indent=2))
    print("=" * 60)
    
    recommendations = recommender.recommend(**test_request)
    
    print("\n=== HYBRID RECOMMENDATIONS ===")
    for i, rec in enumerate(recommendations, 1):
        print(f"\n{i}. {rec['destination_name']} ({rec['state']})")
        print(f"   Match: {rec['match_percentage']}% | Score: {rec['final_score']:.3f}")
        print(f"   Distance: {rec['distance_km']} km | Rating: {rec['rating']}")
        print(f"   Content: {rec['content_score']:.2f} | Collab: {rec['collab_score']:.2f}")
    
    print("\n" + "=" * 60)
    print("Model Info:")
    print(json.dumps(recommender.get_model_info(), indent=2))
