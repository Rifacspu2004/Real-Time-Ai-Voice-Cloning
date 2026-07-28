import asyncio
import edge_tts

async def test():
    communicate = edge_tts.Communicate(
        text="Hello, how are you?",
        voice="en-US-GuyNeural"
    )
    await communicate.save("out1.mp3")

asyncio.run(test())