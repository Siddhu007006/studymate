"use client"
import { useCallback, useState } from "react"
import { explainConcept, generateQuiz, improveAnswer, summarizeNotes } from "@/lib/services/api"
import type { Difficulty, ExplanationDifficulty, ResponseStyle, StudyResult } from "@/lib/types/api"

export type Utility = "summarize" | "quiz" | "explain" | "improve"
export function useStudyMate(initialUtility: Utility = "summarize") {
  const [utility, setUtility] = useState<Utility>(initialUtility)
  const [input, setInput] = useState({ content: "", topic: "", question: "", answer: "", questionCount: 10, difficulty: "medium" as Difficulty, explainDifficulty: "beginner" as ExplanationDifficulty, responseStyle: "detailed_learning" as ResponseStyle })
  const [result, setResult] = useState<StudyResult | null>(null)
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(false)
  const submit = useCallback(async () => {
    setError("")
    if ((utility === "summarize" || utility === "quiz") && !input.content.trim()) return setError("Please enter some notes first.")
    if (utility === "explain" && !input.topic.trim()) return setError("Please enter a concept to explain.")
    if (utility === "improve" && (!input.question.trim() || !input.answer.trim())) return setError("Please enter both the question and your answer.")
    setLoading(true)
    try {
      const next = utility === "summarize" ? await summarizeNotes({ content: input.content, response_style: input.responseStyle }) : utility === "quiz" ? await generateQuiz({ content: input.content, question_count: input.questionCount, difficulty: input.difficulty, response_style: input.responseStyle }) : utility === "explain" ? await explainConcept({ topic: input.topic, difficulty: input.explainDifficulty, response_style: input.responseStyle }) : await improveAnswer({ question: input.question, answer: input.answer, response_style: input.responseStyle })
      setResult(next)
    } catch (err) { setError(err instanceof Error ? err.message : "Something went wrong while generating your result.") } finally { setLoading(false) }
  }, [input, utility])
  const reset = () => { setResult(null); setError(""); setInput((state) => ({ ...state, content: "", topic: "", question: "", answer: "" })) }
  return { utility, setUtility: (next: Utility) => { setUtility(next); setResult(null); setError("") }, input, setInput, result, error, loading, submit, reset }
}
