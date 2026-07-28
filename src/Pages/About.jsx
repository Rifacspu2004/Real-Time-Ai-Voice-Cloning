import React from "react";

function About() {
  return (
    <div className="min-h-screen bg-[#0f172a] flex items-center justify-center px-4 py-16">
      <div className="max-w-3xl text-center text-white">
        <h1 className="text-4xl font-extrabold text-blue-400 mb-2">
          About <span className="text-purple-400">VOICE CHANGER</span>
        </h1>

        {/* Stylish Developer Line */}
        <p className="text-base font-semibold text-gray-400 mb-6">
          Developed by Mohamed Rifath .
        </p>

        <p className="text-lg text-gray-300 mb-10">
          RIFATH'S MIMICRY is a next-generation AI voice transformation app
          designed to mimic celebrities, clone custom voices, and convert text
          into realistic speech. It’s smart, fast, and unbelievably accurate.
        </p>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
          <Feature icon="🎤" title="Mimic Celebrity Voices" />
          <Feature icon="🎧" title="Clone Custom Voices from Audio" />
          <Feature icon="🗣️" title="Convert Text to Speech (TTS)" />
          <Feature icon="🧠" title="AI-Generated Face for Each Voice" />
          <Feature icon="🎨" title="Beautiful UI with Smooth Animations" />
          <Feature icon="🌐" title="Multi-language & Voice Support" />
        </div>

        <p className="mt-12 text-sm text-gray-500">
          Elevate your voice experience. Powered by AI. Crafted for creators.
        </p>
      </div>
    </div>
  );
}

const Feature = ({ icon, title }) => (
  <div className="bg-[#1e293b] p-5 rounded-xl flex items-center justify-start shadow-lg hover:shadow-blue-500/30 transition-all duration-200">
    <span className="text-2xl mr-3">{icon}</span>
    <span className="text-md font-medium text-white">{title}</span>
  </div>
);

export default About;
