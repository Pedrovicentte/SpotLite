from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import *
from spotify import SpotifyAPI

class HeaderWidget(QWidget):
    def __init__(self):
        super().__init__()
        
        self.sp = SpotifyAPI()
        
        layout = QHBoxLayout(self)
        pixmap = QPixmap()
        
        pixmap.loadFromData(self.sp.image_user())
        
        pixmap = pixmap.scaled(
            50,
            50,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
            )
        
        self.avatar_label = QLabel()
        self.avatar_label.setPixmap(pixmap)
        self.name_label = QLabel(self.sp.name())
        self.theme_button = QPushButton("Light")
        
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        layout.addWidget(self.avatar_label)
        layout.addWidget(self.name_label)
        layout.addStretch()
        layout.addWidget(self.theme_button)
        
    
class MusicWidget(QWidget):
        def __init__(self):
            super().__init__()
            
            layout =  QVBoxLayout(self)
            
            self.playlist_name_label = QLabel("PLAYLIST NAME")
            self.music_image = QLabel("[MUSIC WIDGET]")
            self.music_name_label = QLabel("MUSIC NAME")
            
            layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)
            layout.addWidget(self.playlist_name_label)
            layout.addWidget(self.music_image)
            layout.addWidget(self.music_name_label)

class MusicPlayer(QWidget):
    def __init__(self):
        super().__init__()
         
        layout = QHBoxLayout(self)
        
        self.previous_song = QPushButton("PREVIOUS SONG")
        self.pause_button = QPushButton("PAUSE/PLAY")
        self.next_song = QPushButton("NEXT SONG")
        
        
        layout.setAlignment(
            Qt.AlignmentFlag.AlignBottom |
            Qt.AlignmentFlag.AlignVCenter
        )
        
        layout.addWidget(self.previous_song)
        layout.addWidget(self.pause_button)
        layout.addWidget(self.next_song)

