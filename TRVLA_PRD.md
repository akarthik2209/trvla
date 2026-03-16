# TRVLA - Travel Recommendation System PRD

## 1. Project Overview

**Project Name:** TRVLA  
**Type:** AI-Powered Travel Recommendation Web Application  
**Core Functionality:** A smart travel destination recommender that takes user preferences (group type, budget, duration, interests) and recommends personalized destinations with match percentages.  
**Target Users:** Travelers from Bangalore looking for weekend getaways, short trips, and adventure destinations in South India.

---

## 2. Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js 14 (React, TypeScript) + Tailwind CSS |
| Backend | Python Flask / FastAPI |
| Deployment | Vercel / Netlify / Railway |
| Data Storage | JSON file (can migrate to PostgreSQL) |

---

## 3. UI/UX Specification

### 3.1 Color Palette
- **Background:** `#0a0a0a` (neutral-950)
- **Surface:** `#171717` (neutral-900)
- **Border:** `#262626` (neutral-800)
- **Primary:** `#10b981` (emerald-500)
- **Primary Hover:** `#059669` (emerald-600)
- **Text Primary:** `#ffffff`
- **Text Secondary:** `#a3a3a3` (neutral-400)

### 3.2 Typography
- **Font Family:** Inter (system fallback)
- **Headings:** Bold, 2xl-3xl
- **Body:** Regular, sm-md
- **Labels:** Medium, xs

### 3.3 Layout Structure

#### Onboarding Flow (4 Steps)
```
Step 1: Group Type Selection
- Solo Traveler 🎒
- Couple 💑
- Family 👨‍👩‍👧
- Friends 👯

Step 2: Budget Selection
- Budget: ₹2K - ₹5K
- Moderate: ₹5K - ₹10K
- Premium: ₹10K - ₹20K
- Luxury: ₹20K+

Step 3: Duration Selection
- Weekend (2 days)
- 3 Days
- Full Week

Step 4: Interests Selection (Multi-select, min 2)
- Nature & Scenic Views
- Adventure & Trekking
- Beach & Relaxation
- Heritage & History
- Wildlife & Safari
- Spiritual & Temples
- Coffee & Plantations
- Waterfalls
- City & Shopping
- Offbeat & Hidden Gems
```

#### Results Page
- Header: Logo + Current Season + Duration
- Left Sidebar: Filters (max distance, max drive time) + User Preferences Summary
- Main Area: Destination Cards Grid
- Footer: Pro Tip card

#### Destination Card Components
- Image (with gradient overlay)
- Rank Badge (🥇🥈🥉💎)
- Match Percentage Badge
- Price Tier Indicator (₹₹₹₹)
- Destination Name + State
- Category Tags (max 3)
- Description (2 lines)
- Distance + Drive Time + Rating
- Hotel Price + Review Count
- View Details / Like / Dislike buttons

### 3.4 Animations
- Step transitions: 200ms fade + slide
- Card hover: border color change
- Loading: spinner with pulse
- Results: staggered fade-in

---

## 4. Dataset Schema

```typescript
interface Destination {
  id: string;
  name: string;
  description: string;
  distanceKm: number;
  driveTimeHours: number;
  categories: Category[];
  budgetTier: BudgetTier;
  bestSeason: Season[];
  rating: number;
  reviewCount: number;
  avgHotelPrice: number;
  activities: string[];
  kidFriendly: number;      // 1-10
  safetyScore: number;      // 1-10
  imageUrl: string;
  highlights: string[];
  state: string;
}

type Category = 
  | 'hill_station' | 'beach' | 'heritage' | 'wildlife' 
  | 'trekking' | 'spiritual' | 'coffee' | 'waterfall' 
  | 'lakeside' | 'city' | 'offbeat' | 'lake' | 'nature' | 'adventure';

type BudgetTier = 'budget' | 'moderate' | 'premium' | 'luxury';
type GroupType = 'solo' | 'couple' | 'family' | 'friends';
type TravelDuration = 'weekend' | '3days' | 'week';
type Season = 'summer' | 'monsoon' | 'winter' | 'all_year';
```

