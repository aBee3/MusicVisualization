from ytmusicapi import YTMusic, OAuthCredentials
import os
from dotenv import load_dotenv

# Load credentials from .env file
load_dotenv()  
YT_CLIENT_ID = os.getenv("YT_CLIENT_ID")
YT_CLIENT_SECRET = os.getenv("YT_CLIENT_SECRET")

# Initialize YTMusic with OAuth credentials
ytmusic = YTMusic('oauth.json', oauth_credentials=OAuthCredentials(client_id=YT_CLIENT_ID, client_secret=YT_CLIENT_SECRET))

def fetch_library_songs():
    songs = ytmusic.get_library_songs(limit=5)
    for song in songs:
        print(f"Title: {song['title']}, Artist: {song['artists'][0]['name']}")
        
        
fetch_library_songs()

