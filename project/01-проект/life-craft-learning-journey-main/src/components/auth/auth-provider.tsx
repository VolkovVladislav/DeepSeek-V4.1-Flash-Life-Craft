import type { Session } from "@supabase/supabase-js";
import { useEffect, useMemo, useState, type ReactNode } from "react";

import { mergeRemoteProgress, resetMergeCache } from "@/lib/progress";
import { AuthContext, type AuthContextValue } from "./context";
import { getSupabase, isSupabaseConfigured } from "@/lib/supabase";

export function AuthProvider({ children }: { children: ReactNode }) {
  const [session, setSession] = useState<Session | null>(null);
  const [loading, setLoading] = useState(isSupabaseConfigured);

  useEffect(() => {
    let unsubscribe: (() => void) | undefined;
    void getSupabase().then((client) => {
      if (!client) {
        setLoading(false);
        return;
      }
      void client.auth.getSession().then(({ data }) => {
        setSession(data.session);
        setLoading(false);
        if (data.session) void mergeRemoteProgress(data.session.user.id);
      });
      const { data } = client.auth.onAuthStateChange((_event, next) => {
        setSession(next);
        if (next) void mergeRemoteProgress(next.user.id);
      });
      unsubscribe = () => data.subscription.unsubscribe();
    });
    return () => unsubscribe?.();
  }, []);

  const value = useMemo<AuthContextValue>(
    () => ({
      configured: isSupabaseConfigured,
      loading,
      session,
      signIn: async (email: string) => {
        const client = await getSupabase();
        if (!client) return "Аккаунты ещё не подключены.";
        const { error } = await client.auth.signInWithOtp({
          email,
          options: {
            emailRedirectTo: `${window.location.origin}/login`,
            data: { consent: true, consent_at: new Date().toISOString() },
          },
        });
        return error?.message ?? null;
      },
      signOut: async () => {
        const client = await getSupabase();
        await client?.auth.signOut();
        resetMergeCache();
        setSession(null);
      },
    }),
    [loading, session],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}
