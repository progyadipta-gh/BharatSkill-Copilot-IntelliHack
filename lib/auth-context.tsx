'use client';

import React, { createContext, useContext, useState, useEffect } from 'react';

interface User {
  id: string;
  email: string;
  name: string;
  language: 'en' | 'hi';
}

interface AuthContextType {
  user: User | null;
  isLoading: boolean;
  signup: (email: string, password: string, name: string) => Promise<void>;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  setLanguage: (lang: 'en' | 'hi') => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const savedUser = localStorage.getItem('bharatskill_user');
    if (savedUser) {
      try {
        setUser(JSON.parse(savedUser));
      } catch (error) {
        console.error('Failed to parse saved user:', error);
      }
    }
    setIsLoading(false);
  }, []);

  const signup = async (email: string, password: string, name: string) => {
    const newUser: User = {
      id: Date.now().toString(),
      email,
      name,
      language: 'en',
    };
    localStorage.setItem('bharatskill_user', JSON.stringify(newUser));
    localStorage.setItem(`user_${newUser.id}_password`, btoa(password));
    setUser(newUser);
  };

  const login = async (email: string, password: string) => {
    const savedUser = localStorage.getItem('bharatskill_user');
    if (savedUser) {
      const parsedUser = JSON.parse(savedUser);
      const storedPassword = localStorage.getItem(`user_${parsedUser.id}_password`);
      if (parsedUser.email === email && storedPassword === btoa(password)) {
        setUser(parsedUser);
        return;
      }
    }
    throw new Error('Invalid email or password');
  };

  const logout = () => {
    localStorage.removeItem('bharatskill_user');
    setUser(null);
  };

  const setLanguage = (lang: 'en' | 'hi') => {
    if (user) {
      const updatedUser = { ...user, language: lang };
      setUser(updatedUser);
      localStorage.setItem('bharatskill_user', JSON.stringify(updatedUser));
    }
  };

  return (
    <AuthContext.Provider value={{ user, isLoading, signup, login, logout, setLanguage }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
}
