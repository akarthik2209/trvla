from dataclasses import dataclass
from typing import List

Category = str
BudgetTier = str
GroupType = str
TravelDuration = str
Season = str


@dataclass
class Destination:
    id: str
    name: str
    description: str
    distance_km: int
    drive_time_hours: float
    categories: List[Category]
    budget_tier: BudgetTier
    best_season: List[Season]
    rating: float
    review_count: int
    avg_hotel_price: int
    activities: List[str]
    kid_friendly: int
    safety_score: int
    image_url: str
    highlights: List[str]
    state: str


destinations: List[Destination] = [
    Destination(
        id="coorg", name="Coorg",
        description="The Scotland of India, Known for its misty hills, coffee plantations, and lush greenery.",
        distance_km=265, drive_time_hours=5.5,
        categories=["hill_station", "coffee", "nature"],
        budget_tier="moderate", best_season=["winter", "all_year"],
        rating=4.7, review_count=12500, avg_hotel_price=4500,
        activities=["coffee_tour", "trekking", "river_rafting", "safari", "waterfall_visiting"],
        kid_friendly=7, safety_score=9,
        image_url="https://images.unsplash.com/photo-1600619467801-a22fc9356e98?w=800",
        highlights=["Abbey Falls", "Dubare Elephant Camp", "Nagarhole National Park", "Coffee Plantations"],
        state="Karnataka"
    ),
    Destination(
        id="chikmagalur", name="Chikmagalur",
        description="The coffee district of Karnataka with stunning hills, valleys, and adventure activities.",
        distance_km=245, drive_time_hours=5,
        categories=["hill_station", "coffee", "trekking"],
        budget_tier="moderate", best_season=["winter", "monsoon", "all_year"],
        rating=4.6, review_count=9800, avg_hotel_price=3800,
        activities=["coffee_tour", "trekking", "rock_climbing", "nature_walk", "sunrise_point"],
        kid_friendly=6, safety_score=9,
        image_url="https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800",
        highlights=["Mullayanagiri Peak", "Kalhatti Falls", "Baba Budan Giri", "Coffee Estates"],
        state="Karnataka"
    ),
    Destination(
        id="mysore", name="Mysore",
        description="The royal city of Karnataka with magnificent palaces, rich heritage, and silk.",
        distance_km=160, drive_time_hours=3,
        categories=["heritage", "city"],
        budget_tier="moderate", best_season=["winter"],
        rating=4.8, review_count=18500, avg_hotel_price=3500,
        activities=["palace_tour", "museum_visit", "shopping", "zoo_visit", "temple_visit"],
        kid_friendly=9, safety_score=9,
        image_url="https://images.unsplash.com/photo-1566127444979-b3d2b654e3d7?w=800",
        highlights=["Mysore Palace", "Chamundi Hill", "Brindavan Gardens", "Mysore Zoo"],
        state="Karnataka"
    ),
    Destination(
        id="wayanad", name="Wayanad",
        description="Lush green paradise with misty peaks, wildlife, and tribal heritage.",
        distance_km=280, drive_time_hours=6,
        categories=["hill_station", "wildlife", "trekking"],
        budget_tier="moderate", best_season=["winter", "monsoon"],
        rating=4.5, review_count=7200, avg_hotel_price=4200,
        activities=["trekking", "safari", "cave_exploration", "plantation_tour", "waterfall_visiting"],
        kid_friendly=6, safety_score=8,
        image_url="https://images.unsplash.com/photo-1607153333879-c174d265f1d2?w=800",
        highlights=["Chembra Peak", "Soochipara Falls", "Edakkal Caves", "Muthanga Wildlife Sanctuary"],
        state="Kerala"
    ),
    Destination(
        id="ooty", name="Ooty",
        description="The Queen of Hill Stations with Nilgiri mountains, tea gardens, and colonial charm.",
        distance_km=270, drive_time_hours=6,
        categories=["hill_station", "lake", "heritage"],
        budget_tier="moderate", best_season=["winter", "all_year"],
        rating=4.4, review_count=15200, avg_hotel_price=4000,
        activities=["toy_train", "tea_tour", "boating", "trekking", "botanical_garden"],
        kid_friendly=8, safety_score=9,
        image_url="https://images.unsplash.com/photo-1587614382346-4ec70e388b28?w=800",
        highlights=["Nilgiri Mountain Railway", "Botanical Gardens", "Ooty Lake", "Doddabetta Peak"],
        state="Tamil Nadu"
    ),
    Destination(
        id="nandi_hills", name="Nandi Hills",
        description="A perfect weekend getaway known for its sunrise views and paragliding.",
        distance_km=61, drive_time_hours=1.5,
        categories=["hill_station", "trekking"],
        budget_tier="budget", best_season=["winter"],
        rating=4.3, review_count=5800, avg_hotel_price=2500,
        activities=["sunrise_view", "paragliding", "trekking", "cycling", "nature_walk"],
        kid_friendly=7, safety_score=9,
        image_url="https://images.unsplash.com/photo-1551632811-561732d1e306?w=800",
        highlights=["Sunrise Point", "Tipu Sultan Drop", "Nandi Fort", "Skandagiri"],
        state="Karnataka"
    ),
    Destination(
        id="sakleshpur", name="Sakleshpur",
        description="A hidden gem in the Western Ghats with coffee estates and adventure trails.",
        distance_km=220, drive_time_hours=4.5,
        categories=["hill_station", "coffee", "offbeat"],
        budget_tier="budget", best_season=["winter", "monsoon"],
        rating=4.4, review_count=3200, avg_hotel_price=2800,
        activities=["trekking", "camp_fire", "river_rafting", "coffee_tour", "bird_watching"],
        kid_friendly=5, safety_score=8,
        image_url="https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?w=800",
        highlights=["Kuruvanthali", "Manjarabad Fort", "Coffee Plantations", "Bisle View Point"],
        state="Karnataka"
    ),
    Destination(
        id="bandipur", name="Bandipur National Park",
        description="A premier wildlife destination home to tigers, elephants, and diverse flora.",
        distance_km=221, drive_time_hours=4.5,
        categories=["wildlife"],
        budget_tier="moderate", best_season=["winter"],
        rating=4.6, review_count=4500, avg_hotel_price=5000,
        activities=["safari", "bird_watching", "nature_photography", "elephant_safari"],
        kid_friendly=7, safety_score=8,
        image_url="https://images.unsplash.com/photo-1547471080-7cc2caa01a7e?w=800",
        highlights=["Tiger Reserve", "Elephant Safari", "Mammals Spotting", "Sunset Point"],
        state="Karnataka"
    ),
    Destination(
        id="kabini", name="Kabini",
        description="A wildlife paradise with jungle safaris and riverside resorts.",
        distance_km=210, drive_time_hours=4,
        categories=["wildlife", "lake"],
        budget_tier="premium", best_season=["winter", "summer"],
        rating=4.7, review_count=3800, avg_hotel_price=8500,
        activities=["safari", "boat_safari", "nature_walk", "stargazing", "fishing"],
        kid_friendly=7, safety_score=8,
        image_url="https://images.unsplash.com/photo-1516426122078-c23e76319801?w=800",
        highlights=["Nagarhole National Park", "River Kabini", "Elephant Camp", "Night Safari"],
        state="Karnataka"
    ),
    Destination(
        id="gokarna", name="Gokarna",
        description="A spiritual beach town with pristine beaches and ancient temples.",
        distance_km=485, drive_time_hours=8,
        categories=["beach", "spiritual"],
        budget_tier="budget", best_season=["winter", "summer"],
        rating=4.5, review_count=8900, avg_hotel_price=2200,
        activities=["beach_bumming", "temple_visit", "surfing", "sunset_watching", "trekking"],
        kid_friendly=6, safety_score=8,
        image_url="https://images.unsplash.com/photo-1548550023-2bdb3c5beed7?w=800",
        highlights=["Om Beach", "Kudle Beach", "Mahabaleshwar Temple", "Paradise Beach"],
        state="Karnataka"
    ),
    Destination(
        id="pondicherry", name="Pondicherry",
        description="The French Riviera of the East with beaches, ashrams, and colonial charm.",
        distance_km=310, drive_time_hours=6,
        categories=["beach", "heritage", "spiritual"],
        budget_tier="moderate", best_season=["winter", "summer"],
        rating=4.4, review_count=14500, avg_hotel_price=3800,
        activities=["beach_bumming", "cycling", "yoga", "heritage_walk", "water_sports"],
        kid_friendly=8, safety_score=9,
        image_url="https://images.unsplash.com/photo-1583325958573-3c89e40551ad?w=800",
        highlights=["Promenade Beach", "Aurobindo Ashram", "French Quarter", "Auroville"],
        state="Puducherry"
    ),
    Destination(
        id="hampi", name="Hampi",
        description="A UNESCO World Heritage site with magnificent ruins of the Vijayanagara Empire.",
        distance_km=350, drive_time_hours=7,
        categories=["heritage", "trekking"],
        budget_tier="budget", best_season=["winter"],
        rating=4.8, review_count=11200, avg_hotel_price=2500,
        activities=["heritage_tour", "bouldering", "sunset_watching", "temple_visit", "bike_riding"],
        kid_friendly=6, safety_score=7,
        image_url="https://images.unsplash.com/photo-1564507592333-c60657eea523?w=800",
        highlights=["Virupaksha Temple", "Vittala Temple", "Lotus Mahal", "Matanga Hill"],
        state="Karnataka"
    ),
    Destination(
        id="dandeli", name="Dandeli",
        description="An adventure hub in the Western Ghats with river rafting and wildlife.",
        distance_km=460, drive_time_hours=8,
        categories=["wildlife", "adventure", "trekking"],
        budget_tier="moderate", best_season=["monsoon", "winter"],
        rating=4.3, review_count=4100, avg_hotel_price=3500,
        activities=["river_rafting", "jungle_safari", "trekking", "camping", "kayaking"],
        kid_friendly=5, safety_score=7,
        image_url="https://images.unsplash.com/photo-1519904981063-b0cf448d479e?w=800",
        highlights=["Kali River", "Dandeli Wildlife Sanctuary", "Syntheri Rocks", "Cave Exploration"],
        state="Karnataka"
    ),
    Destination(
        id="jog_falls", name="Jog Falls",
        description="One of India's highest plunge waterfalls, mesmerizing during monsoon.",
        distance_km=400, drive_time_hours=8,
        categories=["waterfall", "nature"],
        budget_tier="budget", best_season=["monsoon"],
        rating=4.7, review_count=7800, avg_hotel_price=3000,
        activities=["waterfall_view", "nature_walk", "photography", "trekking"],
        kid_friendly=7, safety_score=8,
        image_url="https://images.unsplash.com/photo-1432405972618-c60b0225b8f9?w=800",
        highlights=["Raja Falls", "Devil's Point", "Bojja Falls", "Sunset View Point"],
        state="Karnataka"
    ),
    Destination(
        id="udupi", name="Udupi",
        description="Famous for its rich culture, pristine beaches, and the Sri Krishna Temple.",
        distance_km=400, drive_time_hours=7,
        categories=["beach", "spiritual", "heritage"],
        budget_tier="budget", best_season=["winter", "summer"],
        rating=4.4, review_count=6500, avg_hotel_price=2000,
        activities=["temple_visit", "beach_bumming", "food_tour", "water_sports", "marine_ride"],
        kid_friendly=8, safety_score=9,
        image_url="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=800",
        highlights=["Sri Krishna Temple", "Malpe Beach", "St. Mary's Island", "Kappu Beach"],
        state="Karnataka"
    ),
    Destination(
        id="dharamshala", name="Dharamshala",
        description="The seat of the Dalai Lama with Tibetan culture and Himalayan views.",
        distance_km=450, drive_time_hours=9,
        categories=["hill_station", "spiritual", "heritage"],
        budget_tier="moderate", best_season=["winter", "summer"],
        rating=4.5, review_count=9200, avg_hotel_price=4000,
        activities=["temple_visit", "trekking", "cultural_tour", "mountain_view", "monastery_visit"],
        kid_friendly=7, safety_score=8,
        image_url="https://images.unsplash.com/photo-1544735716-392fe2489ffa?w=800",
        highlights=["Tsuglag Khang", "McLeod Ganj", "Kangra Fort", "Triund Trek"],
        state="Himachal Pradesh"
    ),
    Destination(
        id="kodaikanal", name="Kodaikanal",
        description="The Princess of Hill Stations with misty valleys, lakes, and waterfalls.",
        distance_km=340, drive_time_hours=7,
        categories=["hill_station", "lake", "nature"],
        budget_tier="moderate", best_season=["winter", "summer"],
        rating=4.4, review_count=8100, avg_hotel_price=3800,
        activities=["boating", "trekking", "nature_walk", "rock_formation_visit", "star_gazing"],
        kid_friendly=8, safety_score=9,
        image_url="https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=800",
        highlights=["Kodaikanal Lake", "Bryant Park", "Coaker's Walk", "Bear Shola Falls"],
        state="Tamil Nadu"
    ),
    Destination(
        id="munnar", name="Munnar",
        description="A tea lover's paradise with rolling tea gardens and misty peaks.",
        distance_km=430, drive_time_hours=8,
        categories=["hill_station", "coffee", "nature"],
        budget_tier="moderate", best_season=["winter", "summer"],
        rating=4.6, review_count=11800, avg_hotel_price=4500,
        activities=["tea_tour", "trekking", "nature_walk", "rock_climbing", "spice_plantation"],
        kid_friendly=7, safety_score=9,
        image_url="https://images.unsplash.com/photo-1590490359683-658d3d23f972?w=800",
        highlights=["Tea Gardens", "Mattupetty Dam", "Anamudi Peak", "Echo Point"],
        state="Kerala"
    ),
    Destination(
        id="kumarakom", name="Kumarakom",
        description="A serene backwater destination with houseboats and bird sanctuary.",
        distance_km=480, drive_time_hours=9,
        categories=["lake", "nature", "offbeat"],
        budget_tier="premium", best_season=["winter"],
        rating=4.5, review_count=4200, avg_hotel_price=7500,
        activities=["houseboat", "bird_watching", "ayurveda", "fishing", "sunset_cruise"],
        kid_friendly=8, safety_score=9,
        image_url="https://images.unsplash.com/photo-1563382536164-8b8a8e7e8d2a?w=800",
        highlights=["Vembanad Lake", "Kumarakom Bird Sanctuary", "Houseboat Stay", "Aruvikuzhi Waterfall"],
        state="Kerala"
    ),
    Destination(
        id="alleppey", name="Alleppey",
        description="The Venice of the East famous for its backwaters and houseboats.",
        distance_km=520, drive_time_hours=9,
        categories=["lake", "nature"],
        budget_tier="moderate", best_season=["winter"],
        rating=4.5, review_count=14500, avg_hotel_price=5000,
        activities=["houseboat", "backwater_cruise", "beach_visit", "ayurveda", "shikara_ride"],
        kid_friendly=8, safety_score=9,
        image_url="https://images.unsplash.com/photo-1602216056428-0ee61623b8a4?w=800",
        highlights=["Alleppey Beach", "Punnamada Lake", "Kumarakom Backwaters", "Krishnapuram Palace"],
        state="Kerala"
    ),
]

