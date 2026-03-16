import math
from dataclasses import dataclass
from typing import List, Dict, Optional
from data.destinations import Destination, destinations, Category, BudgetTier, GroupType, TravelDuration


@dataclass
class UserPreferences:
    group_type: GroupType
    budget_tier: BudgetTier
    duration: TravelDuration
    interests: List[str]


@dataclass
class ScoreBreakdown:
    category: float
    group_type: float
    budget: float
    duration: float
    season: float
    rating: float
    popularity: float
    hidden_gem: float


@dataclass
class RecommendationResult:
    destination: Destination
    score: float
    match_percentage: int
    scores: ScoreBreakdown


def get_current_season() -> str:
    import datetime
    month = datetime.datetime.now().month
    if 3 <= month <= 5:
        return "summer"
    if 6 <= month <= 9:
        return "monsoon"
    return "winter"


def get_category_score(destination: Destination, interests: List[str]) -> float:
    interest_to_category: Dict[str, List[Category]] = {
        "Nature & Scenic Views": ["hill_station", "lake", "nature"],
        "Adventure & Trekking": ["trekking", "adventure"],
        "Beach & Relaxation": ["beach"],
        "Heritage & History": ["heritage"],
        "Wildlife & Safari": ["wildlife"],
        "Spiritual & Temples": ["spiritual"],
        "Coffee & Plantations": ["coffee"],
        "Waterfalls": ["waterfall"],
        "City & Shopping": ["city"],
        "Offbeat & Hidden Gems": ["offbeat"],
    }

    score = 0.0
    for interest in interests:
        categories = interest_to_category.get(interest, [])
        for cat in categories:
            if cat in destination.categories:
                score += 30
    return score


def get_group_type_score(destination: Destination, group_type: GroupType) -> float:
    group_scores: Dict[GroupType, Dict[str, float]] = {
        "solo": {"trekking": 20, "offbeat": 25, "adventure": 20, "hill_station": 15, "beach": 15},
        "couple": {"hill_station": 20, "beach": 20, "nature": 15, "heritage": 15, "coffee": 15},
        "family": {"heritage": 25, "wildlife": 20, "hill_station": 15, "beach": 15, "lake": 10},
        "friends": {"beach": 20, "adventure": 25, "wildlife": 15, "hill_station": 15, "waterfall": 10},
    }

    scores = group_scores.get(group_type, {})
    max_score = 0.0
    for cat in destination.categories:
        if cat in scores:
            max_score = max(max_score, scores[cat])

    if group_type == "family":
        return destination.kid_friendly * 3

    return max_score


def get_budget_score(destination: Destination, budget_tier: BudgetTier) -> float:
    budget_points: Dict[BudgetTier, tuple] = {
        "budget": (0, 3000),
        "moderate": (3000, 6000),
        "premium": (6000, 10000),
        "luxury": (10000, float("inf")),
    }

    range_min, range_max = budget_points.get(budget_tier, (0, float("inf")))
    price = destination.avg_hotel_price

    if range_min <= price < range_max:
        return 40
    elif price < range_min:
        return 30
    else:
        diff = (price - range_max) / range_max
        return max(0, 30 - diff * 30)


def get_duration_score(destination: Destination, duration: TravelDuration) -> float:
    duration_scores: Dict[TravelDuration, tuple] = {
        "weekend": (0, 150),
        "3days": (100, 350),
        "week": (250, float("inf")),
    }

    range_min, range_max = duration_scores.get(duration, (0, float("inf")))
    dist = destination.distance_km

    if range_min <= dist <= range_max:
        return 30
    elif dist < range_min:
        return 20
    else:
        excess = (dist - range_max) / range_max
        return max(0, 25 - excess * 25)


def get_season_score(destination: Destination) -> float:
    current_season = get_current_season()

    if "all_year" in destination.best_season:
        return 20

    if current_season in destination.best_season:
        return 25

    if current_season == "monsoon" and "winter" in destination.best_season:
        return 10

    return 5


def get_rating_score(destination: Destination) -> float:
    return destination.rating * 4


def get_popularity_score(destination: Destination) -> float:
    return math.log10(destination.review_count + 1) * 3


def get_hidden_gem_bonus(destination: Destination) -> float:
    if destination.review_count < 3000:
        return 15
    if destination.review_count < 5000:
        return 8
    return 0


def get_recommendations(
    preferences: UserPreferences,
    limit: int = 5,
    filters: Optional[Dict] = None
) -> List[RecommendationResult]:
    if filters is None:
        filters = {}

    filtered = destinations.copy()

    if filters.get("max_distance"):
        filtered = [d for d in filtered if d.distance_km <= filters["max_distance"]]

    if filters.get("max_drive_time"):
        filtered = [d for d in filtered if d.drive_time_hours <= filters["max_drive_time"]]

    if filters.get("categories") and len(filters["categories"]) > 0:
        filter_cats = filters["categories"]
        filtered = [d for d in filtered if any(c in filter_cats for c in d.categories)]

    results: List[RecommendationResult] = []
    for destination in filtered:
        scores = ScoreBreakdown(
            category=get_category_score(destination, preferences.interests),
            group_type=get_group_type_score(destination, preferences.group_type),
            budget=get_budget_score(destination, preferences.budget_tier),
            duration=get_duration_score(destination, preferences.duration),
            season=get_season_score(destination),
            rating=get_rating_score(destination),
            popularity=get_popularity_score(destination),
            hidden_gem=get_hidden_gem_bonus(destination),
        )

        total_score = (
            scores.category +
            scores.group_type +
            scores.budget +
            scores.duration +
            scores.season +
            scores.rating +
            scores.popularity +
            scores.hidden_gem
        )

        max_possible_score = 100 + 40 + 50 + 35 + 30 + 22 + 20 + 15
        match_percentage = min(99, int((total_score / max_possible_score) * 100))

        results.append(RecommendationResult(
            destination=destination,
            score=total_score,
            match_percentage=match_percentage,
            scores=scores,
        ))

    results.sort(key=lambda x: x.score, reverse=True)

    top_results = results[:limit]

    has_hidden_gem = any(r.scores.hidden_gem > 10 for r in top_results)
    if not has_hidden_gem and len(results) > limit:
        hidden_gem_idx = next((i for i, r in enumerate(results) if r.scores.hidden_gem > 10), -1)
        if hidden_gem_idx > limit:
            hidden_gem = results[hidden_gem_idx]
            top_results[limit - 1] = hidden_gem
            top_results.sort(key=lambda x: x.score, reverse=True)

    return top_results


def get_season_info() -> Dict:
    season = get_current_season()
    season_names = {
        "summer": "Summer",
        "monsoon": "Monsoon",
        "winter": "Winter",
    }
    return {
        "current": season,
        "name": season_names[season],
    }


def serialize_destination(result: RecommendationResult) -> Dict:
    d = result.destination
    return {
        "id": d.id,
        "name": d.name,
        "description": d.description,
        "distance_km": d.distance_km,
        "drive_time_hours": d.drive_time_hours,
        "categories": d.categories,
        "budget_tier": d.budget_tier,
        "best_season": d.best_season,
        "rating": d.rating,
        "review_count": d.review_count,
        "avg_hotel_price": d.avg_hotel_price,
        "activities": d.activities,
        "kid_friendly": d.kid_friendly,
        "safety_score": d.safety_score,
        "image_url": d.image_url,
        "highlights": d.highlights,
        "state": d.state,
        "score": result.score,
        "match_percentage": result.match_percentage,
    }
