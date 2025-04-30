import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import { AuthProvider } from "./components/AuthContext";
import ProtectedRoute from "./components/ProtectedRoute";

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
  return (
    <Router>
      <AuthProvider>
        <div className="flex flex-col min-h-screen bg-gray-900 text-white">
          <Navbar />

          <main className="flex-1 px-4 py-8 overflow-auto">
            <Routes>
              {/* Public Routes */}
              <Route path="/login" element={<Login />} />
              <Route path="/register" element={<Register />} />
              <Route path="/about" element={<About />} />
              <Route path="/contact" element={<Contact />} />

              {/* Protected Routes */}
              <Route
                path="/"
                element={
                  <ProtectedRoute>
                    <Home />
                  </ProtectedRoute>
                }
              />
              <Route
                path="/voice-mimic"
                element={
                  <ProtectedRoute>
                    <VoiceMimic />
                  </ProtectedRoute>
                }
              />
              <Route
                path="/custom-mimic"
                element={
                  <ProtectedRoute>
                    <CustomMimic />
                  </ProtectedRoute>
                }
              />
            </Routes>
          </main>

          <Footer />
        </div>
      </AuthProvider>
    </Router>
  );
}

export default App;
