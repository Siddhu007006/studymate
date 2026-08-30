export type Difficulty = "easy" | "medium" | "hard"
export type ExplanationDifficulty = "beginner" | "intermediate" | "advanced"
export type ResponseStyle = "quick_revision" | "detailed_learning" | "exam_preparation"

export interface SummarizeRequest { content: string; response_style: ResponseStyle }
export interface QuizRequest { content: string; question_count: number; difficulty: Difficulty; response_style: ResponseStyle }
export interface ExplainRequest { topic: string; difficulty: ExplanationDifficulty; response_style: ResponseStyle }
export interface ImproveRequest { question: string; answer: string; response_style: ResponseStyle }

export interface ImportantTerm { term: string; definition: string }
export interface SummarizeResponse {
  summary: string
  key_points: string[]
  important_terms: ImportantTerm[]
  revision_tips: string[]
}
export interface QuizQuestion { question: string; options: string[]; correct_answer: string; explanation: string }
export interface QuizResponse { questions: QuizQuestion[] }
export interface ExplainResponse {
  topic: string
  explanation: string
  analogy: string
  example: string
  key_takeaways: string[]
  common_mistakes: string[]
}
export interface ImproveResponse {
  improved_answer: string
  strengths: string[]
  improvements: string[]
  technical_corrections: string[]
}
export type StudyResult = SummarizeResponse | QuizResponse | ExplainResponse | ImproveResponse
export interface ApiErrorPayload { error?: { code?: string; message?: string; details?: unknown }; detail?: string | { msg?: string }[]; message?: string }
export class ApiError extends Error { constructor(message: string, public status?: number) { super(message); this.name = "ApiError" } }
