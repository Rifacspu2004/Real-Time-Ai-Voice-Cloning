import { useState } from "react";
import VoiceSelector from "../components/VoiceSelector";
import AudioPlayer from "../components/AudioPlayer";

const CustomMimic = () => {
  const [selectedVoice, setSelectedVoice] = useState(null);
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploadedAudioSrc, setUploadedAudioSrc] = useState(null);  // ✅ NEW: For showing uploaded audio
  const [audioSrc, setAudioSrc] = useState(null);  // ✅ Mimicked audio
  const [showTextInput, setShowTextInput] = useState(false);
  const [inputText, setInputText] = useState("");

  // ✅ Handle file selection
  const handleFileUpload = (e) => {
    const file = e.target.files[0];
    if (!file) return;
    setSelectedFile(file);
    setAudioSrc(null); // Clear old output

    // ✅ Show uploaded audio immediately
    const fileUrl = URL.createObjectURL(file);
    setUploadedAudioSrc(fileUrl);
  };

  // ✅ Handle mimic (same content, different voice)
  const handleMimic = async () => {
    if (!selectedVoice || !selectedFile) {
      return alert("Please upload an audio file and select a voice.");
    }

    const formData = new FormData();
    formData.append("file", selectedFile);
    formData.append("voice", selectedVoice);

    try {
      const res = await fetch("http://127.0.0.1:5000/mimic_from_file", {
        method: "POST",
        body: formData,
      });

      if (!res.ok) throw new Error("Mimic failed");

      const data = await res.json();
      if (data.audioPath) {
        setAudioSrc(`http://127.0.0.1:5000${data.audioPath}`);
      } else {
        alert("Mimic failed: no audio returned.");
      }
    } catch (error) {
      console.error("Mimic Error:", error.message);
      alert("Voice mimic failed.");
    }
  };

  // ✅ Handle custom text mimic
  const handleChangeContent = async () => {
    if (!selectedFile || !selectedVoice || !inputText.trim()) {
      return alert("Please upload a file, select a voice, and enter new text.");
    }

    const formData = new FormData();
    formData.append("file", selectedFile);
    formData.append("voice", selectedVoice);
    formData.append("text", inputText.trim());

    try {
      const res = await fetch("http://127.0.0.1:5000/mimic_custom", {
        method: "POST",
        body: formData,
      });

      if (!res.ok) throw new Error("Custom content mimic failed");

      const data = await res.json();
      if (data.audioPath) {
        setAudioSrc(`http://127.0.0.1:5000${data.audioPath}`);
      } else {
        alert("Failed to get audio from custom content.");
      }
    } catch (err) {
      console.error("Custom Content Error:", err.message);
      alert("Failed to generate custom voice.");
    }
  };

  return (
    <div className="flex flex-col items-center min-h-screen bg-gradient-to-br from-gray-900 to-black text-white px-6 py-10 overflow-y-auto">
      <div className="w-full max-w-4xl bg-gray-800 p-8 rounded-2xl shadow-2xl">
        <h1 className="text-4xl font-bold text-yellow-400 mb-6 text-center">
          🎙️ Custom Voice Mimic
        </h1>

        {/* 🎤 Audio Upload */}
        <div className="mb-6 text-center">
          <label className="block mb-2 text-lg font-medium">Upload Your Voice File</label>
          <input
            type="file"
            accept="audio/*"
            onChange={handleFileUpload}
            className="mx-auto bg-white text-black rounded-md px-4 py-2"
          />
        </div>

        {/* 🔊 Uploaded Audio Player */}
        {uploadedAudioSrc && (
          <div className="mt-6">
          <h2 className="text-lg font-semibold mb-2">🎶 Mimicked Audio Output</h2>
          <AudioPlayer audioSrc={uploadedAudioSrc} />
        </div>
        )}

        {/* 🎭 Voice Selector */}
        <div className="mb-6">
          <VoiceSelector onSelect={setSelectedVoice} />
        </div>

        {/* ✍️ Change Content Section */}
        <div className="mb-6">
          <button
            onClick={() => setShowTextInput(!showTextInput)}
            className="bg-blue-500 hover:bg-blue-600 px-6 py-2 rounded-lg font-semibold"
          >
            {showTextInput ? "Hide Text Input" : "Change Content"}
          </button>

          {showTextInput && (
            <div className="mt-4">
              <textarea
                placeholder="Enter new content to mimic..."
                value={inputText}
                onChange={(e) => setInputText(e.target.value)}
                className="w-full p-3 rounded-lg bg-gray-700 text-white resize-none"
                rows={3}  // ✅ Smaller height textarea
              />
              <button
                onClick={handleChangeContent}
                className="mt-3 bg-green-500 hover:bg-green-600 px-6 py-2 rounded-lg font-semibold"
              >
                Submit Changed Content
              </button>
            </div>
          )}
        </div>

        {/* 🔁 Mimic Button */}
        <div className="text-center mb-4">
          <button
            onClick={handleMimic}
            className="bg-purple-600 hover:bg-purple-700 px-8 py-3 rounded-xl text-xl font-bold"
          >
            Mimic Voice Only
          </button>
        </div>

        {/* 🎧 Mimicked Audio Output */}
        {audioSrc && (
          <div className="mt-6">
            <h2 className="text-lg font-semibold mb-2">🎶 Mimicked Audio Output</h2>
            <AudioPlayer audioSrc={audioSrc} />
          </div>
        )}
      </div>
    </div>
  );
};

export default CustomMimic;
