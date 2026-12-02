/**
 * authStorage.js - Secure Session & Authentication Token Manager
 * 
 * Uses sessionStorage as the primary secure store so tokens are automatically
 * purged when the tab/browser is closed, mitigating persistent XSS token-theft.
 * Falls back transparently to localStorage for backward compatibility.
 */

const TOKEN_KEY = 'grievanceiq_token';
const USER_KEY = 'grievanceiq_user';

export const getAuthToken = () => {
  return sessionStorage.getItem(TOKEN_KEY) || localStorage.getItem(TOKEN_KEY) || '';
};

export const setAuthToken = (token) => {
  if (token) {
    sessionStorage.setItem(TOKEN_KEY, token);
    localStorage.removeItem(TOKEN_KEY);
  } else {
    sessionStorage.removeItem(TOKEN_KEY);
    localStorage.removeItem(TOKEN_KEY);
  }
};

export const getAuthUser = () => {
  const raw = sessionStorage.getItem(USER_KEY) || localStorage.getItem(USER_KEY);
  if (!raw) return {};
  try {
    return JSON.parse(raw);
  } catch (e) {
    return {};
  }
};

export const setAuthUser = (user) => {
  if (user) {
    sessionStorage.setItem(USER_KEY, JSON.stringify(user));
    localStorage.removeItem(USER_KEY);
  } else {
    sessionStorage.removeItem(USER_KEY);
    localStorage.removeItem(USER_KEY);
  }
};

export const clearAuth = () => {
  sessionStorage.removeItem(TOKEN_KEY);
  sessionStorage.removeItem(USER_KEY);
  localStorage.removeItem(TOKEN_KEY);
  localStorage.removeItem(USER_KEY);
  fetch('/api/auth/logout', { method: 'POST', credentials: 'include' }).catch(() => {});
};
