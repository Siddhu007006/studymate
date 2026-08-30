"use client"

import { useState } from "react"
import Link from "next/link"
import { ArrowRight, BookOpen, Brain, CheckCircle2, ChevronRight, Lightbulb, Sparkles, WandSparkles } from "lucide-react"
import { Button } from "@/components/ui/button"
import { ThemeToggle } from "@/components/theme-toggle"
import { motion } from "framer-motion"
import { Reveal, Stagger, staggerItem, FloatIn } from "@/components/motion"

const tools = [
  { id: "summarize", title: "Summarize Notes", description: "Turn long notes into focused revision material.", icon: BookOpen },
  { id: "quiz", title: "Generate Quiz", description: "Test your understanding with multiple-choice questions.", icon: Brain },
  { id: "explain", title: "Explain Concept", description: "Make difficult topics easier to understand.", icon: Lightbulb },
  { id: "improve", title: "Improve Answer", description: "Build clearer, stronger answers for assessments.", icon: WandSparkles },
] as const

const steps = [
  { title: "Choose a tool", body: "Pick the kind of help you need, from a quick summary to a stronger written answer." },
  { title: "Add your content", body: "Share notes, a topic, or an answer. StudyMate keeps the input focused on your task." },
  { title: "Get an AI-powered result", body: "Receive a structured result you can read, copy, and use in your next study session." },
]

const styles = {
  quick_revision: { label: "Quick Revision", body: "A concise overview with the essentials front and center." },
  detailed_learning: { label: "Detailed Learning", body: "A fuller explanation that connects ideas and builds understanding." },
  exam_preparation: { label: "Exam Preparation", body: "A focused format that highlights likely gaps, key terms, and practice points." },
} as const

