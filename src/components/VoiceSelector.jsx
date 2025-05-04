const voices = [
  { label: "Default (US Male)", value: "Default" },
  { label: "US Male (Natural)", value: "US Male (Natural)" },
  { label: "US Female (Natural)", value: "US Female (Natural)" },
  { label: "US Male 2 (Deep Voice)", value: "US Male 2 (Deep)" },
  { label: "British Male", value: "British Male" },
  { label: "British Female", value: "British Female" },
  { label: "Australian Female", value: "Australian Female" },
  
  // Tamil Voices
  { label: "Tamil Female(Authentic)", value: "Tamil Male" },
  { label: "Tamil Male (Natural)", value: "Tamil Female (Authentic)" },
  
  // Malayalam Voices
  { label: "Malayalam Female", value: "Malayalam Male" },
  { label: "Malayalam Male", value: "Malayalam Female" },
  
  // Special Character Voices
  { label: "Old Man (Authentic)", value: "Old Man (Authentic)" },
  { label: "Child (Playful)", value: "Child (Playful)" },
  { label: "Robotic (Sci-Fi)", value: "Robotic (Sci-Fi)" },
  { label: "Storyteller (Dramatic)", value: "Storyteller (Dramatic)" }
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
