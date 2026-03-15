"""
Collaborative Filtering using Matrix Factorization (SVD)

This model recommends destinations based on similar users by:
1. Building a user-destination rating matrix
2. Using SVD to find latent factors
3. Predicting ratings for new users based on similar users
"""

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import svds
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict, Any, Tuple
import pickle
import random

# User type embeddings (for cold start)
USER_TYPE_EMBEDDINGS = {
    "solo": np.array([0.9, 0.1, 0.2, 0.3, 0.8]),  # adventure, romantic, family, luxury, budget
    "couple": np.array([0.3, 0.9, 0.2, 0.5, 0.4]),
    "family": np.array([0.2, 0.3, 0.9, 0.6, 0.5]),
    "friends": np.array([0.8, 0.2, 0.3, 0.3, 0.7]),
}

# Budget tier embeddings
BUDGET_EMBEDDINGS = {
    "budget": np.array([0.9, 0.1]),
    "moderate": np.array([0.5, 0.5]),
    "premium": np.array([0.2, 0.8]),
    "luxury": np.array([0.1, 0.95]),
}


class CollaborativeFilter:
    """
    Collaborative Filtering for Travel Recommendations
    
    Uses matrix factorization (SVD) to find similar users
    and predict ratings for destinations.
    """
    
    def __init__(self, n_factors: int = 20):
        self.n_factors = n_factors
        self.user_matrix = None      # User latent factors
        self.dest_matrix = None      # Destination latent factors
        self.user_ids = None
        self.dest_ids = None
        self.dest_id_to_idx = {}
        self.user_id_to_idx = {}
        self.global_mean = 0
        self.is_trained = False
        self.synthetic_ratings = None
        
    def _create_synthetic_ratings(
        self,
        destinations: List[Dict[str, Any]],
        n_users: int = 1000
    ) -> pd.DataFrame:
        """
        Create synthetic ratings for training
        
        In production, this would use real user data
        """
        print(f"Creating {n_users} synthetic user profiles...")
        
        ratings = []
        
        for user_id in range(n_users):
            # Random user type
            user_types = list(USER_TYPE_EMBEDDINGS.keys())
            user_type = random.choice(user_types)
            
            # Random budget
            budgets = list(BUDGET_EMBEDDINGS.keys())
            budget = random.choice(budgets)
            
            # Generate ratings based on user type preferences
            user_pref = USER_TYPE_EMBEDDINGS[user_type]
            budget_pref = BUDGET_EMBEDDINGS[budget]
            
            for dest in destinations:
                # Base rating from destination rating
                base_rating = dest["rating"] / 5.0  # Normalize to 0-1
                
                # Adjust based on user type match
                category_bonus = 0
                for cat in dest["categories"]:
                    if cat in ["trekking", "adventure"] and user_pref[0] > 0.5:
                        category_bonus += 0.15
                    elif cat in ["hill_station", "nature"] and user_pref[1] > 0.5:
                        category_bonus += 0.15
                    elif cat in ["heritage", "city"] and user_pref[2] > 0.5:
                        category_bonus += 0.1
                
                # Budget match bonus
                budget_match = 0.1 if dest["avg_hotel_price"] < 5000 else -0.1
                
                # Add some noise
                noise = random.uniform(-0.2, 0.2)
                
                # Final rating
                rating = base_rating + category_bonus + budget_match + noise
                rating = max(0.1, min(1.0, rating))  # Clip to 0-1
                
                # Not all destinations are rated by all users
                if random.random() < 0.7:  # 70% chance of rating
                    ratings.append({
                        "user_id": f"user_{user_id}",
                        "destination_id": dest["id"],
                        "rating": rating,
                        "user_type": user_type,
                        "budget_tier": budget
                    })
        
        return pd.DataFrame(ratings)
    
    def train(
        self,
        destinations: List[Dict[str, Any]],
        n_synthetic_users: int = 1000
    ) -> None:
        """Train the collaborative filtering model"""
        print("Training Collaborative Filtering Model (SVD)...")
        
        # Create destination ID list
        self.dest_ids = [d["id"] for d in destinations]
        self.dest_id_to_idx = {d: i for i, d in enumerate(self.dest_ids)}
        
        # Generate synthetic ratings
        self.synthetic_ratings = self._create_synthetic_ratings(
            destinations, n_synthetic_users
        )
        
        # Create user ID list
        self.user_ids = self.synthetic_ratings["user_id"].unique().tolist()
        self.user_id_to_idx = {u: i for i, u in enumerate(self.user_ids)}
        
        # Create user-destination rating matrix
        n_users = len(self.user_ids)
        n_dests = len(self.dest_ids)
        
        # Initialize matrix with zeros
        ratings_matrix = np.zeros((n_users, n_dests))
        
        for _, row in self.synthetic_ratings.iterrows():
            user_idx = self.user_id_to_idx[row["user_id"]]
            dest_idx = self.dest_id_to_idx[row["destination_id"]]
            ratings_matrix[user_idx, dest_idx] = row["rating"]
        
        # Calculate global mean
        self.global_mean = ratings_matrix[ratings_matrix > 0].mean()
        
        # Replace zeros with global mean for SVD (for numerical stability)
        ratings_matrix[ratings_matrix == 0] = self.global_mean
        
        # Perform SVD
        print(f"Performing SVD with {self.n_factors} factors...")
        U, sigma, Vt = svds(csr_matrix(ratings_matrix), k=self.n_factors)
        
        # Convert sigma to diagonal matrix
        sigma = np.diag(sigma)
        
        # Store user and destination matrices
        self.user_matrix = np.dot(U, sigma)  # User factors
        self.dest_matrix = Vt.T               # Destination factors
        
        self.is_trained = True
        print(f"Trained on {n_users} users and {len(destinations)} destinations")
        print(f"Latent factors: {self.n_factors}")
    
    def get_user_embedding(
        self,
        user_type: str,
        budget_tier: str,
        interests: List[str] = None
    ) -> np.ndarray:
        """Create user embedding from preferences"""
        # Base embedding from user type
        type_emb = USER_TYPE_EMBEDDINGS.get(user_type, USER_TYPE_EMBEDDINGS["solo"])
        
        # Budget embedding
        budget_emb = BUDGET_EMBEDDINGS.get(budget_tier, BUDGET_EMBEDDINGS["moderate"])
        
        # Combine embeddings
        user_emb = np.concatenate([type_emb, budget_emb])
        
        # If we have interests, add some variation
        if interests:
            interest_hash = sum(hash(i) % 100 for i in interests) / 100.0
            user_emb = user_emb * (0.8 + 0.4 * interest_hash)
        
        return user_emb
    
    def predict(
        self,
        user_type: str = "solo",
        budget_tier: str = "moderate",
        interests: List[str] = None,
        exclude_rated: List[str] = None,
        n_recommendations: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Get collaborative filtering recommendations
        
        For new users (cold start), uses user type and budget embeddings
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        # Get user embedding
        user_emb = self.get_user_embedding(user_type, budget_tier, interests)
        
        # Project user embedding to latent space
        # Simple approach: use the first n_factors dimensions
        if len(user_emb) >= self.n_factors:
            user_latent = user_emb[:self.n_factors]
        else:
            # Pad with global mean
            user_latent = np.zeros(self.n_factors)
            user_latent[:len(user_emb)] = user_emb
        
        # Normalize
        user_latent = user_latent / (np.linalg.norm(user_latent) + 1e-8)
        
        # Predict ratings for all destinations
        predicted_ratings = np.dot(user_latent, self.dest_matrix.T)
        
        # Get scores for each destination
        scores = []
        for idx, dest_id in enumerate(self.dest_ids):
            if exclude_rated and dest_id in exclude_rated:
                continue
                
            scores.append({
                "destination_id": dest_id,
                "collab_score": float(predicted_ratings[idx]),
            })
        
        # Sort by predicted rating
        scores.sort(key=lambda x: x["collab_score"], reverse=True)
        
        return scores[:n_recommendations]
    
    def find_similar_users(
        self,
        user_type: str,
        budget_tier: str,
        n_similar: int = 10
    ) -> List[str]:
        """Find similar users based on user type and budget"""
        user_emb = self.get_user_embedding(user_type, budget_tier)
        
        # Get embeddings for synthetic users
        similar_users = []
        
        # Sample from synthetic users with same type
        same_type_ratings = self.synthetic_ratings[
            self.synthetic_ratings["user_type"] == user_type
        ]["user_id"].unique()[:n_similar]
        
        return list(same_type_ratings)
    
    def get_destination_similarity(
        self,
        destination_id: str,
        n_similar: int = 5
    ) -> List[Dict[str, Any]]:
        """Find similar destinations based on latent factors"""
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        if destination_id not in self.dest_id_to_idx:
            return []
        
        dest_idx = self.dest_id_to_idx[destination_id]
        dest_vector = self.dest_matrix[dest_idx]
        
        # Calculate cosine similarity with all destinations
        similarities = cosine_similarity(
            [dest_vector],
            self.dest_matrix
        )[0]
        
        # Get top similar (excluding itself)
        similar_indices = np.argsort(similarities)[::-1][1:n_similar+1]
        
        results = []
        for idx in similar_indices:
            results.append({
                "destination_id": self.dest_ids[idx],
                "similarity": float(similarities[idx])
            })
        
        return results
    
    def save(self, path: str) -> None:
        """Save model to disk"""
        model_data = {
            'user_matrix': self.user_matrix,
            'dest_matrix': self.dest_matrix,
            'user_ids': self.user_ids,
            'dest_ids': self.dest_ids,
            'dest_id_to_idx': self.dest_id_to_idx,
            'user_id_to_idx': self.user_id_to_idx,
            'global_mean': self.global_mean,
            'n_factors': self.n_factors,
            'is_trained': self.is_trained,
            'synthetic_ratings': self.synthetic_ratings,
        }
        with open(path, 'wb') as f:
            pickle.dump(model_data, f)
        print(f"Model saved to {path}")
    
    def load(self, path: str) -> None:
        """Load model from disk"""
        with open(path, 'rb') as f:
            model_data = pickle.load(f)
        
        self.user_matrix = model_data['user_matrix']
        self.dest_matrix = model_data['dest_matrix']
        self.user_ids = model_data['user_ids']
        self.dest_ids = model_data['dest_ids']
        self.dest_id_to_idx = model_data['dest_id_to_idx']
        self.user_id_to_idx = model_data['user_id_to_idx']
        self.global_mean = model_data['global_mean']
        self.n_factors = model_data['n_factors']
        self.is_trained = model_data['is_trained']
        self.synthetic_ratings = model_data['synthetic_ratings']
        print(f"Model loaded from {path}")


# Training function
def train_collaborative_model(
    destinations: List[Dict[str, Any]],
    n_users: int = 1000,
    save_path: str = None
):
    """Train and optionally save the collaborative filtering model"""
    model = CollaborativeFilter(n_factors=20)
    model.train(destinations, n_users)
    
    if save_path:
        model.save(save_path)
    
    return model


if __name__ == "__main__":
    from data.destinations import get_all_destinations
    
    destinations = get_all_destinations()
    model = train_collaborative_model(destinations)
    
    # Test prediction
    test_prefs = {
        "user_type": "couple",
        "budget_tier": "moderate",
        "interests": ["Nature & Scenic Views", "Coffee & Plantations"],
    }
    
    recommendations = model.predict(**test_prefs)
    
    print("\n=== Collaborative Filtering Recommendations ===")
    for rec in recommendations[:5]:
        print(f"{rec['destination_id']}: {rec['collab_score']:.3f}")
