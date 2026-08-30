import asyncio
from telethon import TelegramClient, events
from telethon.sessions import StringSession

API_ID = 33790522
API_HASH = "00e4131295f55452e143c06099c1ddae"
SESSION = "1ApWapzMBu2fBpW8IW21K6HqIweOvVEI3aFA9jSD2cTExmiosgC07c4KEZ9IJOT2jxu9gjiCaskYrVRnjmbQdOF78j7D_R3tPc7djAPlief0dzJ8Ve18zcBi0mHYH60vMAxCbtOPdrS8om1y84Mm-paH4ojTaMwva4MqxQMV2hqsWSnIhxKhrEzdgiA-WmJNV3nAS7ejig6RkVRKfZ7iF3hgkSCreYO9_YugPhwqsDR54DFo5lOzITr-ifaEd8s-f_FlBDrQ4etIlzXFffOXCahkvj8yaJlqYXPWXpb4gXcmFO0Er-DENmHVx0mP5Dadfy_2mmlJcp9_vH87q31qWJx4Dy8uMuRQ="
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
