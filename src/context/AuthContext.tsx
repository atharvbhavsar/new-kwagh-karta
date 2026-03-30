import { createContext, useContext, useState } from 'react';
import type { ReactNode } from 'react';

type Role = 'analyst' | 'admin' | null;

interface AuthContextType {
  role: Role;
  login: (role: Role) => void;
  logout: () => void;
}

const AuthContext = createContext<AuthContextType>({
  role: null,
  login: () => {},
  logout: () => {},
});

export const AuthProvider = ({ children }: { children: ReactNode }) => {
  const [role, setRole] = useState<Role>(() => {
    return (localStorage.getItem('karta_role') as Role) || null;
  });

  const login = (r: Role) => {
    setRole(r);
    if (r) localStorage.setItem('karta_role', r);
  };

  const logout = () => {
    setRole(null);
    localStorage.removeItem('karta_role');
  };

  return (
    <AuthContext.Provider value={{ role, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => useContext(AuthContext);
