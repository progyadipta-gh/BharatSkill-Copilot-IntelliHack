'use client';

import { useParams, useRouter } from 'next/navigation';
import { useAuth } from '@/lib/auth-context';
import { COURSES, getUserProgress, completeLesson } from '@/lib/courses';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { ThemeToggle } from '@/components/theme-toggle';
import { useState } from 'react';
import LanguageSwitcher from '@/components/language-switcher';

export default function CourseDetailsPage() {
  const params = useParams();
  const router = useRouter();
  const { user, logout } = useAuth();
  const [selectedLessonId, setSelectedLessonId] = useState<string | null>(null);

  if (!user) {
    return null;
  }

  const course = COURSES.find((c) => c.id === params.id);

  if (!course) {
    return (
      <div className="flex items-center justify-center h-screen">
        <div className="text-center">
          <p className="text-xl mb-4">{user.language === 'en' ? 'Course not found' : 'पाठ्यक्रम नहीं मिला'}</p>
          <Button onClick={() => router.push('/courses')}>
            {user.language === 'en' ? 'Back to Courses' : 'पाठ्यक्रमों पर वापस जाएं'}
          </Button>
        </div>
      </div>
    );
  }

  const progress = getUserProgress(user.id, course.id);
  const allLessons = course.modules.flatMap((m) => m.lessons);
  const selectedLesson = selectedLessonId ? allLessons.find((l) => l.id === selectedLessonId) : null;

  const handleCompleteLesson = () => {
    if (selectedLesson) {
      completeLesson(user.id, course.id, selectedLesson.id);
      const nextLesson = allLessons.find(
        (l) => !progress.completedLessons.includes(l.id) && l.id !== selectedLesson.id
      );
      if (nextLesson) {
        setSelectedLessonId(nextLesson.id);
      }
    }
  };

  const title = user.language === 'en' ? course.title : course.titleHi;

  return (
    <div className="min-h-screen bg-background">
      <header className="border-b border-border bg-background/50 backdrop-blur-sm sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
          <Button variant="ghost" onClick={() => router.push('/courses')} className="gap-2">
            ← {user.language === 'en' ? 'Back' : 'वापस जाएं'}
          </Button>
          <div className="flex items-center gap-4">
            <ThemeToggle />
            <LanguageSwitcher />
            <Button variant="outline" onClick={() => { logout(); router.push('/'); }}>
              {user.language === 'en' ? 'Logout' : 'लॉगआउट'}
            </Button>
          </div>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-4 py-8">
        <div className="mb-8">
          <div className="flex items-center gap-4 mb-4">
            <span className="text-4xl">{course.icon}</span>
            <div>
              <h1 className="text-3xl font-bold">{title}</h1>
              <p className="text-muted-foreground">
                {user.language === 'en' ? `${progress.completedLessons.length} of ${progress.totalLessons} lessons completed` : `${progress.completedLessons.length} से ${progress.totalLessons} पाठ पूरे हुए`}
              </p>
            </div>
          </div>

          <div className="space-y-2">
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium">{user.language === 'en' ? 'Course Progress' : 'पाठ्यक्रम प्रगति'}</span>
              <span className="text-sm font-semibold">{progress.progressPercentage}%</span>
            </div>
            <div className="w-full bg-muted rounded-full h-3">
              <div
                className="bg-gradient-to-r from-primary to-accent h-3 rounded-full transition-all"
                style={{ width: `${progress.progressPercentage}%` }}
              />
            </div>
          </div>
        </div>

        <div className="grid lg:grid-cols-3 gap-8">
          <div className="lg:col-span-2">
            {selectedLesson ? (
              <Card className="p-8 border-primary/20">
                <h2 className="text-2xl font-bold mb-4">
                  {user.language === 'en' ? selectedLesson.title : selectedLesson.titleHi}
                </h2>
                <div className="mb-6 p-4 bg-muted/50 rounded-lg border border-border">
                  <p className="text-sm text-muted-foreground mb-2">
                    {user.language === 'en' ? 'Estimated Duration' : 'अनुमानित अवधि'}
                  </p>
                  <p className="font-semibold">{selectedLesson.duration} minutes</p>
                </div>

                <div className="prose prose-invert max-w-none mb-8">
                  <p className="text-foreground leading-relaxed">
                    {user.language === 'en' ? selectedLesson.content : selectedLesson.contentHi}
                  </p>
                </div>

                <Button
                  onClick={handleCompleteLesson}
                  disabled={progress.completedLessons.includes(selectedLesson.id)}
                  className="bg-primary hover:bg-primary/90 text-primary-foreground"
                >
                  {progress.completedLessons.includes(selectedLesson.id)
                    ? user.language === 'en'
                      ? '✓ Completed'
                      : '✓ पूर्ण'
                    : user.language === 'en'
                      ? 'Mark as Complete'
                      : 'पूर्ण के रूप में चिन्हित करें'}
                </Button>
              </Card>
            ) : (
              <div className="flex items-center justify-center h-96">
                <div className="text-center">
                  <p className="text-muted-foreground mb-4">
                    {user.language === 'en' ? 'Select a lesson to begin' : 'शुरू करने के लिए एक पाठ चुनें'}
                  </p>
                </div>
              </div>
            )}
          </div>

          <div>
            <Card className="p-6 border-primary/20 sticky top-24">
              <h3 className="font-semibold mb-4">
                {user.language === 'en' ? 'Lessons' : 'पाठ'}
              </h3>
              <div className="space-y-2">
                {course.modules.map((module) => (
                  <div key={module.id}>
                    <p className="text-xs font-semibold text-muted-foreground mb-2 uppercase">
                      {user.language === 'en' ? module.title : module.titleHi}
                    </p>
                    <div className="space-y-1">
                      {module.lessons.map((lesson) => {
                        const isCompleted = progress.completedLessons.includes(lesson.id);
                        const isSelected = selectedLessonId === lesson.id;

                        return (
                          <button
                            key={lesson.id}
                            onClick={() => setSelectedLessonId(lesson.id)}
                            className={`w-full text-left px-3 py-2 rounded-lg text-sm transition ${
                              isSelected
                                ? 'bg-primary/20 border border-primary/40 text-foreground font-medium'
                                : 'hover:bg-muted text-foreground/70'
                            }`}
                          >
                            <div className="flex items-center gap-2">
                              <span className="text-xs">
                                {isCompleted ? '✓' : '◯'}
                              </span>
                              <span>{user.language === 'en' ? lesson.title : lesson.titleHi}</span>
                            </div>
                          </button>
                        );
                      })}
                    </div>
                  </div>
                ))}
              </div>
            </Card>
          </div>
        </div>
      </main>
    </div>
  );
}
