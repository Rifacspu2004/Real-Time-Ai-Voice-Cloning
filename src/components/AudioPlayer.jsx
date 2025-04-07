import React, { useState } from "react";

const AudioPlayer = () => {
    const [text, setText] = useState("");
    const [voice, setVoice] = useState("en-US-Wavenet-F"); // or any voice supported
    const [audioUrl, setAudioUrl] = useState(null);

    const mimicVoice = async () => {
        if (!text) {
            alert("Please enter text to mimic!");
            return;
        }

        try {
            const response = await fetch("http://127.0.0.1:5000/mimic_voice", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({ text, voice }),
            });

            const data = await response.json();

            if (response.ok) {
                const fullUrl = `http://127.0.0.1:5000${data.audio_url}`;
                setAudioUrl(fullUrl);
            } else {
                alert(data.error || "Error generating voice!");
            }
        } catch (err) {
            console.error("Error:", err);
            alert("Something went wrong!");
        }
    };

    return (
        <div>
            <textarea
                placeholder="Enter text..."
                value={text}
                onChange={(e) => setText(e.target.value)}
            />
            <button onClick={mimicVoice}>Generate Voice</button>

            {audioUrl && (
                <audio controls>
                    <source src={audioUrl} type="audio/mpeg" />
                    Your browser does not support the audio element.
                </audio>
            )}
        </div>
    );
};

export default AudioPlayer;
