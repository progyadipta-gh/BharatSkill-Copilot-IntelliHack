'use client';

import { useAuth } from '@/lib/auth-context';
import { Button } from './ui/button';

export default function LanguageSwitcher() {
  const { user, setLanguage } = useAuth();

  if (!user) return null;

  return (
    <div className="flex gap-2">
      <Button
        variant={user.language === 'en' ? 'default' : 'outline'}
        size="sm"
        onClick={() => setLanguage('en')}
        className={user.language === 'en' ? 'bg-primary hover:bg-primary/90' : ''}
      >
        English
      </Button>
      <Button
        variant={user.language === 'hi' ? 'default' : 'outline'}
        size="sm"
        onClick={() => setLanguage('hi')}
        className={user.language === 'hi' ? 'bg-primary hover:bg-primary/90' : ''}
      >
        हिन्दी
      </Button>
    </div>
  );
}
