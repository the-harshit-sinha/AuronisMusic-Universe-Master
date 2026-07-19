# Authored By Auronis Team © 2025
import asyncio
import importlib
import os

from pyrogram import idle
from pytgcalls.exceptions import NoActiveGroupCall

import config
from AuronisMusicUniverse import LOGGER, app, userbot
from AuronisMusicUniverse.core.call import StreamController
from AuronisMusicUniverse.misc import sudo
from AuronisMusicUniverse.plugins import ALL_MODULES
from AuronisMusicUniverse.utils.database import get_banned_users, get_gbanned
from AuronisMusicUniverse.utils.cookie_handler import fetch_and_store_cookies
from config import BANNED_USERS


async def init():
    # Render (and similar free-tier hosts) spin down web services after
    # ~15 min of inactivity. Set KEEP_ALIVE=True in your env to start a
    # tiny web server + 60-second self-ping loop that keeps this service
    # awake for free. Leave it unset/False on a normal VPS.
    if str(os.environ.get("KEEP_ALIVE", "False")).lower() == "true":
        from keep_alive import keep_alive
        keep_alive()
        LOGGER("AuronisMusicUniverse").info(
            "ᴋᴇᴇᴘ-ᴀʟɪᴠᴇ sᴇʀᴠᴇʀ sᴛᴀʀᴛᴇᴅ (ᴘɪɴɢɪɴɢ ᴇᴠᴇʀʏ 60s)..."
        )

    if (
        not config.STRING1
        and not config.STRING2
        and not config.STRING3
        and not config.STRING4
        and not config.STRING5
    ):
        LOGGER(__name__).error("ᴀssɪsᴛᴀɴᴛ sᴇssɪᴏɴ ɴᴏᴛ ғɪʟʟᴇᴅ, ᴘʟᴇᴀsᴇ ғɪʟʟ ᴀ ᴘʏʀᴏɢʀᴀᴍ sᴇssɪᴏɴ...")
        exit()

    # ✅ Try to fetch cookies at startup
    try:
        await fetch_and_store_cookies()
        LOGGER("AuronisMusicUniverse").info("ʏᴏᴜᴛᴜʙᴇ ᴄᴏᴏᴋɪᴇs ʟᴏᴀᴅᴇᴅ sᴜᴄᴄᴇssғᴜʟʟʏ ✅")
    except Exception as e:
        LOGGER("AuronisMusicUniverse").warning(f"⚠️ᴄᴏᴏᴋɪᴇ ᴇʀʀᴏʀ: {e}")


    await sudo()

    try:
        users = await get_gbanned()
        for user_id in users:
            BANNED_USERS.add(user_id)
        users = await get_banned_users()
        for user_id in users:
            BANNED_USERS.add(user_id)
    except:
        pass

    await app.start()
    for all_module in ALL_MODULES:
        importlib.import_module("AuronisMusicUniverse.plugins" + all_module)

    LOGGER("AuronisMusicUniverse.plugins").info("ᴀᴜʀᴏɴɪs's ᴍᴏᴅᴜʟᴇs ʟᴏᴀᴅᴇᴅ...")

    await userbot.start()
    await StreamController.start()

    try:
        await StreamController.stream_call("http://docs.evostream.com/sample_content/assets/sintel1m720p.mp4")
    except NoActiveGroupCall:
        LOGGER("AuronisMusicUniverse").error(
            "ᴘʟᴇᴀsᴇ ᴛᴜʀɴ ᴏɴ ᴛʜᴇ ᴠᴏɪᴄᴇ ᴄʜᴀᴛ ᴏғ ʏᴏᴜʀ ʟᴏɢ ɢʀᴏᴜᴘ/ᴄʜᴀɴɴᴇʟ.\n\nᴀᴜʀᴏɴɪs ʙᴏᴛ sᴛᴏᴘᴘᴇᴅ..."
        )
        exit()
    except:
        pass

    await StreamController.decorators()
    LOGGER("AuronisMusicUniverse").info(
        "Auronis Music Universe Started Successfully..."
    )
    await idle()
    await app.stop()
    await userbot.stop()
    LOGGER("AuronisMusicUniverse").info("sᴛᴏᴘᴘɪɴɢ ᴀᴜʀᴏɴɪs ᴍᴜsɪᴄ ᴜɴɪᴠᴇʀsᴇ ʙᴏᴛ ...")


if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(init())
