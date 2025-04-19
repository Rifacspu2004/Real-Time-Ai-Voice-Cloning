const voices = [
    { label: "Rachel (Realistic)", value: "Rachel" },
    { label: "Domi (Warm Female)", value: "Domi" },
    { label: "Antoni (British Male)", value: "Antoni" },
    { label: "Bella (Crisp Female)", value: "Bella" },
    { label: "Elli (Natural Female)", value: "Elli" },
    { label: "Arnold (Strong Male)", value: "Arnold" }, // if enabled in your voice list 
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