categories = [
    {"id": "hill_station", "name": "Hill Stations", "emoji": "🏔"},
    {"id": "beach", "name": "Beaches", "emoji": "🏖"},
    {"id": "heritage", "name": "Heritage & Culture", "emoji": "🏛"},
    {"id": "wildlife", "name": "Wildlife & Nature", "emoji": "🦁"},
    {"id": "trekking", "name": "Trekking & Adventure", "emoji": "🧗"},
    {"id": "spiritual", "name": "Spiritual", "emoji": "🕍"},
    {"id": "coffee", "name": "Coffee & Plantation", "emoji": "☕"},
    {"id": "waterfall", "name": "Waterfalls", "emoji": "💧"},
    {"id": "lakeside", "name": "Lakeside", "emoji": "🌊"},
    {"id": "city", "name": "City Exploration", "emoji": "🏙"},
    {"id": "offbeat", "name": "Offbeat", "emoji": "🌿"},
]

budget_tiers = [
    {"id": "budget", "name": "Budget", "range": "₹2K - ₹5K"},
    {"id": "moderate", "name": "Moderate", "range": "₹5K - ₹10K"},
    {"id": "premium", "name": "Premium", "range": "₹10K - ₹20K"},
    {"id": "luxury", "name": "Luxury", "range": "₹20K+"},
]

group_types = [
    {"id": "solo", "name": "Solo Traveler", "emoji": "🎒"},
    {"id": "couple", "name": "Couple", "emoji": "💑"},
    {"id": "family", "name": "Family", "emoji": "👨‍👩‍👧"},
    {"id": "friends", "name": "Friends", "emoji": "👯"},
]

travel_durations = [
    {"id": "weekend", "name": "Weekend (2 days)", "days": 2},
    {"id": "3days", "name": "3 Days", "days": 3},
    {"id": "week", "name": "Full Week", "days": 7},
]

interests = [
    "Nature & Scenic Views",
    "Adventure & Trekking",
    "Beach & Relaxation",
    "Heritage & History",
    "Wildlife & Safari",
    "Spiritual & Temples",
    "Coffee & Plantations",
    "Waterfalls",
    "City & Shopping",
    "Offbeat & Hidden Gems",
]
