import spotipy
from spotipy.oauth2 import SpotifyOAuth
import dotenv
import os
from pprint import pprint

dotenv.load_dotenv()

class SpotifyAPI:
    def __init__(self):
        self.sp = spotipy.Spotify(
            auth_manager=SpotifyOAuth(
            client_id=os.getenv("CLIENT_ID"),
            client_secret=os.getenv("CLIENT_SECRET"),
            redirect_uri=os.getenv("REDIRECT_URI"),
            scope = (
                "user-read-private "
                "user-library-read "
                "user-read-playback-state "
                "user-read-currently-playing "
                "user-modify-playback-state"
                )
            )
        )
    
    # GETS
    def current_playback(self):
        return self.sp.current_playback()

    def current_user(self):
        return self.sp.current_user()
    
    # USUARIO
    def name(self):
        user = self.current_user()
        name = user['display_name']
        return name

    def image_user(self):
        user = self.current_user()
        if user['images']:
            return user['images'][0]['url']
        return None
    
    # SONGS 
    def playlist_name(self):
        track = self.current_playback()

        if track is None:
            return "Spotify inativo"
        
        context = track.get("context")
        if context and context["type"] == "playlist":
            playlist_id = context["uri"].split(":")[-1]
            playlist = self.sp.playlist(playlist_id)
            return playlist["name"]
    
    def music_image(self):
        track = self.current_playback()
        if track is None:
            return None 
        return track['item']['album']['images'][1]['url']

    def music_name(self):
        track = self.current_playback()
        if track is None:
            return f"Nenhuma música tocando."
        return f"Artist: {track['item']['artists'][0]['name']} \n Song: {track['item']['name']}"
    
    # MUSIC PLAYER
    def estate_playback(self, checked): 
        if checked:
            self.sp.pause_playback()            
        else:
            self.sp.start_playback()
            
    def next_music(self):
        self.sp.next_track()

    def previous_music(self):
        self.sp.previous_track()
        
    def get_progress(self):
        playback = self.current_playback()

        if not playback:
            return None

        return {
            "progress": playback["progress_ms"],
            "duration": playback["item"]["duration_ms"],
            "playing": playback["is_playing"]
        }