'use client';

import { useRouter } from 'next/navigation';
import { useAuth } from '@/lib/auth-context';
import { COURSES, getUserProgress } from '@/lib/courses';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { ThemeToggle } from '@/components/theme-toggle';
import Link from 'next/link';
import LanguageSwitcher from '@/components/language-switcher';

export default function CoursesPage() {
  const { user, logout } = useAuth();
  const router = useRouter();

  if (!user) {
    return (
      <div className="flex items-center justify-center h-screen">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary mx-auto mb-4"></div>
        </div>
      </div>
    );
  }

  const handleLogout = () => {
    logout();
    router.push('/');
  };

  return (
    <div className="min-h-screen bg-background">
      <header className="border-b border-border bg-background/50 backdrop-blur-sm sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
          <Link href="/dashboard" className="text-2xl font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">
            BharatSkill Copilot
          </Link>
          <div className="flex items-center gap-4">
            <ThemeToggle />
            <LanguageSwitcher />
            <Button variant="outline" onClick={handleLogout}>
              Logout
            </Button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-12">
        <div className="mb-12">
          <h1 className="text-4xl font-bold mb-4">
            {user.language === 'en' ? 'My Learning Courses' : 'मेरे सीखने के पाठ्यक्रम'}
          </h1>
          <p className="text-muted-foreground text-lg">
            {user.language === 'en'
              ? 'Choose a course and start your learning journey'
              : 'एक पाठ्यक्रम चुनें और अपनी सीखने की यात्रा शुरू करें'}
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {COURSES.map((course) => {
            const progress = getUserProgress(user.id, course.id);
            const title = user.language === 'en' ? course.title : course.titleHi;
            const description = user.language === 'en' ? course.description : course.descriptionHi;

            return (
              <Link key={course.id} href={`/courses/${course.id}`}>
                <Card className="h-full hover:shadow-lg transition cursor-pointer border-primary/20 hover:border-primary/40">
                  <div className="p-6 flex flex-col h-full">
                    <div className="text-4xl mb-4">{course.icon}</div>
                    <h2 className="text-xl font-semibold mb-2">{title}</h2>
                    <p className="text-muted-foreground text-sm mb-4 flex-1">{description}</p>

                    <div className="space-y-3">
                      <div className="flex items-center justify-between text-sm">
                        <span className="text-muted-foreground">
                          {user.language === 'en' ? 'Progress' : 'प्रगति'}
                        </span>
                        <span className="font-semibold">{progress.progressPercentage}%</span>
                      </div>
                      <div className="w-full bg-muted rounded-full h-2">
                        <div
                          className="bg-gradient-to-r from-primary to-accent h-2 rounded-full transition-all"
                          style={{ width: `${progress.progressPercentage}%` }}
                        />
                      </div>

                      <div className="flex items-center justify-between text-xs text-muted-foreground pt-2">
                        <span>
                          {user.language === 'en' ? 'Lessons: ' : 'पाठ: '} {progress.completedLessons.length}/{progress.totalLessons}
                        </span>
                        <span className="px-2 py-1 bg-primary/20 rounded text-primary text-xs font-medium">
                          {course.difficulty}
                        </span>
                      </div>
                    </div>
                  </div>
                </Card>
              </Link>
            );
          })}
        </div>
      </main>
    </div>
  );
}
