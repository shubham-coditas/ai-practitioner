import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from 'react';
import { apiFetch, post, refreshSession, setAccessToken, setSessionLostHandler, xhrHeaders } from '@/api/client';

export interface User {
  id: string;
  email: string;
  full_name: string;
  organization: string;
}
interface Session {
  user: User;
  roles: string[];
  permissions: string[];
}
interface LoginResponse extends Session {
  access_token: string;
}
interface AuthState {
  session: Session | null;
  loading: boolean;
  login: (email: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
  can: (...permissions: string[]) => boolean;
}

const AuthContext = createContext<AuthState | null>(null);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [session, setSession] = useState<Session | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setSessionLostHandler(() => setSession(null));
    // Restore the session from the refresh cookie on first load.
    void (async () => {
      if (await refreshSession()) {
        try {
          setSession(await apiFetch<Session>('/me'));
        } catch {
          setSession(null);
        }
      }
      setLoading(false);
    })();
  }, []);

  const login = useCallback(async (email: string, password: string) => {
    const res = await post<LoginResponse>('/auth/login', { email, password });
    setAccessToken(res.access_token);
    setSession({ user: res.user, roles: res.roles, permissions: res.permissions });
  }, []);

  const logout = useCallback(async () => {
    try {
      await post('/auth/logout', undefined, xhrHeaders);
    } finally {
      setAccessToken(null);
      setSession(null);
    }
  }, []);

  const value = useMemo<AuthState>(
    () => ({
      session,
      loading,
      login,
      logout,
      // UX only; the server enforces every permission.
      can: (...required) => required.some((p) => session?.permissions.includes(p)),
    }),
    [session, loading, login, logout],
  );
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth(): AuthState {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth must be used inside AuthProvider');
  return ctx;
}
