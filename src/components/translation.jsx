import React from "react";

const Translation = ({ translatedText, selectedLanguage, onLanguageChange }) => {
  const languages = [
    { code: "en", name: "English" },
    { code: "ta", name: "Tamil" },
    { code: "hi", name: "Hindi" },
    { code: "fr", name: "French" },
    { code: "es", name: "Spanish" },
    { code: "de", name: "German" },
    { code: "ja", name: "Japanese" },
    { code: "zh", name: "Chinese" },
    { code: "ar", name: "Arabic" },
  ];

  return (
    <div className="bg-gray-700 p-4 rounded-xl shadow-md">
      <h2 className="text-xl font-semibold mb-3 text-white">Translation</h2>
      <div className="flex flex-col md:flex-row md:items-center gap-4">
        <label className="text-white text-sm">
          Select Language:
          <select
            className="ml-2 p-2 rounded-lg bg-gray-800 text-white border border-gray-600"
            value={selectedLanguage}
            onChange={(e) => onLanguageChange(e.target.value)}
          >
            {languages.map((lang) => (
              <option key={lang.code} value={lang.code}>
                {lang.name}
              </option>
            ))}
          </select>
        </label>
      </div>

      {translatedText && (
        <div className="mt-4 bg-gray-900 text-white p-3 rounded-lg border border-gray-600">
          <h3 className="text-sm font-medium text-gray-400 mb-1">Translated Text:</h3>
          <p className="text-base">{translatedText}</p>
        </div>
      )}
    </div>
  );
};

export default Translation;
