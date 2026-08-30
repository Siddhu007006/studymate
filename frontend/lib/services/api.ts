import type { ExplainRequest, ExplainResponse, ImproveRequest, ImproveResponse, QuizRequest, QuizResponse, SummarizeRequest, SummarizeResponse, ApiErrorPayload } from "@/lib/types/api"
import { ApiError } from "@/lib/types/api"

const baseUrl = (process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000").replace(/\/$/, "")

// The backend's canonical error shape is { error: { code, message, details? } }.
// Older FastAPI shapes ({ detail }) are kept as fallbacks.
function extractErrorMessage(payload: unknown): string | undefined {
  if (!payload || typeof payload !== "object") return undefined
  const error = (payload as { error?: { message?: unknown } }).error
  if (error && typeof error === "object" && typeof error.message === "string" && error.message) return error.message
  const detail = (payload as { detail?: unknown }).detail
  if (Array.isArray(detail)) {
    const joined = detail.map((item) => (item && typeof item === "object" && "msg" in item ? String((item as { msg?: unknown }).msg) : "")).filter(Boolean).join(", ")
    if (joined) return joined
  }
  if (typeof detail === "string" && detail) return detail
  const message = (payload as { message?: unknown }).message
  if (typeof message === "string" && message) return message
  return undefined
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const controller = new AbortController()
  const timeout = window.setTimeout(() => controller.abort(), 3600000)
  try {
    const response = await fetch(`${baseUrl}/api/v1${path}`, { ...init, signal: controller.signal, headers: { "Content-Type": "application/json", ...init?.headers } })
    const payload = await response.json().catch(() => null) as ApiErrorPayload | T | null
    if (!response.ok) {
      const message = extractErrorMessage(payload) ?? "The server could not process that request."
      throw new ApiError(message, response.status)
    }
    if (!payload || typeof payload !== "object") throw new ApiError("The server returned an unexpected response.", response.status)
    return payload as T
  } catch (error) {
    if (error instanceof ApiError) throw error
    if (error instanceof DOMException && error.name === "AbortError") throw new ApiError("The request timed out. Please try again.")
    throw new ApiError("StudyMate could not reach the backend. Check your connection and try again.")
  } finally { window.clearTimeout(timeout) }
}

const post = <T>(path: string, body: unknown) => request<T>(path, { method: "POST", body: JSON.stringify(body) })
export const checkHealth = () => request<{ status: string }>("/health")
export const summarizeNotes = (body: SummarizeRequest) => post<SummarizeResponse>("/summarize", body)
export const generateQuiz = (body: QuizRequest) => post<QuizResponse>("/quiz", body)
export const explainConcept = (body: ExplainRequest) => post<ExplainResponse>("/explain", body)
export const improveAnswer = (body: ImproveRequest) => post<ImproveResponse>("/improve", body)
