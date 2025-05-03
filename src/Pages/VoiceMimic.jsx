import { useState } from "react";
import VoiceSelector from "../components/VoiceSelector";
import TextToMimic from "../components/TextToMimic";
import AudioPlayer from "../components/AudioPlayer";

const VoiceMimic = () => {
  const [selectedVoice, setSelectedVoice] = useState(null);
  const [audioSrc, setAudioSrc] = useState(null);

  const handleMimic = async (text) => {
    if (!selectedVoice) return alert("Please select a voice first!");
    try {
      const response = await fetch("http://127.0.0.1:5000/mimic_voice", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text, voice: selectedVoice }),
      });

      if (!response.ok) {
        const err = await response.json();
        throw new Error(err.error || "Failed to fetch audio");
      }

      const data = await response.json();
      const fullUrl = `http://127.0.0.1:5000${data.audioPath}`;
      setAudioSrc(fullUrl);
      const audio = new Audio(fullUrl);
      audio.play();
    } catch (error) {
      console.error("API Error:", error.message);
      alert("Failed to mimic voice.");
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-950 to-gray-900 p-6 text-white font-sans">
      <div className="max-w-4xl mx-auto space-y-8">

        {/* App Heading */}
        <div className="text-center">
          <h1 className="text-3xl font-semibold tracking-wide text-yellow-400">
            RIFATH'S MIMICRY
          </h1>
          <p className="text-sm text-gray-400 mt-1">AI Voice Changer</p>
        </div>

        {/* Select Voice */}
        <section className="bg-gray-800 p-6 rounded-2xl shadow-lg border border-gray-700">
          <h2 className="text-xl font-semibold text-cyan-300 mb-4">1. Select Voice</h2>
          <VoiceSelector onSelect={setSelectedVoice} />
        </section>

        {/* Text to Mimic */}
        <section className="bg-gray-800 p-6 rounded-2xl shadow-lg border border-gray-700">
          <h2 className="text-xl font-semibold text-pink-300 mb-4">2. Mimic Voice</h2>
          <TextToMimic onMimic={handleMimic} />
        </section>

        {/* Output Audio */}
        {audioSrc && (
          <section className="bg-gray-800 p-6 rounded-2xl shadow-lg border border-gray-700">
            <h2 className="text-xl font-semibold text-cyan-300 mb-4">3. Output Audio</h2>
            <AudioPlayer audioSrc={audioSrc} />
          </section>
        )}
      </div>
    </div>
  );
};

export default VoiceMimic;
