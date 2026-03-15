import { Destination, destinations, BudgetTier, GroupType, TravelDuration, Category } from '../data/destinations';

export interface UserPreferences {
  groupType: GroupType;
  budgetTier: BudgetTier;
  duration: TravelDuration;
  interests: string[];
  tripDate?: Date;
}

function getCurrentSeason(): 'summer' | 'monsoon' | 'winter' {
  const month = new Date().getMonth();
  if (month >= 3 && month <= 5) return 'summer';
  if (month >= 6 && month <= 9) return 'monsoon';
  return 'winter';
}

function getCategoryScore(destination: Destination, interests: string[]): number {
  const interestToCategory: Record<string, Category[]> = {
    'Nature & Scenic Views': ['hill_station', 'lake', 'nature'],
    'Adventure & Trekking': ['trekking', 'adventure'],
    'Beach & Relaxation': ['beach'],
    'Heritage & History': ['heritage'],
    'Wildlife & Safari': ['wildlife'],
    'Spiritual & Temples': ['spiritual'],
    'Coffee & Plantations': ['coffee'],
    'Waterfalls': ['waterfall'],
    'City & Shopping': ['city'],
    'Offbeat & Hidden Gems': ['offbeat'],
  };

  let score = 0;
  for (const interest of interests) {
    const categories = interestToCategory[interest] || [];
    for (const cat of categories) {
      if (destination.categories.includes(cat)) {
        score += 30;
      }
    }
  }
  return score;
}

function getGroupTypeScore(destination: Destination, groupType: GroupType): number {
  const groupScores: Record<GroupType, Record<string, number>> = {
    solo: { trek: 20, offbeat: 25, adventure: 20, hill: 15, beach: 15 },
    couple: { hill: 20, beach: 20, nature: 15, heritage: 15, coffee: 15 },
    family: { heritage: 25, wildlife: 20, hill: 15, beach: 15, lake: 10 },
    friends: { beach: 20, adventure: 25, wildlife: 15, hill: 15, waterfall: 10 },
  };

  const scores = groupScores[groupType];
  let maxScore = 0;
  for (const cat of destination.categories) {
    if (scores[cat]) {
      maxScore = Math.max(maxScore, scores[cat]);
    }
  }

  if (groupType === 'family') {
    return destination.kidFriendly * 3;
  }

  return maxScore;
}

function getBudgetScore(destination: Destination, budgetTier: BudgetTier): number {
  const budgetPoints: Record<BudgetTier, { min: number; max: number }> = {
    budget: { min: 0, max: 3000 },
    moderate: { min: 3000, max: 6000 },
    premium: { min: 6000, max: 10000 },
    luxury: { min: 10000, max: Infinity },
  };

  const range = budgetPoints[budgetTier];
  const price = destination.avgHotelPrice;

  if (price >= range.min && price < range.max) {
    return 40;
  } else if (price < range.min) {
    return 30;
  } else {
    const diff = (price - range.max) / range.max;
    return Math.max(0, 30 - diff * 30);
  }
}

function getDurationScore(destination: Destination, duration: TravelDuration): number {
  const durationScores: Record<TravelDuration, { min: number; max: number }> = {
    weekend: { min: 0, max: 150 },
    '3days': { min: 100, max: 350 },
    week: { min: 250, max: Infinity },
  };

  const range = durationScores[duration];
  const dist = destination.distanceKm;

  if (dist >= range.min && dist <= range.max) {
    return 30;
  } else if (dist < range.min) {
    return 20;
  } else {
    const excess = (dist - range.max) / range.max;
    return Math.max(0, 25 - excess * 25);
  }
}

function getSeasonScore(destination: Destination): number {
  const currentSeason = getCurrentSeason();
  
  if (destination.bestSeason.includes('all_year')) {
    return 20;
  }
  
  if (destination.bestSeason.includes(currentSeason)) {
    return 25;
  }

  if (currentSeason === 'monsoon' && destination.bestSeason.includes('winter')) {
    return 10;
  }

  return 5;
}

function getRatingScore(destination: Destination): number {
  return destination.rating * 4;
}

function getPopularityScore(destination: Destination): number {
  const logReviews = Math.log10(destination.reviewCount + 1);
  return logReviews * 3;
}

function getHiddenGemBonus(destination: Destination): number {
  if (destination.reviewCount < 3000) {
    return 15;
  }
  if (destination.reviewCount < 5000) {
    return 8;
  }
  return 0;
}

export interface RecommendationResult {
  destination: Destination;
  score: number;
  matchPercentage: number;
  scores: {
    category: number;
    groupType: number;
    budget: number;
    duration: number;
    season: number;
    rating: number;
    popularity: number;
    hiddenGem: number;
  };
}

export function getRecommendations(
  preferences: UserPreferences,
  limit: number = 5,
  filters?: {
    maxDistance?: number;
    maxDriveTime?: number;
    categories?: Category[];
  }
): RecommendationResult[] {
  let filtered = [...destinations];

  if (filters?.maxDistance) {
    filtered = filtered.filter(d => d.distanceKm <= filters.maxDistance!);
  }

  if (filters?.maxDriveTime) {
    filtered = filtered.filter(d => d.driveTimeHours <= filters.maxDriveTime!);
  }

  if (filters?.categories && filters.categories.length > 0) {
    filtered = filtered.filter(d => 
      d.categories.some(c => filters.categories!.includes(c))
    );
  }

  const results: RecommendationResult[] = filtered.map(destination => {
    const scores = {
      category: getCategoryScore(destination, preferences.interests),
      groupType: getGroupTypeScore(destination, preferences.groupType),
      budget: getBudgetScore(destination, preferences.budgetTier),
      duration: getDurationScore(destination, preferences.duration),
      season: getSeasonScore(destination),
      rating: getRatingScore(destination),
      popularity: getPopularityScore(destination),
      hiddenGem: getHiddenGemBonus(destination),
    };

    const totalScore = 
      scores.category +
      scores.groupType +
      scores.budget +
      scores.duration +
      scores.season +
      scores.rating +
      scores.popularity +
      scores.hiddenGem;

    const maxPossibleScore = 100 + 40 + 50 + 35 + 30 + 22 + 20 + 15;
    const matchPercentage = Math.min(99, Math.round((totalScore / maxPossibleScore) * 100));

    return {
      destination,
      score: totalScore,
      matchPercentage,
      scores,
    };
  });

  results.sort((a, b) => b.score - a.score);

  const topResults = results.slice(0, limit);
  
  const hasHiddenGem = topResults.some(r => r.scores.hiddenGem > 10);
  if (!hasHiddenGem && results.length > limit) {
    const hiddenGemIdx = results.findIndex(r => r.scores.hiddenGem > 10);
    if (hiddenGemIdx > limit) {
      const hiddenGem = results[hiddenGemIdx];
      topResults[limit - 1] = hiddenGem;
      topResults.sort((a, b) => b.score - a.score);
    }
  }

  return topResults;
}

export function getSeasonInfo() {
  const season = getCurrentSeason();
  const seasonNames = {
    summer: 'Summer',
    monsoon: 'Monsoon',
    winter: 'Winter',
  };
  return {
    current: season,
    name: seasonNames[season],
  };
}
