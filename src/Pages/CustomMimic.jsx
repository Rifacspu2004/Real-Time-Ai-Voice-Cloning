import { useState } from "react";
import VoiceSelector from "../components/VoiceSelector";
import AudioPlayer from "../components/AudioPlayer";

const CustomMimic = () => {
  const [selectedVoice, setSelectedVoice] = useState(null);
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploadedAudioSrc, setUploadedAudioSrc] = useState(null);
  const [audioSrc, setAudioSrc] = useState(null);
  const [showTextInput, setShowTextInput] = useState(false);
  const [inputText, setInputText] = useState("");
  const [language, setLanguage] = useState("en");
  const [showTranscribed, setShowTranscribed] = useState(false);
  const [isTranscribing, setIsTranscribing] = useState(false);

  const handleFileUpload = (e) => {
    const file = e.target.files[0];
    if (!file) return;
    setSelectedFile(file);
    setAudioSrc(null);
    setInputText("");
    const fileUrl = URL.createObjectURL(file);
    setUploadedAudioSrc(fileUrl);
  };

  const handleLanguageChange = (e) => {
    setLanguage(e.target.value);
  };

  const handleMimic = async () => {
    if (!selectedVoice) {
      alert("Please select a voice first!");
      return;
    }
    if (!selectedFile) {
      alert("Please upload an audio file first!");
      return;
    }

    const formData = new FormData();
    formData.append("file", selectedFile);
    formData.append("voice", selectedVoice);
    formData.append("language", language);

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

  const handleChangeContent = async () => {
    if (!selectedVoice) {
      alert("Please select a voice first!");
      return;
    }
    if (!inputText.trim()) {
      alert("Please enter text to mimic");
      return;
    }

    try {
      const response = await fetch("http://127.0.0.1:5000/mimic_voice", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          text: inputText,
          voice: selectedVoice,
          language
        }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || "Voice generation failed");
      }

      const data = await response.json();
      const fullUrl = `http://127.0.0.1:5000${data.audioPath}`;
      setAudioSrc(fullUrl);
      new Audio(fullUrl).play();
    } catch (error) {
      console.error("Custom Content Error:", error.message);
      alert(error.message || "Failed to generate custom voice");
    }
  };

  const handleShowTranscribed = async () => {
    if (!selectedFile) {
      alert("Please upload an audio file first");
      return;
    }

    setIsTranscribing(true);
    try {
      const formData = new FormData();
      formData.append("file", selectedFile);
      formData.append("language", language);

      const response = await fetch("http://127.0.0.1:5000/transcribe", {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || "Transcription failed");
      }

      const data = await response.json();
      setInputText(data.transcribedText || "No transcription available");
      setShowTranscribed(true);
    } catch (error) {
      console.error("Transcription Error:", error.message);
      alert(error.message || "Failed to transcribe audio");
    } finally {
      setIsTranscribing(false);
    }
  };

  const handleClearTranscribed = () => {
    setInputText("");
    setShowTranscribed(false);
  };

  return (
    <div className="flex flex-col items-center min-h-screen bg-gradient-to-br from-gray-900 to-black text-white px-4 py-8 overflow-y-auto">
      <div className="w-full max-w-4xl bg-gray-800 p-6 md:p-8 rounded-2xl shadow-2xl space-y-8">

        <h1 className="text-3xl md:text-4xl font-bold text-yellow-400 text-center">🎙️ Custom Voice Mimic</h1>

        {/* 1️⃣ Upload Section */}
        <section>
          <h2 className="text-xl font-semibold mb-4 text-white border-b border-gray-600 pb-2">1️⃣ Upload Section</h2>
          <div className="flex flex-col md:flex-row gap-4">
            <div className="w-full md:w-1/2">
              <label className="block mb-2 font-medium">Upload Your Voice File</label>
              <input
                type="file"
                accept="audio/*"
                onChange={handleFileUpload}
                className="w-full bg-white text-black rounded-md px-3 py-2"
              />
            </div>
            <div className="w-full md:w-1/2">
              <label className="block mb-2 font-medium">Select Audio Language</label>
              <select
                value={language}
                onChange={handleLanguageChange}
                className="w-full bg-white text-black rounded-md px-3 py-2"
              >
                <option value="en">English</option>
                <option value="ta">Tamil</option>
                <option value="hi">Hindi</option>
                <option value="te">Telugu</option>
                <option value="ml">Malayalam</option>
                <option value="bn">Bengali</option>
                <option value="ur">Urdu</option>
              </select>
            </div>
          </div>
          {uploadedAudioSrc && (
            <div className="mt-4">
              <h3 className="font-semibold mb-1">🎧 Uploaded Audio Preview</h3>
              <AudioPlayer audioSrc={uploadedAudioSrc} />
            </div>
          )}
        </section>

        {/* 2️⃣ Voice Selection */}
        <section>
          <h2 className="text-xl font-semibold mb-4 text-white border-b border-gray-600 pb-2">2️⃣ Voice Selection</h2>
          <VoiceSelector onSelect={setSelectedVoice} />
        </section>

        {/* 3️⃣ Change Content Section */}
        <section>
          <h2 className="text-xl font-semibold mb-4 text-white border-b border-gray-600 pb-2">3️⃣ Change Content</h2>
          <button
            onClick={() => setShowTextInput(!showTextInput)}
            className="bg-blue-500 hover:bg-blue-600 px-6 py-2 rounded-lg font-semibold mb-3"
          >
            {showTextInput ? "Hide Text Input" : "Edit Mimic Text"}
          </button>

          {showTextInput && (
            <div>
              <textarea
                placeholder="Enter new content to mimic..."
                value={inputText}
                onChange={(e) => setInputText(e.target.value)}
                className="w-full p-3 rounded-lg bg-gray-700 text-white resize-none"
                rows={3}
              />
              <div className="flex items-center space-x-4 mt-3">
                <button
                  onClick={handleChangeContent}
                  className="bg-green-500 hover:bg-green-600 px-6 py-2 rounded-lg font-semibold"
                >
                  Submit Changed Content
                </button>
                <button
                  onClick={() => setInputText("")}
                  className="bg-red-500 hover:bg-red-600 px-6 py-2 rounded-lg font-semibold"
                >
                  Clear Text
                </button>
              </div>
            </div>
          )}
        </section>

        {/* 4️⃣ Display Transcribed Text */}
        <section>
          <h2 className="text-xl font-semibold mb-4 text-white border-b border-gray-600 pb-2">4️⃣ Display Transcribed Text</h2>
          <button
            onClick={() => {
              if (showTranscribed) {
                setShowTranscribed(false);
              } else {
                handleShowTranscribed();
              }
            }}
            className="bg-indigo-600 hover:bg-indigo-700 px-6 py-2 rounded-lg font-semibold mb-3"
          >
            {isTranscribing 
              ? "Transcribing..." 
              : showTranscribed 
                ? "Hide Transcribed Text" 
                : "Display Transcribed Text"}
          </button>

          {showTranscribed && (
            <div className="space-y-3">
              <div className="bg-gray-700 text-white p-4 rounded-lg border border-gray-500">
                {inputText || "No transcription available."}
              </div>
              <button
                onClick={handleClearTranscribed}
                className="bg-red-500 hover:bg-red-600 px-6 py-2 rounded-lg font-semibold"
              >
                Clear Text
              </button>
            </div>
          )}
        </section>

        {/* 🔁 Mimic Button */}
        <div className="text-center">
          <button
            onClick={handleMimic}
            className="bg-purple-600 hover:bg-purple-700 px-8 py-3 rounded-xl text-xl font-bold"
          >
            Mimic Voice Only
          </button>
        </div>

        {/* 🎶 Output Audio */}
        {audioSrc && (
          <div>
            <h2 className="text-lg font-semibold mb-2">🔊 Mimicked Audio Output</h2>
            <AudioPlayer audioSrc={audioSrc} />
          </div>
        )}
      </div>
    </div>
  );
};

export default CustomMimic;