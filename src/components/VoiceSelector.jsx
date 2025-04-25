const voices = [
  { label: "Default (US Male)", value: "Default" },
  { label: "Female (US Female)", value: "Female" },
  { label: "Male (US Male - Alt)", value: "Male" },
  { label: "Narrator (British English)", value: "Narrator" },
  { label: "Tamil (Indian Male)", value: "Tamil" },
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
