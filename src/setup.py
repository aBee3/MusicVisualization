# auth_oauth.py
from ytmusicapi.auth.oauth import OAuthCredentials, RefreshingToken
from ytmusicapi import YTMusic
import os
from dotenv import load_dotenv

load_dotenv()  # loads .env from the project root
YT_CLIENT_ID = os.getenv("YT_CLIENT_ID")
YT_CLIENT_SECRET = os.getenv("YT_CLIENT_SECRET")

print("Client ID:", YT_CLIENT_ID)
print("Client Secret:", YT_CLIENT_SECRET)

# opens browser, writes oauth.json for authenticated session
RefreshingToken.prompt_for_token(
    OAuthCredentials(YT_CLIENT_ID, YT_CLIENT_SECRET),
    open_browser=True,
    to_file="oauth.json",
)

# sanity check
yt = YTMusic("oauth.json", oauth_credentials=OAuthCredentials(YT_CLIENT_ID, YT_CLIENT_SECRET))
print(yt.get_library_songs(limit=1))
