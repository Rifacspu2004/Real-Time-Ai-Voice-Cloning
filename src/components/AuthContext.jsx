import React, { createContext, useContext, useState } from "react";
import { useNavigate } from "react-router-dom";

// Create the Auth context
const AuthContext = createContext();

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(() => localStorage.getItem("user"));
  const navigate = useNavigate();

  // Login handler
  const login = (username) => {
    setUser(username);
    localStorage.setItem("user", username);  // Save in local storage
    navigate("/home");  // Redirect to home after login
  };

  // Logout handler
  const logout = () => {
    setUser(null);
    localStorage.removeItem("user");  // Remove from local storage
    navigate("/login");  // Redirect to login page
  };

  return (
    <AuthContext.Provider value={{ user, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => useContext(AuthContext);
