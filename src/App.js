import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";
import Footer from "./components/Footer";
import Home from "./Pages/Home";
import VoiceMimic from "./Pages/VoiceMimic";
import CustomMimic from "./Pages/CustomMimic";
import About from "./Pages/About";
import Contact from "./Pages/Contact";

function App() {
  return (
    <Router>
      <div className="flex flex-col min-h-screen bg-gray-900 text-white">
        <Navbar />

        {/* This ensures the main content scrolls and doesn't get hidden */}
        <main className="flex-1 px-4 py-8 overflow-auto">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/voice-mimic" element={<VoiceMimic />} />
            <Route path="/custom-mimic" element={<CustomMimic />} />
            <Route path="/about" element={<About />} />
            <Route path="/contact" element={<Contact />} />
          </Routes>
        </main>

        <Footer />
      </div>
    </Router>
  );
}

export default App;
