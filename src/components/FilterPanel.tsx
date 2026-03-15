"use client";

import { useState } from "react";
import { categories, Category } from "../data/destinations";

interface FilterPanelProps {
  onFilterChange: (filters: {
    maxDistance?: number;
    maxDriveTime?: number;
    categories?: Category[];
  }) => void;
}

export function FilterPanel({ onFilterChange }: FilterPanelProps) {
  const [maxDistance, setMaxDistance] = useState<number | undefined>(undefined);
  const [maxDriveTime, setMaxDriveTime] = useState<number | undefined>(undefined);
  const [selectedCategories, setSelectedCategories] = useState<Category[]>([]);

  const handleCategoryToggle = (cat: Category) => {
    const newCategories = selectedCategories.includes(cat)
      ? selectedCategories.filter((c) => c !== cat)
      : [...selectedCategories, cat];
    
    setSelectedCategories(newCategories);
    onFilterChange({
      maxDistance,
      maxDriveTime,
      categories: newCategories.length > 0 ? newCategories : undefined,
    });
  };

  const handleApply = () => {
    onFilterChange({
      maxDistance,
      maxDriveTime,
      categories: selectedCategories.length > 0 ? selectedCategories : undefined,
    });
  };

  const distanceOptions = [
    { value: undefined, label: "Any Distance" },
    { value: 100, label: "Under 100 km" },
    { value: 200, label: "Under 200 km" },
    { value: 300, label: "Under 300 km" },
    { value: 400, label: "Under 400 km" },
  ];

  const timeOptions = [
    { value: undefined, label: "Any Duration" },
    { value: 2, label: "Under 2 hours" },
    { value: 4, label: "Under 4 hours" },
    { value: 6, label: "Under 6 hours" },
    { value: 8, label: "Under 8 hours" },
  ];

  return (
    <div className="bg-neutral-900 rounded-2xl p-5 border border-neutral-800">
      <h3 className="text-white font-semibold mb-4">Filters</h3>
      
      <div className="mb-4">
        <label className="text-neutral-400 text-sm mb-2 block">Max Distance</label>
        <select
          value={maxDistance ?? ""}
          onChange={(e) => {
            setMaxDistance(e.target.value ? Number(e.target.value) : undefined);
          }}
          className="w-full bg-neutral-800 border border-neutral-700 rounded-xl px-4 py-3 text-white"
        >
          {distanceOptions.map((opt) => (
            <option key={opt.label} value={opt.value ?? ""}>
              {opt.label}
            </option>
          ))}
        </select>
      </div>

      <div className="mb-4">
        <label className="text-neutral-400 text-sm mb-2 block">Drive Time</label>
        <select
          value={maxDriveTime ?? ""}
          onChange={(e) => {
            setMaxDriveTime(e.target.value ? Number(e.target.value) : undefined);
          }}
          className="w-full bg-neutral-800 border border-neutral-700 rounded-xl px-4 py-3 text-white"
        >
          {timeOptions.map((opt) => (
            <option key={opt.label} value={opt.value ?? ""}>
              {opt.label}
            </option>
          ))}
        </select>
      </div>

      <div className="mb-4">
        <label className="text-neutral-400 text-sm mb-2 block">Categories</label>
        <div className="flex flex-wrap gap-2">
          {categories.slice(0, 8).map((cat) => (
            <button
              key={cat.id}
              onClick={() => handleCategoryToggle(cat.id)}
              className={`px-3 py-2 rounded-lg text-sm transition-colors ${
                selectedCategories.includes(cat.id)
                  ? "bg-emerald-500 text-white"
                  : "bg-neutral-800 text-neutral-400 hover:bg-neutral-700"
              }`}
            >
              {cat.emoji} {cat.name}
            </button>
          ))}
        </div>
      </div>

      <button
        onClick={handleApply}
        className="w-full py-3 bg-emerald-500 hover:bg-emerald-600 text-white rounded-xl font-medium transition-colors"
      >
        Apply Filters
      </button>

      {(maxDistance || maxDriveTime || selectedCategories.length > 0) && (
        <button
          onClick={() => {
            setMaxDistance(undefined);
            setMaxDriveTime(undefined);
            setSelectedCategories([]);
            onFilterChange({});
          }}
          className="w-full mt-2 py-2 text-neutral-400 text-sm hover:text-white transition-colors"
        >
          Clear All Filters
        </button>
      )}
    </div>
  );
}