export default function StudyMateHome() {
  const [activeStep, setActiveStep] = useState(0)
  const [activeStyle, setActiveStyle] = useState<keyof typeof styles>("detailed_learning")

  return (
    <main id="top" className="min-h-screen bg-background text-foreground">
      <motion.header initial={{ y: -18, opacity: 0 }} animate={{ y: 0, opacity: 1 }} transition={{ duration: 0.5 }} className="sticky top-0 z-20 border-b border-border/70 bg-background/90 backdrop-blur">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-4 sm:px-6">
          <Link href="/" className="flex items-center gap-2 font-semibold" aria-label="StudyMate AI home">
            <span className="flex size-9 items-center justify-center rounded-xl bg-primary text-primary-foreground"><Sparkles className="size-5" /></span>
            StudyMate AI
          </Link>
          <nav className="hidden items-center gap-6 text-sm text-muted-foreground md:flex" aria-label="Main navigation">
            <Link href="/" className="text-foreground">Home</Link>
            <Link href="/study" className="transition hover:text-foreground">Study</Link>
            <Link href="/about" className="transition hover:text-foreground">About</Link>
          </nav>
          <div className="flex items-center gap-2"><ThemeToggle /><Button asChild size="sm"><Link href="/study">Start Studying</Link></Button></div>
        </div>
      </motion.header>

      <div className="mx-auto max-w-6xl px-4 pb-20 sm:px-6">
        <Reveal className="max-w-3xl pb-16 pt-16 sm:pb-24 sm:pt-24">
          <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-primary/20 bg-primary/5 px-3 py-1 text-xs font-medium text-primary"><Sparkles className="size-3.5" />Your focused AI study companion</div>
          <h1 className="text-balance text-5xl font-semibold tracking-tight sm:text-7xl">Study Smarter with AI</h1>
          <p className="mt-6 max-w-2xl text-pretty text-lg leading-8 text-muted-foreground">Turn your notes, questions, and answers into useful study material with focused AI tools built for students.</p>
          <div className="mt-8 flex flex-col gap-3 sm:flex-row"><Button asChild size="lg"><Link href="/study">Start Studying <ArrowRight className="ml-2 size-4" /></Link></Button><Button asChild size="lg" variant="outline"><a href="#tools">Explore Tools</a></Button></div>
        </Reveal>

        <section id="tools" className="scroll-mt-24 border-t border-border/70 py-16 sm:py-20" aria-labelledby="tools-heading">
          <div className="mb-7"><p className="text-sm font-medium text-primary">Choose your next move</p><h2 id="tools-heading" className="mt-1 text-3xl font-semibold">Four tools for focused study</h2></div>
          <Stagger className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
            {tools.map(({ id, title, description, icon: Icon }) => <motion.div key={id} variants={staggerItem}><Link href={`/study?tool=${id}`} className="group block rounded-xl border border-border bg-card p-5 transition hover:-translate-y-0.5 hover:border-primary/40 hover:shadow-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"><Icon className="size-5 text-primary" /><h3 className="mt-8 font-semibold">{title}</h3><p className="mt-2 text-sm leading-6 text-muted-foreground">{description}</p><span className="mt-5 inline-flex items-center text-sm font-medium text-primary">Open tool <ChevronRight className="ml-1 size-4 transition group-hover:translate-x-0.5" /></span></Link></motion.div>)}
          </Stagger>
        </section>

        <section className="border-t border-border/70 py-16 sm:py-20" aria-labelledby="how-heading">
          <div className="grid gap-8 lg:grid-cols-[0.8fr_1.2fr] lg:items-start"><div><p className="text-sm font-medium text-primary">How it works</p><h2 id="how-heading" className="mt-1 text-3xl font-semibold">A simple flow for better study sessions</h2></div><div className="space-y-2">{steps.map((step, index) => <button type="button" key={step.title} onClick={() => setActiveStep(index)} className={`flex w-full items-center gap-4 rounded-xl border p-4 text-left transition focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring ${activeStep === index ? "border-primary/40 bg-primary/5" : "border-border bg-card hover:border-primary/30"}`} aria-pressed={activeStep === index}><span className="flex size-8 shrink-0 items-center justify-center rounded-full bg-primary/10 text-sm font-semibold text-primary">{index + 1}</span><span className="flex-1"><span className="block font-medium">{step.title}</span><span className="mt-1 block text-sm leading-6 text-muted-foreground">{activeStep === index ? step.body : "Select to learn more."}</span></span><CheckCircle2 className={`size-5 ${activeStep === index ? "text-primary" : "text-muted-foreground/40"}`} /></button>)}</div></div>
        </section>

        <section className="border-t border-border/70 py-16 sm:py-20" aria-labelledby="style-heading"><div className="mx-auto max-w-3xl text-center"><p className="text-sm font-medium text-primary">Response styles</p><h2 id="style-heading" className="mt-1 text-3xl font-semibold">Choose how you want to learn</h2><div className="mt-7 flex flex-wrap justify-center gap-2">{Object.entries(styles).map(([id, style]) => <button type="button" key={id} onClick={() => setActiveStyle(id as keyof typeof styles)} className={`rounded-full border px-4 py-2 text-sm font-medium transition focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring ${activeStyle === id ? "border-primary bg-primary text-primary-foreground" : "border-border bg-card hover:border-primary/40"}`} aria-pressed={activeStyle === id}>{style.label}</button>)}</div><div className="mt-6 rounded-xl border border-border bg-card p-6 text-left shadow-sm" aria-live="polite"><p className="font-semibold">{styles[activeStyle].label}</p><p className="mt-2 leading-7 text-muted-foreground">{styles[activeStyle].body} This is a preview of the experience; your real result is generated in the Study workspace.</p></div></div></section>

        <Reveal><FloatIn><section className="rounded-2xl border border-primary/20 bg-primary/5 px-6 py-10 text-center sm:px-10"><h2 className="text-3xl font-semibold">Ready to make your next session count?</h2><p className="mx-auto mt-3 max-w-xl leading-7 text-muted-foreground">Choose a tool and turn your study material into a clearer next step.</p><Button asChild className="mt-6"><Link href="/study">Start Studying <ArrowRight className="ml-2 size-4" /></Link></Button></section></FloatIn></Reveal>
      </div>
      <footer className="border-t border-border/70 px-4 py-6 text-center text-sm text-muted-foreground"><p>StudyMate AI — study with more focus.</p></footer>
    </main>
  )
}
