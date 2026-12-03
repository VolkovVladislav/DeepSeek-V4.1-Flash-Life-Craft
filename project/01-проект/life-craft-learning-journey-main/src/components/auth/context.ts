import type { Session } from "@supabase/supabase-js";
import { createContext, useContext } from "react";

export type AuthContextValue = {
  configured: boolean;
  loading: boolean;
  session: Session | null;
  signIn: (email: string) => Promise<string | null>;
  signOut: () => Promise<void>;
};

export const AuthContext = createContext<AuthContextValue>({
  configured: false,
  loading: false,
  session: null,
  signIn: async () => "Аккаунты ещё не подключены.",
  signOut: async () => {},
});

export const useAuth = () => useContext(AuthContext);
