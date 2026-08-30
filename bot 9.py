import asyncio
from telethon import TelegramClient, events
from telethon.sessions import StringSession

API_ID = 33790522
API_HASH = "00e4131295f55452e143c06099c1ddae"
SESSION = "1ApWapzMBu386HtakpCNw9J3caNx2cZBCdUYShyvnt_iwOt1BZdrhzfTDURdJ_qwF36LS7qF4oA7tM7JCzKUB0uKu-R7ZPpbvfU8O81zVkTHhtTxu1C87a3Nm9E9iPUIf5nmMv-SDyr9IiP9S5ULeksJtmpDWefLQa_kDYY5YPcSCMwL0RCxn0DvXXmYqPr5fSuSQXVJdiz5N2LrrNJH22WkirD12xBUP4xNXRY2FtHhbBDoKWncwBNTv9MNgxfONx3jMV5KG5pO3mu-yWTFN8Cskzqb7P3TB8Q4kZgk4MBXg3JG8t535LDMhAAPqko2aXNrPAoXjJ1sOyMQ4qE3tQoGCP-6OHuM="
SOURCE = "@kroabscrap"
TARGET = "Barwarii628"

client = TelegramClient(StringSession(SESSION), API_ID, API_HASH)

@client.on(events.NewMessage(chats=SOURCE))
async def handler(e):
    try:
        msg = e.message.text
        if msg and msg.strip():
            await client.send_message(TARGET, f"{msg}\n\ndev @warven_24 💻")
            print("✅ نێردرا + dev @warven_24 💻")
        else:
            print("⏭️ بەتاڵ")
    except Exception as err:
        print(f"❌ {err}")

async def main():
    await client.start()
    print("🚀 کاردەکات...")
    await client.run_until_disconnected()

asyncio.run(main())
