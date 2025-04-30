import { useState } from "react";
import { useAuth } from "./AuthContext";

const Register = () => {
  const [username, setUsername] = useState("");
  const { login } = useAuth();  // Using AuthContext to login

  const handleRegister = (e) => {
    e.preventDefault();
    if (username.trim()) {
      login(username);  // Register and automatically log in
    }
  };

  return (
    <div className="max-w-md mx-auto mt-20 p-6 bg-gray-800 rounded shadow-lg">
      <h2 className="text-2xl font-bold mb-6 text-center">Register</h2>
      <form onSubmit={handleRegister}>
        <input
          type="text"
          placeholder="Enter username"
          className="w-full mb-4 p-2 rounded bg-gray-700"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
        />
        <button type="submit" className="w-full bg-blue-600 p-2 rounded hover:bg-blue-700">
          Register
        </button>
      </form>
      <p className="mt-4">
        Already have an account? <a href="/login" className="text-blue-400">Login here</a>
      </p>
    </div>
  );
};

export default Register;
