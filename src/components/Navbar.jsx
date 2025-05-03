// src/components/Navbar.jsx
import { Link, useNavigate } from "react-router-dom";

const Navbar = ({ isLoggedIn, setIsLoggedIn, userName }) => {
  const navigate = useNavigate();

  const handleLogout = () => {
    setIsLoggedIn(false); // ✅ Clear login state
    navigate("/login");   // ✅ Redirect to login
  };

  return (
    <nav className="bg-black p-4 flex flex-wrap justify-between items-center shadow-lg">
      <h1 className="text-2xl font-bold text-yellow-400">RIFATH'S MIMICRY</h1>
      <div className="flex gap-4 items-center">
        <Link className="text-white hover:text-yellow-300" to="/">Home</Link>
        <Link className="text-white hover:text-yellow-300" to="/voice-mimic">Voice Mimic</Link>
        <Link className="text-white hover:text-yellow-300" to="/custom-mimic">Custom Mimic</Link>
        <Link className="text-white hover:text-yellow-300" to="/about">About</Link>
        <Link className="text-white hover:text-yellow-300" to="/contact">Contact</Link>

        {isLoggedIn ? (
          <>
            <span className="text-gray-300">Hi, {userName}</span>
            <button
              onClick={handleLogout}
              className="bg-red-600 hover:bg-red-700 text-white px-3 py-1 rounded"
            >
              Logout
            </button>
          </>
        ) : (
          <>
            <Link className="text-white hover:text-yellow-300" to="/login">Login</Link>
            <Link className="text-white hover:text-yellow-300" to="/register">Register</Link>
          </>
        )}
      </div>
    </nav>
  );
};

export default Navbar;
