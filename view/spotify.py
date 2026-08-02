import spotipy
from spotipy.oauth2 import SpotifyOAuth
import requests
import dotenv
import os

dotenv.load_dotenv()

class SpotifyAPI:
    def __init__(self):
        self.sp = spotipy.Spotify(
            auth_manager=SpotifyOAuth(
            client_id=os.getenv("CLIENT_ID"),
            client_secret=os.getenv("CLIENT_SECRET"),
            redirect_uri=os.getenv("REDIRECT_URI"),
            scope="user-library-read"
    )
)
    def name(self):
        user = self.sp.current_user()
        name = user['display_name"']
        return name

    def image_user(self):
        user = self.sp.current_user()
        if user['images']:
            image_user = user['images'][0]['url']
            
            return image_user
        return None
    
sp = SpotifyAPI()

print(sp.image_user())