**Initial Data:** 50+ destinations from Bangalore (Karnataka, Kerala, Tamil Nadu, Andhra Pradesh)

---

## 5. Recommendation Algorithm

### Scoring Weights
| Factor | Max Score | Description |
|--------|-----------|-------------|
| Category Match | 100 | Interest to category mapping |
| Group Type | 40 | Solo/couple/family/friends preferences |
| Budget Fit | 50 | Hotel price within budget range |
| Duration Fit | 35 | Distance suitable for trip duration |
| Season | 30 | Best time to visit |
| Rating | 22 | User rating (rating × 4) |
| Popularity | 20 | Log of review count |
| Hidden Gem | 15 | Low review count bonus |

### Match Percentage
```
match_percentage = min(99, (total_score / max_possible_score) × 100)
```

### Interest to Category Mapping
```
"Nature & Scenic Views" → hill_station, lake, nature
"Adventure & Trekking" → trekking, adventure
"Beach & Relaxation" → beach
"Heritage & History" → heritage
"Wildlife & Safari" → wildlife
"Spiritual & Temples" → spiritual
"Coffee & Plantations" → coffee
"Waterfalls" → waterfall
"City & Shopping" → city
"Offbeat & Hidden Gems" → offbeat
```

---

## 6. API Endpoints

### POST /api/recommendations
**Request:**
```json
{
  "group_type": "couple",
  "budget_tier": "moderate",
  "duration": "weekend",
  "interests": ["Nature & Scenic Views", "Coffee & Plantations"],
  "max_distance": 300,
  "max_drive_time": 6
}
```

**Response:**
```json
{
  "recommendations": [
    {
      "id": "coorg",
      "name": "Coorg",
      "match_percentage": 87,
      "score": 145,
      "distance_km": 265,
      "rating": 4.7,
      ...
    }
  ]
}
```

---

## 7. Pages & Routes

| Route | Description |
|-------|-------------|
| `/` | Main app (quiz + results) |
| `/api/recommendations` | POST recommendation endpoint |

---

## 8. Features

### Core Features
1. **Onboarding Quiz** - 4-step preference collection
2. **Recommendation Engine** - Weighted scoring algorithm
3. **Results Display** - Ranked destination cards
4. **Filtering** - Max distance, max drive time
5. **Feedback System** - Like/dislike buttons

### Optional Features (Phase 2)
- User accounts / saved preferences
- Booking integration (affiliate links)
- Reviews and ratings
- Map view
- Share results

---

## 9. Deployment

### Vercel (Recommended for Flask/Python)
- Deploy with Vercel Python runtime
- Serverless functions for API

### Netlify (Static Version)
- Pre-compute recommendations in JavaScript
- No backend required

---

## 10. Acceptance Criteria

- [ ] User can complete quiz in 4 steps
- [ ] Results show 5+ recommendations with match %
- [ ] Filters work correctly
- [ ] Responsive on mobile
- [ ] Loading states shown during computation
- [ ] Like/dislike buttons functional
- [ ] New Search resets to beginning

---

## 11. File Structure (Next.js Version)

```
├── src/
│   ├── app/
│   │   ├── page.tsx          # Main page
│   │   ├── layout.tsx       # Root layout
│   │   └── globals.css      # Global styles
│   ├── components/
│   │   ├── OnboardingQuiz.tsx
│   │   ├── DestinationCard.tsx
│   │   └── FilterPanel.tsx
│   ├── data/
│   │   └── destinations.ts   # Dataset
│   └── lib/
│       └── recommendations.ts # Algorithm
├── package.json
├── tailwind.config.ts
├── tsconfig.json
└── next.config.ts
```

---

## 12. Build Commands

```bash
# Install dependencies
npm install

# Development
npm run dev

# Production build
npm run build

# Lint
npm run lint
```
