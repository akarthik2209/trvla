"use client";

import { useState } from "react";
import { RecommendationResult } from "../lib/recommendations";
import { Destination, categories, Category } from "../data/destinations";

interface DestinationCardProps {
  result: RecommendationResult;
  rank: number;
  onFeedback?: (id: string, liked: boolean) => void;
}

export function DestinationCard({ result, rank, onFeedback }: DestinationCardProps) {
  const [isExpanded, setIsExpanded] = useState(false);
  const [feedback, setFeedback] = useState<"liked" | "disliked" | null>(null);
  const { destination, matchPercentage, scores } = result;

  const handleFeedback = (liked: boolean) => {
    setFeedback(liked ? "liked" : "disliked");
    onFeedback?.(destination.id, liked);
  };

  const getCategoryEmoji = (cat: string) => {
    const found = categories.find(c => c.id === cat);
    return found?.emoji || "📍";
  };

  const getTierColor = (tier: string) => {
    switch (tier) {
      case "budget": return "text-emerald-400";
      case "moderate": return "text-blue-400";
      case "premium": return "text-purple-400";
      case "luxury": return "text-amber-400";
      default: return "text-neutral-400";
    }
  };

  const tierNames: Record<string, string> = {
    budget: "₹",
    moderate: "₹₹",
    premium: "₹₹₹",
    luxury: "₹₹₹₹",
  };

  const rankEmoji = rank === 1 ? "🥇" : rank === 2 ? "🥈" : rank === 3 ? "🥉" : rank === 5 ? "💎" : `#${rank}`;

  return (
    <div className="bg-neutral-900 rounded-3xl overflow-hidden border border-neutral-800 hover:border-neutral-700 transition-all duration-300">
      <div className="relative">
        <img
          src={destination.imageUrl}
          alt={destination.name}
          className="w-full h-48 object-cover"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-neutral-900 via-transparent to-transparent" />
        
        <div className="absolute top-4 left-4 flex items-center gap-3">
          <span className="text-2xl">{rankEmoji}</span>
          <div className="bg-emerald-500 text-white px-3 py-1 rounded-full text-sm font-semibold">
            {matchPercentage}% Match
          </div>
        </div>

        <div className="absolute top-4 right-4">
          <span className={`text-2xl font-bold ${getTierColor(destination.budgetTier)}`}>
            {tierNames[destination.budgetTier]}
          </span>
        </div>

        <div className="absolute bottom-4 left-4 right-4">
          <h3 className="text-2xl font-bold text-white mb-1">{destination.name}</h3>
          <p className="text-neutral-300 text-sm">{destination.state}</p>
        </div>
      </div>

      <div className="p-5">
        <div className="flex flex-wrap gap-2 mb-4">
          {destination.categories.slice(0, 3).map((cat) => (
            <span
              key={cat}
              className="px-3 py-1 bg-neutral-800 rounded-full text-xs text-neutral-300"
            >
              {getCategoryEmoji(cat)} {cat.replace(/_/g, " ")}
            </span>
          ))}
        </div>

        <p className="text-neutral-400 text-sm mb-4 line-clamp-2">{destination.description}</p>

        <div className="flex items-center justify-between text-sm mb-4">
          <div className="flex items-center gap-4">
            <div className="flex items-center gap-1 text-neutral-400">
              <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
              </svg>
              <span>{destination.distanceKm} km</span>
            </div>
            <div className="flex items-center gap-1 text-neutral-400">
              <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <span>{destination.driveTimeHours}h</span>
            </div>
          </div>
          <div className="flex items-center gap-1 text-amber-400">
            <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
              <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
            </svg>
            <span>{destination.rating}</span>
          </div>
        </div>

        <div className="flex items-center justify-between text-sm text-neutral-400 mb-4">
          <span>Avg. hotel: ₹{destination.avgHotelPrice.toLocaleString()}/night</span>
          <span>{destination.reviewCount.toLocaleString()} reviews</span>
        </div>

        {isExpanded && (
          <div className="mb-4 p-4 bg-neutral-800 rounded-xl animate-in fade-in slide-in-from-top-2">
            <h4 className="text-white font-semibold mb-2">Highlights</h4>
            <div className="flex flex-wrap gap-2">
              {destination.highlights.map((h, i) => (
                <span key={i} className="px-2 py-1 bg-neutral-700 rounded text-xs text-neutral-300">
                  {h}
                </span>
              ))}
            </div>
          </div>
        )}

        <div className="flex items-center gap-2">
          <button
            onClick={() => setIsExpanded(!isExpanded)}
            className="flex-1 py-3 bg-neutral-800 hover:bg-neutral-700 rounded-xl text-white font-medium transition-colors"
          >
            {isExpanded ? "Show Less" : "View Details"}
          </button>
          
          <button
            onClick={() => handleFeedback(true)}
            disabled={feedback !== null}
            className={`p-3 rounded-xl transition-colors ${
              feedback === "liked"
                ? "bg-emerald-500 text-white"
                : "bg-neutral-800 hover:bg-neutral-700 text-neutral-400"
            }`}
          >
            👍
          </button>
          <button
            onClick={() => handleFeedback(false)}
            disabled={feedback !== null}
            className={`p-3 rounded-xl transition-colors ${
              feedback === "disliked"
                ? "bg-red-500 text-white"
                : "bg-neutral-800 hover:bg-neutral-700 text-neutral-400"
            }`}
          >
            👎
          </button>
        </div>

        {feedback && (
          <p className="text-center text-emerald-400 text-sm mt-3 animate-in fade-in">
            Thanks for your feedback!
          </p>
        )}
      </div>
    </div>
  );
}
