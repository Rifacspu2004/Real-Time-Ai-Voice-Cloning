import { useState } from "react";
import VoiceSelector from "../components/VoiceSelector";
import FaceGeneration from "../components/FaceGeneration";
import TextToMimic from "../components/TextToMimic";
import AudioPlayer from "../components/AudioPlayer";

const VoiceMimic = () => {
  const [selectedVoice, setSelectedVoice] = useState(null);
  const [audioSrc, setAudioSrc] = useState(null);
  const [selectedFile, setSelectedFile] = useState(null);

  // ✅ Text to mimic handler (JSON-based response)
  const handleMimic = async (text) => {
    if (!selectedVoice) return alert("Please select a voice first!");

    try {
      const response = await fetch("http://127.0.0.1:5000/mimic_voice", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          text: text,
          voice: selectedVoice, // Sends user-friendly voice label like "Robotic"
        }),
      });

      if (!response.ok) {
        const err = await response.json();
        throw new Error(err.error || "Failed to fetch audio");
      }

      const data = await response.json();
      const fullUrl = `http://127.0.0.1:5000${data.audioPath}`;
      setAudioSrc(fullUrl);

      // Autoplay
      const audio = new Audio(fullUrl);
      audio.play();
    } catch (error) {
      console.error("API Error:", error.message);
      alert("Failed to fetch audio.");
    }
  };

  // ✅ File upload mimic handler (FIXED)
  const handleFileUpload = async (event) => {
    const file = event.target.files[0];
    if (!file) return;
    if (!selectedVoice) return alert("Please select a voice first!");

    setSelectedFile(file);

    const formData = new FormData();
    formData.append("file", file);
    formData.append("voice", selectedVoice);

    try {
      const response = await fetch("http://127.0.0.1:5000/mimic_from_file", {
        method: "POST",
        body: formData,
        // 🚫 Do NOT add headers manually, browser will set correct multipart boundary
      });

      if (!response.ok) throw new Error("Failed to mimic from file");

      const data = await response.json();
      const fullUrl = `http://127.0.0.1:5000${data.audioPath}`;
      setAudioSrc(fullUrl);
      const audio = new Audio(fullUrl);
      audio.play();
    } catch (error) {
      console.error("Error:", error.message);
      alert("Error processing voice file!");
    }
  };

  return (
    <div className="flex flex-col items-center justify-center min-h-screen p-6 text-center">
      <div className="glass-box w-full max-w-3xl p-6 text-center">
        <h2 className="text-4xl font-extrabold text-yellow-400 mb-4 animate-bounce">
          Choose a Celebrity Voice
        </h2>

        {/* 🎤 Voice Selector */}
        <VoiceSelector onSelect={setSelectedVoice} />
        {selectedVoice && <FaceGeneration selectedVoice={selectedVoice} />}

        {/* ✍️ Text Input */}
        <TextToMimic onMimic={handleMimic} />

        {/* 🎙️ Upload your own voice file */}
        <input
          type="file"
          accept="audio/*"
          onChange={handleFileUpload}
          className="mt-4"
        />

        {/* 🎧 Audio output */}
        {audioSrc && <AudioPlayer audioSrc={audioSrc} />}
      </div>
    </div>
  );
};

export default VoiceMimic;
