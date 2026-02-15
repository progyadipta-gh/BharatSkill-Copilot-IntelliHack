'use client';

import { useTheme } from '@/lib/theme-context';
import { Button } from './ui/button';

export function ThemeToggle() {
  const { theme, setTheme, isDark } = useTheme();

  return (
    <Button
      variant="outline"
      size="icon"
      onClick={() => setTheme(isDark ? 'light' : 'dark')}
      className="w-10 h-10"
    >
      {isDark ? '☀️' : '🌙'}
    </Button>
  );
}
