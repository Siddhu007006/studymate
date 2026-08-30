"use client"

import { useState } from "react"
import Link from "next/link"
import { Menu, Sparkles, X } from "lucide-react"
import { Button } from "@/components/ui/button"
import { ThemeToggle } from "@/components/theme-toggle"

export function SiteNav() {
  const [open, setOpen] = useState(false)
  return <header className="sticky top-0 z-20 border-b border-border/70 bg-background/90 backdrop-blur"><div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-4 sm:px-6"><Link href="/" className="flex items-center gap-2 font-semibold" onClick={() => setOpen(false)}><span className="flex size-9 items-center justify-center rounded-xl bg-primary text-primary-foreground"><Sparkles className="size-5" /></span>StudyMate AI</Link><nav className="hidden items-center gap-6 text-sm text-muted-foreground md:flex" aria-label="Main navigation"><Link href="/" className="hover:text-foreground">Home</Link><Link href="/study" className="hover:text-foreground">Study</Link><Link href="/about" className="hover:text-foreground">About</Link></nav><div className="flex items-center gap-2"><ThemeToggle /><Button asChild size="sm" className="hidden sm:inline-flex"><Link href="/study">Start Studying</Link></Button><Button variant="ghost" size="icon" className="md:hidden" aria-label={open ? "Close menu" : "Open menu"} aria-expanded={open} onClick={() => setOpen((value) => !value)}>{open ? <X /> : <Menu />}</Button></div></div>{open && <nav className="border-t border-border/70 px-4 py-3 md:hidden" aria-label="Mobile navigation"><div className="mx-auto flex max-w-6xl flex-col gap-1"><Link href="/" className="rounded-lg px-3 py-2 text-sm hover:bg-muted" onClick={() => setOpen(false)}>Home</Link><Link href="/study" className="rounded-lg px-3 py-2 text-sm hover:bg-muted" onClick={() => setOpen(false)}>Study</Link><Link href="/about" className="rounded-lg px-3 py-2 text-sm hover:bg-muted" onClick={() => setOpen(false)}>About</Link><Button asChild className="mt-2"><Link href="/study" onClick={() => setOpen(false)}>Start Studying</Link></Button></div></nav>}</header>
}
