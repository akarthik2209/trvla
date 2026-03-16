import math
import json
from dataclasses import dataclass
from typing import List, Dict, Optional
from api.data.destinations import (
    Destination, destinations, Category, BudgetTier, GroupType, TravelDuration,
    categories, budget_tiers, group_types, travel_durations, interests
)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>YatraBuddy - Travel Recommendations</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        .fade-in { animation: fadeIn 0.3s ease-in; }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
        .hidden { display: none; }
        .loading-spinner { border: 4px solid #374151; border-top: 4px solid #10b981; border-radius: 50%; width: 40px; height: 40px; animation: spin 1s linear infinite; }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
    </style>
</head>
<body class="bg-neutral-950 min-h-screen text-white">
    <div id="quiz-view">
        <div class="p-6">
            <div class="flex items-center gap-2 mb-8">
                <span class="text-2xl">🧭</span>
                <h1 class="text-2xl font-bold">YatraBuddy</h1>
            </div>
            <div class="flex gap-2 mb-8" id="progress-steps">
                <div class="h-1 flex-1 rounded-full bg-emerald-500 transition-all duration-300"></div>
                <div class="h-1 flex-1 rounded-full bg-neutral-800 transition-all duration-300 step" data-step="0"></div>
                <div class="h-1 flex-1 rounded-full bg-neutral-800 transition-all duration-300 step" data-step="1"></div>
                <div class="h-1 flex-1 rounded-full bg-neutral-800 transition-all duration-300 step" data-step="2"></div>
            </div>
        </div>
        <div class="px-6 pb-8">
            <div id="step-content" class="transition-all duration-300">
                <h2 class="text-3xl font-bold mb-2" id="step-title">Who's traveling?</h2>
                <p class="text-neutral-400 mb-8" id="step-subtitle">Select your group type</p>
                <div id="step-groupType" class="step-panel">
                    <div class="grid grid-cols-2 gap-4">
                        <button onclick="selectGroupType('solo')" class="p-6 rounded-2xl border-2 transition-all duration-200 text-left option-btn group-btn" data-value="solo"><span class="text-4xl block mb-3">🎒</span><span class="font-medium">Solo Traveler</span></button>
                        <button onclick="selectGroupType('couple')" class="p-6 rounded-2xl border-2 transition-all duration-200 text-left option-btn group-btn" data-value="couple"><span class="text-4xl block mb-3">💑</span><span class="font-medium">Couple</span></button>
                        <button onclick="selectGroupType('family')" class="p-6 rounded-2xl border-2 transition-all duration-200 text-left option-btn group-btn" data-value="family"><span class="text-4xl block mb-3">👨‍👩‍👧</span><span class="font-medium">Family</span></button>
                        <button onclick="selectGroupType('friends')" class="p-6 rounded-2xl border-2 transition-all duration-200 text-left option-btn group-btn" data-value="friends"><span class="text-4xl block mb-3">👯</span><span class="font-medium">Friends</span></button>
                    </div>
                </div>
                <div id="step-budgetTier" class="step-panel hidden">
                    <div class="grid grid-cols-2 gap-4">
                        <button onclick="selectBudgetTier('budget')" class="p-6 rounded-2xl border-2 transition-all duration-200 text-left option-btn budget-btn" data-value="budget"><span class="font-medium block">Budget</span><span class="text-emerald-400 text-sm mt-1 block">₹2K - ₹5K</span></button>
                        <button onclick="selectBudgetTier('moderate')" class="p-6 rounded-2xl border-2 transition-all duration-200 text-left option-btn budget-btn" data-value="moderate"><span class="font-medium block">Moderate</span><span class="text-emerald-400 text-sm mt-1 block">₹5K - ₹10K</span></button>
                        <button onclick="selectBudgetTier('premium')" class="p-6 rounded-2xl border-2 transition-all duration-200 text-left option-btn budget-btn" data-value="premium"><span class="font-medium block">Premium</span><span class="text-emerald-400 text-sm mt-1 block">₹10K - ₹20K</span></button>
                        <button onclick="selectBudgetTier('luxury')" class="p-6 rounded-2xl border-2 transition-all duration-200 text-left option-btn budget-btn" data-value="luxury"><span class="font-medium block">Luxury</span><span class="text-emerald-400 text-sm mt-1 block">₹20K+</span></button>
                    </div>
                </div>
                <div id="step-duration" class="step-panel hidden">
                    <div class="grid grid-cols-3 gap-4">
                        <button onclick="selectDuration('weekend')" class="p-6 rounded-2xl border-2 transition-all duration-200 option-btn duration-btn" data-value="weekend"><span class="font-medium block">Weekend (2 days)</span></button>
                        <button onclick="selectDuration('3days')" class="p-6 rounded-2xl border-2 transition-all duration-200 option-btn duration-btn" data-value="3days"><span class="font-medium block">3 Days</span></button>
                        <button onclick="selectDuration('week')" class="p-6 rounded-2xl border-2 transition-all duration-200 option-btn duration-btn" data-value="week"><span class="font-medium block">Full Week</span></button>
                    </div>
                </div>
                <div id="step-interests" class="step-panel hidden">
                    <div class="grid grid-cols-2 gap-3 mb-8">
                        <button onclick="toggleInterest('Nature & Scenic Views')" class="p-4 rounded-xl border-2 transition-all duration-200 text-left interest-btn" data-value="Nature & Scenic Views"><span class="text-sm">Nature & Scenic Views</span></button>
                        <button onclick="toggleInterest('Adventure & Trekking')" class="p-4 rounded-xl border-2 transition-all duration-200 text-left interest-btn" data-value="Adventure & Trekking"><span class="text-sm">Adventure & Trekking</span></button>
                        <button onclick="toggleInterest('Beach & Relaxation')" class="p-4 rounded-xl border-2 transition-all duration-200 text-left interest-btn" data-value="Beach & Relaxation"><span class="text-sm">Beach & Relaxation</span></button>
                        <button onclick="toggleInterest('Heritage & History')" class="p-4 rounded-xl border-2 transition-all duration-200 text-left interest-btn" data-value="Heritage & History"><span class="text-sm">Heritage & History</span></button>
                        <button onclick="toggleInterest('Wildlife & Safari')" class="p-4 rounded-xl border-2 transition-all duration-200 text-left interest-btn" data-value="Wildlife & Safari"><span class="text-sm">Wildlife & Safari</span></button>
                        <button onclick="toggleInterest('Spiritual & Temples')" class="p-4 rounded-xl border-2 transition-all duration-200 text-left interest-btn" data-value="Spiritual & Temples"><span class="text-sm">Spiritual & Temples</span></button>
                        <button onclick="toggleInterest('Coffee & Plantations')" class="p-4 rounded-xl border-2 transition-all duration-200 text-left interest-btn" data-value="Coffee & Plantations"><span class="text-sm">Coffee & Plantations</span></button>
                        <button onclick="toggleInterest('Waterfalls')" class="p-4 rounded-xl border-2 transition-all duration-200 text-left interest-btn" data-value="Waterfalls"><span class="text-sm">Waterfalls</span></button>
                        <button onclick="toggleInterest('City & Shopping')" class="p-4 rounded-xl border-2 transition-all duration-200 text-left interest-btn" data-value="City & Shopping"><span class="text-sm">City & Shopping</span></button>
                        <button onclick="toggleInterest('Offbeat & Hidden Gems')" class="p-4 rounded-xl border-2 transition-all duration-200 text-left interest-btn" data-value="Offbeat & Hidden Gems"><span class="text-sm">Offbeat & Hidden Gems</span></button>
                    </div>
                    <button onclick="getRecommendations()" id="finish-btn" disabled class="w-full py-4 rounded-2xl font-semibold text-lg transition-all duration-200 bg-neutral-800 text-neutral-500 cursor-not-allowed">Get My Recommendations →</button>
                </div>
            </div>
            <div class="flex justify-between mt-8">
                <button onclick="goBack()" id="back-btn" disabled class="px-6 py-3 rounded-xl font-medium transition-all duration-200 text-neutral-600 cursor-not-allowed">← Back</button>
                <button onclick="goNext()" id="next-btn" disabled class="px-8 py-3 rounded-xl font-medium transition-all duration-200 bg-neutral-800 text-neutral-500 cursor-not-allowed">Next →</button>
            </div>
        </div>
    </div>
    <div id="results-view" class="hidden">
        <header class="sticky top-0 z-50 bg-neutral-950/95 backdrop-blur border-b border-neutral-800">
            <div class="max-w-7xl mx-auto px-4 py-4">
                <div class="flex items-center justify-between">
                    <div class="flex items-center gap-3">
                        <span class="text-3xl">🧭</span>
                        <div><h1 class="text-xl font-bold">YatraBuddy</h1><p class="text-xs text-neutral-400">Winter • <span id="duration-label"></span></p></div>
                    </div>
                    <button onclick="restart()" class="px-4 py-2 bg-neutral-800 hover:bg-neutral-700 rounded-lg text-sm transition-colors">New Search</button>
                </div>
            </div>
        </header>
        <main class="max-w-7xl mx-auto px-4 py-8">
            <div id="loading" class="hidden flex flex-col items-center justify-center py-20">
                <div class="loading-spinner mb-6"></div>
                <h2 class="text-2xl font-bold mb-2">Finding Perfect Destinations...</h2>
                <p class="text-neutral-400">Our ML engine is analyzing your preferences</p>
            </div>
            <div id="results-content">
                <div class="grid grid-cols-1 lg:grid-cols-4 gap-8">
                    <aside class="lg:col-span-1">
                        <div class="sticky top-24">
                            <div class="bg-neutral-900 rounded-2xl p-5 border border-neutral-800 mb-6">
                                <h3 class="font-semibold mb-4">Filter Results</h3>
                                <div class="space-y-4">
                                    <div><label class="text-sm text-neutral-400">Max Distance (km)</label><input type="number" id="filter-distance" onchange="applyFilters()" class="w-full mt-1 px-3 py-2 bg-neutral-800 border border-neutral-700 rounded-lg text-sm"></div>
                                    <div><label class="text-sm text-neutral-400">Max Drive Time (hours)</label><input type="number" id="filter-drive-time" onchange="applyFilters()" class="w-full mt-1 px-3 py-2 bg-neutral-800 border border-neutral-700 rounded-lg text-sm"></div>
                                </div>
                            </div>
                            <div class="bg-neutral-900 rounded-2xl p-5 border border-neutral-800">
                                <h3 class="font-semibold mb-3">Your Preferences</h3>
                                <div class="space-y-2 text-sm">
                                    <div class="flex justify-between"><span class="text-neutral-400">Group</span><span id="pref-group" class="capitalize"></span></div>
                                    <div class="flex justify-between"><span class="text-neutral-400">Budget</span><span id="pref-budget" class="capitalize"></span></div>
                                    <div class="flex justify-between"><span class="text-neutral-400">Duration</span><span id="pref-duration" class="capitalize"></span></div>
                                    <div class="flex flex-wrap gap-1 mt-3" id="pref-interests"></div>
                                </div>
                            </div>
                        </div>
                    </aside>
                    <section class="lg:col-span-3">
                        <div class="flex items-center justify-between mb-6">
                            <div><h2 class="text-2xl font-bold">Top Recommendations</h2><p class="text-neutral-400 text-sm mt-1">Personalized destinations matched to your preferences</p></div>
                            <span class="px-3 py-1 bg-emerald-500/20 text-emerald-400 rounded-full text-sm" id="result-count">0 destinations</span>
                        </div>
                        <div id="no-results" class="hidden text-center py-12 bg-neutral-900 rounded-2xl border border-neutral-800">
                            <span class="text-5xl mb-4 block">🔍</span><h3 class="text-xl font-semibold mb-2">No matches found</h3>
                            <p class="text-neutral-400 mb-4">Try adjusting your filters to see more destinations</p>
                            <button onclick="clearFilters()" class="px-6 py-2 bg-emerald-500 text-white rounded-lg hover:bg-emerald-600 transition-colors">Clear Filters</button>
                        </div>
                        <div id="results-grid" class="grid grid-cols-1 md:grid-cols-2 gap-6"></div>
                        <div id="pro-tip" class="hidden mt-8 p-6 bg-gradient-to-r from-emerald-500/10 to-blue-500/10 rounded-2xl border border-emerald-500/20">
                            <div class="flex items-start gap-4"><span class="text-3xl">💡</span>
                                <div><h3 class="font-semibold mb-1">Pro Tip</h3><p class="text-neutral-400 text-sm">Use the 👍👎 buttons to train our ML model. Your feedback helps us improve recommendations!</p></div>
                            </div>
                        </div>
                    </section>
                </div>
            </div>
        </main>
    </div>
    <script>
        let currentStep = 0;
        const steps = ["groupType", "budgetTier", "duration", "interests"];
        let preferences = { group_type: null, budget_tier: null, duration: null, interests: [] };

        function updateUI() {
            document.querySelectorAll(".step").forEach((el, i) => { el.classList.toggle("bg-emerald-500", i < currentStep); el.classList.toggle("bg-neutral-800", i >= currentStep); });
            document.querySelectorAll(".step-panel").forEach((el, i) => { el.classList.toggle("hidden", i !== currentStep); });
            document.getElementById("step-title").textContent = ["Who's traveling?", "What's your budget?", "How long?", "What do you love?"][currentStep];
            document.getElementById("step-subtitle").textContent = ["Select your group type", "Per person for the trip", "Duration of your trip", "Pick all that interest you"][currentStep];
            const canProceed = () => { if (currentStep === 0) return preferences.group_type; if (currentStep === 1) return preferences.budget_tier; if (currentStep === 2) return preferences.duration; if (currentStep === 3) return preferences.interests.length >= 2; return false; };
            document.getElementById("back-btn").disabled = currentStep === 0;
            document.getElementById("back-btn").classList.toggle("cursor-not-allowed", currentStep === 0);
            document.getElementById("back-btn").classList.toggle("text-neutral-600", currentStep === 0);
            document.getElementById("back-btn").classList.toggle("text-white", currentStep > 0);
            if (currentStep < 3) { document.getElementById("next-btn").style.display = "block"; document.getElementById("finish-btn").style.display = "none"; document.getElementById("next-btn").disabled = !canProceed(); document.getElementById("next-btn").classList.toggle("bg-emerald-500", canProceed()); document.getElementById("next-btn").classList.toggle("text-white", canProceed()); document.getElementById("next-btn").classList.toggle("hover:bg-emerald-600", canProceed()); document.getElementById("next-btn").classList.toggle("bg-neutral-800", !canProceed()); document.getElementById("next-btn").classList.toggle("text-neutral-500", !canProceed()); } else { document.getElementById("next-btn").style.display = "none"; document.getElementById("finish-btn").style.display = "block"; document.getElementById("finish-btn").disabled = !canProceed(); document.getElementById("finish-btn").classList.toggle("bg-emerald-500", canProceed()); document.getElementById("finish-btn").classList.toggle("text-white", canProceed()); document.getElementById("finish-btn").classList.toggle("hover:bg-emerald-600", canProceed()); document.getElementById("finish-btn").classList.toggle("bg-neutral-800", !canProceed()); document.getElementById("finish-btn").classList.toggle("text-neutral-500", !canProceed()); }
        }

        function selectGroupType(val) { preferences.group_type = val; document.querySelectorAll(".group-btn").forEach(btn => { btn.classList.toggle("border-emerald-500", btn.dataset.value === val); btn.classList.toggle("bg-emerald-500/10", btn.dataset.value === val); btn.classList.toggle("border-neutral-800", btn.dataset.value !== val); btn.classList.toggle("bg-neutral-900", btn.dataset.value !== val); }); setTimeout(() => { currentStep = 1; updateUI(); }, 150); }
        function selectBudgetTier(val) { preferences.budget_tier = val; document.querySelectorAll(".budget-btn").forEach(btn => { btn.classList.toggle("border-emerald-500", btn.dataset.value === val); btn.classList.toggle("bg-emerald-500/10", btn.dataset.value === val); btn.classList.toggle("border-neutral-800", btn.dataset.value !== val); btn.classList.toggle("bg-neutral-900", btn.dataset.value !== val); }); setTimeout(() => { currentStep = 2; updateUI(); }, 150); }
        function selectDuration(val) { preferences.duration = val; document.querySelectorAll(".duration-btn").forEach(btn => { btn.classList.toggle("border-emerald-500", btn.dataset.value === val); btn.classList.toggle("bg-emerald-500/10", btn.dataset.value === val); btn.classList.toggle("border-neutral-800", btn.dataset.value !== val); btn.classList.toggle("bg-neutral-900", btn.dataset.value !== val); }); setTimeout(() => { currentStep = 3; updateUI(); }, 150); }
        function toggleInterest(val) { const idx = preferences.interests.indexOf(val); if (idx > -1) { preferences.interests.splice(idx, 1); } else { preferences.interests.push(val); } document.querySelectorAll(".interest-btn").forEach(btn => { const isSelected = preferences.interests.includes(btn.dataset.value); btn.classList.toggle("border-emerald-500", isSelected); btn.classList.toggle("bg-emerald-500/10", isSelected); btn.classList.toggle("border-neutral-800", !isSelected); btn.classList.toggle("bg-neutral-900", !isSelected); }); updateUI(); }
        function goBack() { if (currentStep > 0) { currentStep--; updateUI(); } }
        function goNext() { if (currentStep < 3) { currentStep++; updateUI(); } }

        async function getRecommendations() {
            document.getElementById("quiz-view").classList.add("hidden");
            document.getElementById("results-view").classList.remove("hidden");
            document.getElementById("loading").classList.remove("hidden");
            document.getElementById("results-content").classList.add("hidden");
            document.getElementById("duration-label").textContent = preferences.duration === "weekend" ? "Weekend Trip" : preferences.duration === "3days" ? "3 Days" : "Full Week";
            document.getElementById("pref-group").textContent = preferences.group_type;
            document.getElementById("pref-budget").textContent = preferences.budget_tier;
            document.getElementById("pref-duration").textContent = preferences.duration;
            document.getElementById("pref-interests").innerHTML = preferences.interests.map(i => `<span class="px-2 py-1 bg-emerald-500/20 text-emerald-400 rounded text-xs">${i.split(' ')[0]}</span>`).join('');
            try { const response = await fetch("/api/recommendations", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(preferences) }); const data = await response.json(); displayResults(data.recommendations); } catch (err) { console.error(err); }
        }

        function displayResults(results) {
            document.getElementById("loading").classList.add("hidden");
            document.getElementById("results-content").classList.remove("hidden");
            const grid = document.getElementById("results-grid");
            document.getElementById("result-count").textContent = `${results.length} destinations`;
            if (results.length === 0) { document.getElementById("no-results").classList.remove("hidden"); grid.innerHTML = ""; document.getElementById("pro-tip").classList.add("hidden"); return; }
            document.getElementById("no-results").classList.add("hidden");
            document.getElementById("pro-tip").classList.remove("hidden");
            const tierNames = { budget: "₹", moderate: "₹₹", premium: "₹₹₹", luxury: "₹₹₹₹" };
            const tierColors = { budget: "text-emerald-400", moderate: "text-blue-400", premium: "text-purple-400", luxury: "text-amber-400" };
            const rankEmojis = ["🥇", "🥈", "🥉", "#4", "💎"];
            grid.innerHTML = results.map((r, i) => `<div class="bg-neutral-900 rounded-3xl overflow-hidden border border-neutral-800 hover:border-neutral-700 transition-all duration-300 fade-in">
                <div class="relative"><img src="${r.image_url}" alt="${r.name}" class="w-full h-48 object-cover"><div class="absolute inset-0 bg-gradient-to-t from-neutral-900 via-transparent to-transparent"></div>
                <div class="absolute top-4 left-4 flex items-center gap-3"><span class="text-2xl">${rankEmojis[i] || '#'+(i+1)}</span><div class="bg-emerald-500 text-white px-3 py-1 rounded-full text-sm font-semibold">${r.match_percentage}% Match</div></div>
                <div class="absolute top-4 right-4"><span class="text-2xl font-bold ${tierColors[r.budget_tier]}">${tierNames[r.budget_tier]}</span></div>
                <div class="absolute bottom-4 left-4 right-4"><h3 class="text-2xl font-bold mb-1">${r.name}</h3><p class="text-neutral-300 text-sm">${r.state}</p></div></div>
                <div class="p-5"><div class="flex flex-wrap gap-2 mb-4">${r.categories.slice(0, 3).map(c => `<span class="px-3 py-1 bg-neutral-800 rounded-full text-xs text-neutral-300">${c.replace(/_/g, ' ')}</span>`).join('')}</div>
                <p class="text-neutral-400 text-sm mb-4 line-clamp-2">${r.description}</p>
                <div class="flex items-center justify-between text-sm mb-4"><div class="flex items-center gap-4"><span class="text-neutral-400">📍 ${r.distance_km} km</span><span class="text-neutral-400">⏱ ${r.drive_time_hours}h</span></div><span class="text-amber-400">⭐ ${r.rating}</span></div>
                <div class="flex items-center justify-between text-sm text-neutral-400 mb-4"><span>Avg. hotel: ₹${r.avg_hotel_price.toLocaleString()}/night</span><span>${r.review_count.toLocaleString()} reviews</span></div>
                <div class="flex items-center gap-2"><button class="flex-1 py-3 bg-neutral-800 hover:bg-neutral-700 rounded-xl font-medium transition-colors">View Details</button><button class="p-3 rounded-xl bg-neutral-800 hover:bg-neutral-700">👍</button><button class="p-3 rounded-xl bg-neutral-800 hover:bg-neutral-700">👎</button></div></div></div>`).join('');
        }

        async function applyFilters() {
            const maxDistance = document.getElementById("filter-distance").value;
            const maxDriveTime = document.getElementById("filter-drive-time").value;
            const filters = {}; if (maxDistance) filters.max_distance = parseInt(maxDistance); if (maxDriveTime) filters.max_drive_time = parseInt(maxDriveTime);
            document.getElementById("loading").classList.remove("hidden");
            document.getElementById("results-content").classList.add("hidden");
            try { const response = await fetch("/api/recommendations", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ ...preferences, ...filters }) }); const data = await response.json(); displayResults(data.recommendations); } catch (err) { console.error(err); }
        }

        function clearFilters() { document.getElementById("filter-distance").value = ""; document.getElementById("filter-drive-time").value = ""; applyFilters(); }
        function restart() { currentStep = 0; preferences = { group_type: null, budget_tier: null, duration: null, interests: [] }; document.querySelectorAll(".option-btn").forEach(btn => { btn.classList.remove("border-emerald-500", "bg-emerald-500/10"); btn.classList.add("border-neutral-800", "bg-neutral-900"); }); document.querySelectorAll(".interest-btn").forEach(btn => { btn.classList.remove("border-emerald-500", "bg-emerald-500/10"); btn.classList.add("border-neutral-800", "bg-neutral-900"); }); document.getElementById("results-view").classList.add("hidden"); document.getElementById("quiz-view").classList.remove("hidden"); updateUI(); }
        updateUI();
    </script>
