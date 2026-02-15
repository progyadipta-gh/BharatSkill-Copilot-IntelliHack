'use client';

import { useRouter } from 'next/navigation';
import { useAuth } from '@/lib/auth-context';
import { Button } from '@/components/ui/button';
import { ThemeToggle } from '@/components/theme-toggle';
import { useEffect } from 'react';

export default function Home() {
  const { user, isLoading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!isLoading && user) {
      router.push('/dashboard');
    }
  }, [user, isLoading, router]);

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-background">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary mx-auto mb-4"></div>
          <p className="text-muted-foreground">Loading...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-background via-background to-primary/10">
      <header className="border-b border-border/50 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
          <div className="text-2xl font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">
            BharatSkill Copilot
          </div>
          <div className="flex gap-4 items-center">
            <ThemeToggle />
            <Button variant="outline" onClick={() => router.push('/login')}>
              Login
            </Button>
            <Button onClick={() => router.push('/signup')} className="bg-primary hover:bg-primary/90">
              Sign up
            </Button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-20">
        <div className="grid md:grid-cols-2 gap-12 items-center">
          <div>
            <h1 className="text-5xl font-bold mb-6 leading-tight">
              Learn <span className="bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">Smarter</span> with AI
            </h1>
            <p className="text-xl text-muted-foreground mb-8 leading-relaxed">
              BharatSkill Copilot is your personal AI learning assistant. Get real-time help, track your progress, and master new skills in English or Hindi.
            </p>
            <div className="flex flex-col sm:flex-row gap-4">
              <Button
                size="lg"
                onClick={() => router.push('/signup')}
                className="bg-primary hover:bg-primary/90 text-primary-foreground"
              >
                Get Started Free
              </Button>
              <Button size="lg" variant="outline">
                Try Demo
              </Button>
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div className="p-6 rounded-lg border border-primary/20 bg-card/50 backdrop-blur-sm hover:border-primary/40 transition">
              <div className="text-3xl mb-2">🤖</div>
              <h3 className="font-semibold mb-2">AI Copilot</h3>
              <p className="text-sm text-muted-foreground">24/7 personalized learning assistance</p>
            </div>
            <div className="p-6 rounded-lg border border-primary/20 bg-card/50 backdrop-blur-sm hover:border-primary/40 transition">
              <div className="text-3xl mb-2">📊</div>
              <h3 className="font-semibold mb-2">Progress Tracking</h3>
              <p className="text-sm text-muted-foreground">Monitor your learning journey</p>
            </div>
            <div className="p-6 rounded-lg border border-primary/20 bg-card/50 backdrop-blur-sm hover:border-primary/40 transition">
              <div className="text-3xl mb-2">🌐</div>
              <h3 className="font-semibold mb-2">Multilingual</h3>
              <p className="text-sm text-muted-foreground">Learn in English or Hindi</p>
            </div>
            <div className="p-6 rounded-lg border border-primary/20 bg-card/50 backdrop-blur-sm hover:border-primary/40 transition">
              <div className="text-3xl mb-2">🎓</div>
              <h3 className="font-semibold mb-2">Course Library</h3>
              <p className="text-sm text-muted-foreground">Access diverse learning paths</p>
            </div>
          </div>
        </div>

        <div className="mt-20 pt-20 border-t border-border">
          <h2 className="text-3xl font-bold mb-12 text-center">Why BharatSkill Copilot?</h2>
          <div className="grid md:grid-cols-3 gap-8">
            <div className="text-center">
              <div className="w-12 h-12 rounded-full bg-primary/20 flex items-center justify-center mx-auto mb-4">
                <span className="text-primary font-bold">✓</span>
              </div>
              <h3 className="font-semibold mb-2">Personalized Learning</h3>
              <p className="text-muted-foreground">AI adapts to your learning style and pace</p>
            </div>
            <div className="text-center">
              <div className="w-12 h-12 rounded-full bg-primary/20 flex items-center justify-center mx-auto mb-4">
                <span className="text-primary font-bold">✓</span>
              </div>
              <h3 className="font-semibold mb-2">Local Language Support</h3>
              <p className="text-muted-foreground">Learn comfortably in your native language</p>
            </div>
            <div className="text-center">
              <div className="w-12 h-12 rounded-full bg-primary/20 flex items-center justify-center mx-auto mb-4">
                <span className="text-primary font-bold">✓</span>
              </div>
              <h3 className="font-semibold mb-2">Skill Development</h3>
              <p className="text-muted-foreground">Build practical skills for your career</p>
            </div>
          </div>
        </div>
      </main>

      <footer className="border-t border-border/50 mt-20 py-8 text-center text-muted-foreground">
        <p>&copy; 2024 BharatSkill Copilot. All rights reserved.</p>
      </footer>
    </div>
  );
}
