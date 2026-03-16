from flask import Flask, render_template, request, jsonify, session
import json
import os

app = Flask(__name__)
app.secret_key = "yatrabuddy-secret-key"

from data.destinations import (
    categories, budget_tiers, group_types, 
    travel_durations, interests, destinations as all_destinations
)
from recommendations import (
    get_recommendations, UserPreferences, get_season_info, serialize_destination
)


@app.route("/")
def index():
    season_info = get_season_info()
    return render_template(
        "index.html",
        categories=categories,
        budget_tiers=budget_tiers,
        group_types=group_types,
        travel_durations=travel_durations,
        interests=interests,
        season_info=season_info,
    )


@app.route("/api/recommendations", methods=["POST"])
def get_recommendations_api():
    data = request.get_json()
    
    preferences = UserPreferences(
        group_type=data.get("group_type"),
        budget_tier=data.get("budget_tier"),
        duration=data.get("duration"),
        interests=data.get("interests", []),
    )
    
    filters = {}
    if data.get("max_distance"):
        filters["max_distance"] = int(data["max_distance"])
    if data.get("max_drive_time"):
        filters["max_drive_time"] = int(data["max_drive_time"])
    if data.get("categories"):
        filters["categories"] = data["categories"]
    
    results = get_recommendations(preferences, limit=5, filters=filters)
    
    serialized = [serialize_destination(r) for r in results]
    
    return jsonify({
        "recommendations": serialized,
        "preferences": data,
    })


@app.route("/api/destinations")
def get_all_destinations():
    return jsonify([
        {
            "id": d.id,
            "name": d.name,
            "categories": d.categories,
            "budget_tier": d.budget_tier,
            "rating": d.rating,
        }
        for d in all_destinations
    ])


if __name__ == "__main__":
    app.run(debug=True, port=5000)
