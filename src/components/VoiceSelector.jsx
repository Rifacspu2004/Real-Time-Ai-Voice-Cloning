const voices = [
  // ==========================
  // English Voices
  // ==========================
  { label: "🇺🇸 US Male", value: "US Male" },
  { label: "🇺🇸 US Female", value: "US Female" },

  { label: "🇬🇧 British Male", value: "British Male" },
  { label: "🇬🇧 British Female", value: "British Female" },

  { label: "🇦🇺 Australian Male", value: "Australian Male" },
  { label: "🇦🇺 Australian Female", value: "Australian Female" },

  // ==========================
  // Tamil Voices
  // ==========================
  { label: "🇮🇳 Tamil Male", value: "Tamil Male" },
  { label: "🇮🇳 Tamil Female", value: "Tamil Female" },

  // ==========================
  // Malayalam Voices
  // ==========================
  { label: "🇮🇳 Malayalam Male", value: "Malayalam Male" },
  { label: "🇮🇳 Malayalam Female", value: "Malayalam Female" },

  // ==========================
  // Hindi Voices
  // ==========================
  { label: "🇮🇳 Hindi Male", value: "Hindi Male" },
  { label: "🇮🇳 Hindi Female", value: "Hindi Female" }
];

const VoiceSelector = ({ onSelect }) => {
  return (
    <select
      className="p-2 mt-4 bg-gray-700 text-white border border-gray-500 rounded"
      onChange={(e) => onSelect(e.target.value)}
    >
      <option value="">Select a Voice</option>
      {voices.map((voice, index) => (
        <option key={index} value={voice.value}>
          {voice.label}
        </option>
      ))}
    </select>
  );
};

export default VoiceSelector;
