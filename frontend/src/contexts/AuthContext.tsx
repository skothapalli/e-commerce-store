import React, { createContext, useEffect, useState } from 'react';
import api from '../services/api';

export const AuthContext = createContext(null);

const AuthProvider: React.FC = ({ children }) => {
  const [user, setUser] = useState(null);

  useEffect(() => {
    // Check for user authentication
  }, []);

  const login = async (email: string, password: string) => {
    // Handle login
  };

  return (
    <AuthContext.Provider value={{ user, login }}>
      {children}
    </AuthContext.Provider>
  );
};

export default AuthProvider;