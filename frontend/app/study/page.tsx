import StudyMateWorkspace from "@/components/study-mate-workspace"
import type { Utility } from "@/hooks/use-study-mate"

type StudyPageProps = {
  searchParams: Promise<{ tool?: string }>
}

const validTools: Utility[] = ["summarize", "quiz", "explain", "improve"]

export default async function StudyPage({ searchParams }: StudyPageProps) {
  const params = await searchParams
  const initialUtility = validTools.includes(params.tool as Utility) ? (params.tool as Utility) : "summarize"
  return <StudyMateWorkspace initialUtility={initialUtility} />
}
