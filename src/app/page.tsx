"use client";

import { useState, useEffect } from "react";
import { OnboardingQuiz } from "../components/OnboardingQuiz";
import { DestinationCard } from "../components/DestinationCard";
import { FilterPanel } from "../components/FilterPanel";
import { getRecommendations, RecommendationResult, UserPreferences, getSeasonInfo } from "../lib/recommendations";
import { Category, BudgetTier, GroupType, TravelDuration } from "../data/destinations";

export default function Home() {
  const [hasStarted, setHasStarted] = useState(false);
  const [recommendations, setRecommendations] = useState<RecommendationResult[]>([]);
  const [preferences, setPreferences] = useState<UserPreferences | null>(null);
  const [filters, setFilters] = useState<{
    maxDistance?: number;
    maxDriveTime?: number;
    categories?: Category[];
  }>({});
  const [isGenerating, setIsGenerating] = useState(false);

  const seasonInfo = getSeasonInfo();

  const handleQuizComplete = (prefs: {
    groupType: GroupType;
    budgetTier: BudgetTier;
    duration: TravelDuration;
    interests: string[];
  }) => {
    setPreferences({
      groupType: prefs.groupType,
      budgetTier: prefs.budgetTier,
      duration: prefs.duration,
      interests: prefs.interests,
    });
    setIsGenerating(true);
    
    setTimeout(() => {
      const recs = getRecommendations(
        {
          groupType: prefs.groupType,
          budgetTier: prefs.budgetTier,
          duration: prefs.duration,
          interests: prefs.interests,
        },
        5,
        filters
      );
      setRecommendations(recs);
      setHasStarted(true);
      setIsGenerating(false);
    }, 1500);
  };

  const handleFilterChange = (newFilters: {
    maxDistance?: number;
    maxDriveTime?: number;
    categories?: Category[];
  }) => {
    setFilters(newFilters);
    if (preferences) {
      setIsGenerating(true);
      setTimeout(() => {
        const recs = getRecommendations(preferences, 5, newFilters);
        setRecommendations(recs);
        setIsGenerating(false);
      }, 500);
    }
  };

  const handleFeedback = (id: string, liked: boolean) => {
    console.log(`Destination ${id} was ${liked ? "liked" : "disliked"}`);
  };

  const handleRestart = () => {
    setHasStarted(false);
    setPreferences(null);
    setRecommendations([]);
    setFilters({});
  };

  if (!hasStarted) {
    return <OnboardingQuiz onComplete={handleQuizComplete} />;
  }

  return (
    <div className="min-h-screen bg-neutral-950">
      <header className="sticky top-0 z-50 bg-neutral-950/95 backdrop-blur border-b border-neutral-800">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <span className="text-3xl">🧭</span>
              <div>
                <h1 className="text-xl font-bold text-white">YatraBuddy</h1>
                <p className="text-xs text-neutral-400">
                  {seasonInfo.name} • {preferences?.duration === 'weekend' ? 'Weekend Trip' : preferences?.duration === '3days' ? '3 Days' : 'Full Week'}
                </p>
              </div>
            </div>
            <button
              onClick={handleRestart}
              className="px-4 py-2 bg-neutral-800 hover:bg-neutral-700 rounded-lg text-white text-sm transition-colors"
            >
              New Search
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-8">
        {isGenerating ? (
          <div className="flex flex-col items-center justify-center py-20">
            <div className="w-16 h-16 border-4 border-emerald-500 border-t-transparent rounded-full animate-spin mb-6" />
            <h2 className="text-2xl font-bold text-white mb-2">Finding Perfect Destinations...</h2>
            <p className="text-neutral-400">
              Our ML engine is analyzing {preferences?.interests.length}+ preferences
            </p>
          </div>
        ) : (
          <div className="grid grid-cols-1 lg:grid-cols-4 gap-8">
            <aside className="lg:col-span-1">
              <div className="sticky top-24">
                <FilterPanel onFilterChange={handleFilterChange} />

                {preferences && (
                  <div className="mt-6 bg-neutral-900 rounded-2xl p-5 border border-neutral-800">
                    <h3 className="text-white font-semibold mb-3">Your Preferences</h3>
                    <div className="space-y-2 text-sm">
                      <div className="flex justify-between">
                        <span className="text-neutral-400">Group</span>
                        <span className="text-white capitalize">{preferences.groupType}</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-neutral-400">Budget</span>
                        <span className="text-white capitalize">{preferences.budgetTier}</span>
                      </div>
                      <div className="flex justify-between">
                        <span className="text-neutral-400">Duration</span>
                        <span className="text-white capitalize">{preferences.duration}</span>
                      </div>
                      <div className="flex flex-wrap gap-1 mt-3">
                        {preferences.interests.map((i: string) => (
                          <span key={i} className="px-2 py-1 bg-emerald-500/20 text-emerald-400 rounded text-xs">
                            {i.split(' ')[0]}
                          </span>
                        ))}
                      </div>
                    </div>
                  </div>
                )}
              </div>
            </aside>

            <section className="lg:col-span-3">
              <div className="flex items-center justify-between mb-6">
                <div>
                  <h2 className="text-2xl font-bold text-white">Top Recommendations</h2>
                  <p className="text-neutral-400 text-sm mt-1">
                    Personalized destinations matched to your preferences
                  </p>
                </div>
                <span className="px-3 py-1 bg-emerald-500/20 text-emerald-400 rounded-full text-sm">
                  {recommendations.length} destinations
                </span>
              </div>

              {recommendations.length === 0 ? (
                <div className="text-center py-12 bg-neutral-900 rounded-2xl border border-neutral-800">
                  <span className="text-5xl mb-4 block">🔍</span>
                  <h3 className="text-xl font-semibold text-white mb-2">No matches found</h3>
                  <p className="text-neutral-400 mb-4">
                    Try adjusting your filters to see more destinations
                  </p>
                  <button
                    onClick={() => handleFilterChange({})}
                    className="px-6 py-2 bg-emerald-500 text-white rounded-lg hover:bg-emerald-600 transition-colors"
                  >
                    Clear Filters
                  </button>
                </div>
              ) : (
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  {recommendations.map((result, idx) => (
                    <DestinationCard
                      key={result.destination.id}
                      result={result}
                      rank={idx + 1}
                      onFeedback={handleFeedback}
                    />
                  ))}
                </div>
              )}

              {recommendations.length > 0 && (
                <div className="mt-8 p-6 bg-gradient-to-r from-emerald-500/10 to-blue-500/10 rounded-2xl border border-emerald-500/20">
                  <div className="flex items-start gap-4">
                    <span className="text-3xl">💡</span>
                    <div>
                      <h3 className="text-white font-semibold mb-1">Pro Tip</h3>
                      <p className="text-neutral-400 text-sm">
                        Use the 👍👎 buttons to train our ML model. Your feedback helps us improve recommendations for similar travelers!
                      </p>
                    </div>
                  </div>
                </div>
              )}
            </section>
          </div>
        )}
      </main>
    </div>
  );
}
