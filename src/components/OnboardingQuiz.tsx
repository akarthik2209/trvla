"use client";

import { useState } from "react";
import { groupTypes, budgetTiers, travelDurations, interests, BudgetTier, GroupType, TravelDuration } from "../data/destinations";

interface QuizProps {
  onComplete: (preferences: {
    groupType: GroupType;
    budgetTier: BudgetTier;
    duration: TravelDuration;
    interests: string[];
  }) => void;
}

const steps = [
  {
    key: "groupType",
    title: "Who's traveling?",
    subtitle: "Select your group type",
  },
  {
    key: "budgetTier",
    title: "What's your budget?",
    subtitle: "Per person for the trip",
  },
  {
    key: "duration",
    title: "How long?",
    subtitle: "Duration of your trip",
  },
  {
    key: "interests",
    title: "What do you love?",
    subtitle: "Pick all that interest you",
  },
];

export function OnboardingQuiz({ onComplete }: QuizProps) {
  const [currentStep, setCurrentStep] = useState(0);
  const [preferences, setPreferences] = useState({
    groupType: null as GroupType | null,
    budgetTier: null as BudgetTier | null,
    duration: null as TravelDuration | null,
    interests: [] as string[],
  });
  const [isAnimating, setIsAnimating] = useState(false);

  const handleSelect = (key: string, value: string | string[]) => {
    setIsAnimating(true);
    setTimeout(() => {
      setPreferences((prev) => ({ ...prev, [key]: value }));
      
      if (currentStep < steps.length - 1) {
        setCurrentStep((prev) => prev + 1);
      } else {
        if (key === "interests") {
          onComplete({
            groupType: preferences.groupType!,
            budgetTier: preferences.budgetTier!,
            duration: preferences.duration!,
            interests: value as string[],
          });
        }
      }
      setIsAnimating(false);
    }, 200);
  };

  const handleBack = () => {
    if (currentStep > 0) {
      setIsAnimating(true);
      setTimeout(() => {
        setCurrentStep((prev) => prev - 1);
        setIsAnimating(false);
      }, 200);
    }
  };

  const toggleInterest = (interest: string) => {
    setPreferences((prev) => ({
      ...prev,
      interests: prev.interests.includes(interest)
        ? prev.interests.filter((i) => i !== interest)
        : [...prev.interests, interest],
    }));
  };

  const canProceed = () => {
    const step = steps[currentStep];
    if (step.key === "groupType") return preferences.groupType;
    if (step.key === "budgetTier") return preferences.budgetTier;
    if (step.key === "duration") return preferences.duration;
    if (step.key === "interests") return preferences.interests.length >= 2;
    return false;
  };

  const handleFinish = () => {
    if (preferences.groupType && preferences.budgetTier && preferences.duration && preferences.interests.length >= 2) {
      onComplete({
        groupType: preferences.groupType,
        budgetTier: preferences.budgetTier,
        duration: preferences.duration,
        interests: preferences.interests,
      });
    }
  };

  const step = steps[currentStep];

  return (
    <div className="min-h-screen bg-neutral-950 flex flex-col">
      <div className="p-6">
        <div className="flex items-center gap-2 mb-8">
          <span className="text-2xl">🧭</span>
          <h1 className="text-2xl font-bold text-white">YatraBuddy</h1>
        </div>
        
        <div className="flex gap-2 mb-8">
          {steps.map((_, idx) => (
            <div
              key={idx}
              className={`h-1 flex-1 rounded-full transition-all duration-300 ${
                idx <= currentStep ? "bg-emerald-500" : "bg-neutral-800"
              }`}
            />
          ))}
        </div>
      </div>

      <div className="flex-1 px-6 pb-8">
        <div
          className={`transition-all duration-300 ${
            isAnimating ? "opacity-0 translate-x-4" : "opacity-100 translate-x-0"
          }`}
        >
          <h2 className="text-3xl font-bold text-white mb-2">{step.title}</h2>
          <p className="text-neutral-400 mb-8">{step.subtitle}</p>

          {step.key === "groupType" && (
            <div className="grid grid-cols-2 gap-4">
              {groupTypes.map((type) => (
                <button
                  key={type.id}
                  onClick={() => handleSelect("groupType", type.id)}
                  className={`p-6 rounded-2xl border-2 transition-all duration-200 text-left ${
                    preferences.groupType === type.id
                      ? "border-emerald-500 bg-emerald-500/10"
                      : "border-neutral-800 bg-neutral-900 hover:border-neutral-700"
                  }`}
                >
                  <span className="text-4xl block mb-3">{type.emoji}</span>
                  <span className="text-white font-medium">{type.name}</span>
                </button>
              ))}
            </div>
          )}

          {step.key === "budgetTier" && (
            <div className="grid grid-cols-2 gap-4">
              {budgetTiers.map((tier) => (
                <button
                  key={tier.id}
                  onClick={() => handleSelect("budgetTier", tier.id)}
                  className={`p-6 rounded-2xl border-2 transition-all duration-200 text-left ${
                    preferences.budgetTier === tier.id
                      ? "border-emerald-500 bg-emerald-500/10"
                      : "border-neutral-800 bg-neutral-900 hover:border-neutral-700"
                  }`}
                >
                  <span className="text-white font-medium block">{tier.name}</span>
                  <span className="text-emerald-400 text-sm mt-1 block">{tier.range}</span>
                </button>
              ))}
            </div>
          )}

          {step.key === "duration" && (
            <div className="grid grid-cols-3 gap-4">
              {travelDurations.map((dur) => (
                <button
                  key={dur.id}
                  onClick={() => handleSelect("duration", dur.id)}
                  className={`p-6 rounded-2xl border-2 transition-all duration-200 ${
                    preferences.duration === dur.id
                      ? "border-emerald-500 bg-emerald-500/10"
                      : "border-neutral-800 bg-neutral-900 hover:border-neutral-700"
                  }`}
                >
                  <span className="text-white font-medium block">{dur.name}</span>
                </button>
              ))}
            </div>
          )}

          {step.key === "interests" && (
            <div>
              <div className="grid grid-cols-2 gap-3 mb-8">
                {interests.map((interest) => (
                  <button
                    key={interest}
                    onClick={() => toggleInterest(interest)}
                    className={`p-4 rounded-xl border-2 transition-all duration-200 text-left ${
                      preferences.interests.includes(interest)
                        ? "border-emerald-500 bg-emerald-500/10"
                        : "border-neutral-800 bg-neutral-900 hover:border-neutral-700"
                    }`}
                  >
                    <span className="text-white text-sm">{interest}</span>
                  </button>
                ))}
              </div>

              <button
                onClick={handleFinish}
                disabled={!canProceed()}
                className={`w-full py-4 rounded-2xl font-semibold text-lg transition-all duration-200 ${
                  canProceed()
                    ? "bg-emerald-500 text-white hover:bg-emerald-600"
                    : "bg-neutral-800 text-neutral-500 cursor-not-allowed"
                }`}
              >
                Get My Recommendations →
              </button>
            </div>
          )}
        </div>

        <div className="flex justify-between mt-8">
          <button
            onClick={handleBack}
            disabled={currentStep === 0}
            className={`px-6 py-3 rounded-xl font-medium transition-all duration-200 ${
              currentStep === 0
                ? "text-neutral-600 cursor-not-allowed"
                : "text-white hover:bg-neutral-800"
            }`}
          >
            ← Back
          </button>

          {step.key !== "interests" && (
            <button
              onClick={() => {
                const step = steps[currentStep];
                if (step.key === "groupType" && preferences.groupType) {
                  handleSelect("groupType", preferences.groupType);
                } else if (step.key === "budgetTier" && preferences.budgetTier) {
                  handleSelect("budgetTier", preferences.budgetTier);
                } else if (step.key === "duration" && preferences.duration) {
                  handleSelect("duration", preferences.duration);
                }
              }}
              disabled={!canProceed()}
              className={`px-8 py-3 rounded-xl font-medium transition-all duration-200 ${
                canProceed()
                  ? "bg-emerald-500 text-white hover:bg-emerald-600"
                  : "bg-neutral-800 text-neutral-500 cursor-not-allowed"
              }`}
            >
              Next →
            </button>
          )}
        </div>
      </div>
    </div>
  );
}