</body>
</html>"""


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
    if 3 <= month <= 5: return "summer"
    if 6 <= month <= 9: return "monsoon"
    return "winter"


def get_category_score(destination: Destination, interests: List[str]) -> float:
    interest_to_category = {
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
        cats = interest_to_category.get(interest, [])
        for cat in cats:
            if cat in destination.categories:
                score += 30
    return score


def get_group_type_score(destination: Destination, group_type: GroupType) -> float:
    group_scores = {
        "solo": {"trekking": 20, "offbeat": 25, "adventure": 20, "hill_station": 15, "beach": 15},
        "couple": {"hill_station": 20, "beach": 20, "nature": 15, "heritage": 15, "coffee": 15},
        "family": {"heritage": 25, "wildlife": 20, "hill_station": 15, "beach": 15, "lake": 10},
        "friends": {"beach": 20, "adventure": 25, "wildlife": 15, "hill_station": 15, "waterfall": 10},
    }
    scores = group_scores.get(group_type, {})
    max_score = max((scores.get(cat, 0) for cat in destination.categories), default=0.0)
    if group_type == "family":
        return destination.kid_friendly * 3
    return max_score


def get_budget_score(destination: Destination, budget_tier: BudgetTier) -> float:
    budget_points = {
        "budget": (0, 3000), "moderate": (3000, 6000),
        "premium": (6000, 10000), "luxury": (10000, float("inf")),
    }
    range_min, range_max = budget_points.get(budget_tier, (0, float("inf")))
    price = destination.avg_hotel_price
    if range_min <= price < range_max: return 40
    elif price < range_min: return 30
    else: return max(0, 30 - ((price - range_max) / range_max) * 30)


def get_duration_score(destination: Destination, duration: TravelDuration) -> float:
    duration_scores = {"weekend": (0, 150), "3days": (100, 350), "week": (250, float("inf"))}
    range_min, range_max = duration_scores.get(duration, (0, float("inf")))
    dist = destination.distance_km
    if range_min <= dist <= range_max: return 30
    elif dist < range_min: return 20
    else: return max(0, 25 - ((dist - range_max) / range_max) * 25)


def get_season_score(destination: Destination) -> float:
    current_season = get_current_season()
    if "all_year" in destination.best_season: return 20
    if current_season in destination.best_season: return 25
    if current_season == "monsoon" and "winter" in destination.best_season: return 10
    return 5


def get_rating_score(destination: Destination) -> float:
    return destination.rating * 4


def get_popularity_score(destination: Destination) -> float:
    return math.log10(destination.review_count + 1) * 3


def get_hidden_gem_bonus(destination: Destination) -> float:
    if destination.review_count < 3000: return 15
    if destination.review_count < 5000: return 8
    return 0


def get_recommendations(preferences: UserPreferences, limit: int = 5, filters: Optional[Dict] = None) -> List[RecommendationResult]:
    if filters is None: filters = {}
    filtered = destinations.copy()
    if filters.get("max_distance"):
        filtered = [d for d in filtered if d.distance_km <= filters["max_distance"]]
    if filters.get("max_drive_time"):
        filtered = [d for d in filtered if d.drive_time_hours <= filters["max_drive_time"]]
    if filters.get("categories") and len(filters["categories"]) > 0:
        filter_cats = filters["categories"]
        filtered = [d for d in filtered if any(c in filter_cats for c in d.categories)]

    results = []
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
        total_score = sum([scores.category, scores.group_type, scores.budget, scores.duration, scores.season, scores.rating, scores.popularity, scores.hidden_gem])
        max_possible_score = 100 + 40 + 50 + 35 + 30 + 22 + 20 + 15
        match_percentage = min(99, int((total_score / max_possible_score) * 100))
        results.append(RecommendationResult(destination=destination, score=total_score, match_percentage=match_percentage, scores=scores))

    results.sort(key=lambda x: x.score, reverse=True)
    return results[:limit]


def serialize_destination(result: RecommendationResult) -> Dict:
    d = result.destination
    return {
        "id": d.id, "name": d.name, "description": d.description,
        "distance_km": d.distance_km, "drive_time_hours": d.drive_time_hours,
        "categories": d.categories, "budget_tier": d.budget_tier,
        "best_season": d.best_season, "rating": d.rating,
        "review_count": d.review_count, "avg_hotel_price": d.avg_hotel_price,
        "activities": d.activities, "kid_friendly": d.kid_friendly,
        "safety_score": d.safety_score, "image_url": d.image_url,
        "highlights": d.highlights, "state": d.state,
        "score": result.score, "match_percentage": result.match_percentage,
    }


def handler(request):
    """Main handler for Vercel serverless function"""
    path = request.path if hasattr(request, 'path') else '/'
    
    # Handle /api/recommendations endpoint
    if path == "/api/recommendations" or "/recommendations" in path:
        if request.method == "POST":
            data = json.loads(request.body)
            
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
            
            results = get_recommendations(preferences, limit=5, filters=filters)
            serialized = [serialize_destination(r) for r in results]
            
            return {"statusCode": 200, "headers": {"Content-Type": "application/json"}, "body": json.dumps({"recommendations": serialized})}
        
        return {"statusCode": 405, "headers": {"Content-Type": "application/json"}, "body": json.dumps({"error": "Method not allowed"})}
    
    # Return HTML for all other requests (main page)
    return {"statusCode": 200, "headers": {"Content-Type": "text/html"}, "body": HTML_TEMPLATE}
