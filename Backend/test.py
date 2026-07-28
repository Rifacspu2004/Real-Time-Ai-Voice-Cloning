import asyncio
import edge_tts

async def test():
    communicate = edge_tts.Communicate(
        text="தமிழ் மொழி உலகின் மிக பழமையான மொழிகளில் ஒன்றாகும்.",
        voice="en-US-AriaNeural"
    )
    await communicate.save("test.mp3")

asyncio.run(test())