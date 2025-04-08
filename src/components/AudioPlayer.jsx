import React, { useRef } from "react";

const AudioPlayer = ({ audioSrc }) => {
  const audioRef = useRef(null);

  const handleReplay = () => {
    if (audioRef.current) {
      audioRef.current.currentTime = 0;
      audioRef.current.play();
    }
  };

  if (!audioSrc) return null;

  return (
    <div className="mt-4 flex flex-col items-center gap-2">
      <audio ref={audioRef} controls key={audioSrc} autoPlay>
        <source src={audioSrc} type="audio/mpeg" />
        Your browser does not support the audio element.
      </audio>

      <button
        onClick={handleReplay}
        className="bg-yellow-400 text-black px-4 py-1 rounded shadow hover:bg-yellow-300 transition"
      >
        🔁 Replay Audio
      </button>
    </div>
  );
};

export default AudioPlayer;
