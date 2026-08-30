"use client"

import type { ResponseStyle } from "@/lib/types/api"

const styles: { id: ResponseStyle; label: string; description: string }[] = [
  { id: "quick_revision", label: "Quick Revision", description: "Essentials, fast" },
  { id: "detailed_learning", label: "Detailed Learning", description: "Build understanding" },
  { id: "exam_preparation", label: "Exam Preparation", description: "Focus on practice" },
]

export function ResponseStyleSelector({ value, onChange }: { value: ResponseStyle; onChange: (value: ResponseStyle) => void }) {
  return (
    <fieldset className="mt-6">
      <legend className="text-sm font-medium">Response style</legend>
      <div className="mt-2 grid gap-2 sm:grid-cols-3">
        {styles.map((style) => (
          <button type="button" key={style.id} onClick={() => onChange(style.id)} aria-pressed={value === style.id} className={`rounded-lg border p-3 text-left transition focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring ${value === style.id ? "border-primary bg-primary/5" : "border-border bg-card hover:border-primary/40"}`}>
            <span className="block text-sm font-medium">{style.label}</span>
            <span className="mt-1 block text-xs text-muted-foreground">{style.description}</span>
          </button>
        ))}
      </div>
    </fieldset>
  )
}
