import { Navigate } from "react-router-dom";
import { useAuth } from "./AuthContext";

const ProtectedRoute = ({ children }) => {
  const { user } = useAuth();  // Check if user is logged in

  return user ? children : <Navigate to="/login" />;  // Redirect if not logged in
};

export default ProtectedRoute;
