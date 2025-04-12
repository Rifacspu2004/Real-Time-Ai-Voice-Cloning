const voices = [
  { label: "Robotic (Studio)", value: "en-US-Studio-M" },
  { label: "Default Male", value: "en-US-Wavenet-D" },
  { label: "Female Voice", value: "en-US-Wavenet-F" },
  { label: "Old Man (UK)", value: "en-GB-Wavenet-B" },
  { label: "Tamil Female", value: "ta-IN-Wavenet-A" },      // ✅ Tamil realistic
  { label: "Tamil Standard", value: "ta-IN-Standard-A" },  // ✅ Tamil basic
];

const VoiceSelector = ({ onSelect }) => {
  return (
    <select
      className="p-2 mt-4 bg-gray-700 text-white border border-gray-500"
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
