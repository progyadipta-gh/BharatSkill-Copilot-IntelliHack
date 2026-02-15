import { clsx, type ClassValue } from "clsx"
import { twMerge } from "tailwind-merge"


// ----------------------------
// UI Utility (keep this)
// ----------------------------
export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}


// ----------------------------
// API Config
// ----------------------------
export const API_URL = "http://127.0.0.1:8000"


// ----------------------------
// Chat API Call
// ----------------------------
export async function sendChatMessage(
  message: string,
  token?: string
) {

  const res = await fetch(`${API_URL}/api/chat/send`, {
    method: "POST",

    headers: {
      "Content-Type": "application/json",

      // If auth token exists
      ...(token && {
        Authorization: `Bearer ${token}`,
      }),
    },

    body: JSON.stringify({
      content: message,
    }),
  })


  if (!res.ok) {
    throw new Error("Failed to send message")
  }

  return res.json()
}


// ----------------------------
// Auth API
// ----------------------------
export async function loginUser(
  email: string,
  password: string
) {

  const res = await fetch(`${API_URL}/api/auth/login`, {
    method: "POST",

    headers: {
      "Content-Type": "application/json",
    },

    body: JSON.stringify({
      email,
      password,
    }),
  })

  if (!res.ok) {
    throw new Error("Login failed")
  }

  return res.json()
}


export async function registerUser(
  name: string,
  email: string,
  password: string
) {

  const res = await fetch(`${API_URL}/api/auth/register`, {
    method: "POST",

    headers: {
      "Content-Type": "application/json",
    },

    body: JSON.stringify({
      name,
      email,
      password,
    }),
  })

  if (!res.ok) {
    throw new Error("Registration failed")
  }

  return res.json()
}
