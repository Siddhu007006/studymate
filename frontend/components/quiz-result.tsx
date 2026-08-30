"use client"

import { useEffect, useState } from "react"
import { Check, ClipboardList, RotateCcw, X } from "lucide-react"
import { Button } from "@/components/ui/button"
import type { QuizQuestion } from "@/lib/types/api"

export function QuizResult({ questions, difficulty }: { questions: QuizQuestion[]; difficulty?: string }) {
  const [answers, setAnswers] = useState<Record<number, string>>({})
  const [submitted, setSubmitted] = useState(false)

  // A new generation produces a new questions array; start a fresh attempt for it.
  useEffect(() => {
    setAnswers({})
    setSubmitted(false)
  }, [questions])

  const answeredCount = Object.keys(answers).length
  const allAnswered = answeredCount === questions.length
  const score = questions.filter((question, index) => answers[index] === question.correct_answer).length
  const levelLabel = difficulty ? `${difficulty.charAt(0).toUpperCase()}${difficulty.slice(1)} difficulty` : ""

  const select = (index: number, option: string) => {
    if (submitted) return
    setAnswers((current) => ({ ...current, [index]: option }))
  }

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-border bg-card p-4">
        <p className="flex items-center gap-2 text-sm text-muted-foreground">
          <ClipboardList className="size-4" />
          {questions.length} questions{levelLabel ? ` · ${levelLabel}` : ""}
        </p>
        {submitted && <p className="text-sm font-semibold">Score: {score}/{questions.length}</p>}
      </div>

      {questions.map((question, index) => {
        const chosen = answers[index]
        return (
          <section key={index} className="rounded-xl border border-border bg-card p-4">
            <h3 className="mb-3 text-sm font-semibold text-primary">Question {index + 1}</h3>
            <p className="font-medium">{question.question}</p>
            <div className="mt-3 grid gap-2 sm:grid-cols-2">
              {question.options?.map((option) => {
                const isChosen = chosen === option
                const isCorrect = question.correct_answer === option
                return (
                  <button
                    type="button"
                    key={option}
                    onClick={() => select(index, option)}
                    disabled={submitted}
                    aria-pressed={isChosen}
                    className={`flex items-center justify-between gap-2 rounded-lg border p-3 text-left text-sm transition ${
                      submitted
                        ? isCorrect
                          ? "border-emerald-500/50 bg-emerald-500/10 font-medium"
                          : isChosen
                            ? "border-destructive/50 bg-destructive/10"
                            : "border-border opacity-70"
                        : isChosen
                          ? "border-primary bg-primary/5 font-medium"
                          : "border-border hover:border-primary/40"
                    }`}
                  >
                    <span>{option}</span>
                    {submitted && isCorrect && <Check className="size-4 shrink-0 text-emerald-600 dark:text-emerald-400" />}
                    {submitted && !isCorrect && isChosen && <X className="size-4 shrink-0 text-destructive" />}
                  </button>
                )
              })}
            </div>
            {submitted && (
              <div className="mt-3 space-y-1 text-sm">
                <p className={chosen === question.correct_answer ? "font-medium text-emerald-600 dark:text-emerald-400" : "font-medium text-destructive"}>
                  {chosen === question.correct_answer
                    ? "Correct!"
                    : `Your answer: ${chosen ?? "—"} · Correct answer: ${question.correct_answer}`}
                </p>
                <p className="text-muted-foreground">{question.explanation}</p>
              </div>
            )}
          </section>
        )
      })}

      <div className="flex items-center justify-between gap-3">
        <p className="text-xs text-muted-foreground">
          {submitted ? "Review your answers above." : allAnswered ? "All questions answered — ready to submit." : `Answered ${answeredCount} of ${questions.length} questions`}
        </p>
        {submitted ? (
          <Button variant="outline" size="sm" onClick={() => { setAnswers({}); setSubmitted(false) }}>
            <RotateCcw className="mr-2 size-4" />Retake quiz
          </Button>
        ) : (
          <Button size="sm" onClick={() => setSubmitted(true)} disabled={!allAnswered}>
            <Check className="mr-2 size-4" />Submit answers
          </Button>
        )}
      </div>
    </div>
  )
}
