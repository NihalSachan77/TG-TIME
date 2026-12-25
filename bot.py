
import asyncio
from datetime import datetime
from zoneinfo import ZoneInfo
from pyrogram import Client

API_ID = 37200509
API_HASH = "004ef0f541bbdc33249c611b6a735143"

NAME_PREFIX = "𝓐𝓪𝓻𝔂𝓪ᥫ᭡"

app = Client(
    "time_name_session",
    api_id=API_ID,
    api_hash=API_HASH
)

async def auto_time_name():
    while True:
        try:
            now = datetime.now(ZoneInfo("Asia/Kolkata"))
            time_text = now.strftime("%I:%M %p")

            new_name = f"{NAME_PREFIX} | {time_text}"

            await app.update_profile(
                first_name=new_name
            )

            print(f"Name updated: {new_name}")

        except Exception as e:
            print("Error:", e)

        await asyncio.sleep(60)

async def main():
    async with app:
        print("Telegram Auto Time Name Started!")
        await auto_time_name()

if __name__ == "__main__":
    asyncio.run(main())
