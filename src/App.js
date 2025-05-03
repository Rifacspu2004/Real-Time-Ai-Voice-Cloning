// src/App.js
import { BrowserRouter as Router, Routes, Route, Navigate } from "react-router-dom";
import { useState } from "react";

import Navbar from "./components/Navbar";
import Footer from "./components/Footer";

import Home from "./Pages/Home";
import VoiceMimic from "./Pages/VoiceMimic";
import CustomMimic from "./Pages/CustomMimic";
import About from "./Pages/About";
import Contact from "./Pages/Contact";
import Login from "./components/Login";
import Register from "./components/Register";

function App() {
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [userName, setUserName] = useState(""); // ✅ login state

  return (
    <Router>
      <div className="flex flex-col min-h-screen bg-gray-900 text-white">
        <Navbar isLoggedIn={isLoggedIn} setIsLoggedIn={setIsLoggedIn} userName={userName} /> {/* Optional: for logout button */}

        <main className="flex-1 px-4 py-8 overflow-auto">
          <Routes>
            {/* Public Routes */}
            <Route path="/login" element={<Login setIsLoggedIn={setIsLoggedIn} setUserName={setUserName} />} />
            <Route path="/register" element={<Register />} />
            <Route path="/about" element={<About />} />
            <Route path="/contact" element={<Contact />} />

            {/* Protected Routes */}
            <Route path="/" element={isLoggedIn ? <Home /> : <Navigate to="/login" />} />
            <Route path="/voice-mimic" element={isLoggedIn ? <VoiceMimic /> : <Navigate to="/login" />} />
            <Route path="/custom-mimic" element={isLoggedIn ? <CustomMimic /> : <Navigate to="/login" />} />
          </Routes>
        </main>

        <Footer />
      </div>
    </Router>
  );
}

export default App;
