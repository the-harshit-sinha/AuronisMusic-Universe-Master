# Authored By Auronis Team © 2025
from AuronisMusicUniverse.core.bot import MusicBotClient
from AuronisMusicUniverse.core.dir import StorageManager
from AuronisMusicUniverse.core.git import git
from AuronisMusicUniverse.core.userbot import Userbot
from AuronisMusicUniverse.misc import dbb, heroku

from .logging import LOGGER

StorageManager()
git()
dbb()
heroku()

app = MusicBotClient()
userbot = Userbot()


from .platforms import *

Apple = AppleAPI()
Carbon = CarbonAPI()
SoundCloud = SoundAPI()
Spotify = SpotifyAPI()
Resso = RessoAPI()
Telegram = TeleAPI()
YouTube = YouTubeAPI()
