import Link from "next/link"
import { ArrowLeft, Sparkles } from "lucide-react"
import { Button } from "@/components/ui/button"

export default function NotFound() {
  return <main className="flex min-h-screen items-center justify-center bg-background px-4 text-foreground"><div className="max-w-md text-center"><span className="mx-auto flex size-12 items-center justify-center rounded-2xl bg-primary text-primary-foreground"><Sparkles className="size-6" /></span><p className="mt-8 text-sm font-medium text-primary">StudyMate AI</p><h1 className="mt-2 text-5xl font-semibold tracking-tight">Page not found</h1><p className="mt-4 leading-7 text-muted-foreground">That study path does not exist. Let&apos;s get you back to a useful next step.</p><Button asChild className="mt-7"><Link href="/"><ArrowLeft className="mr-2 size-4" />Back home</Link></Button></div></main>
}
