
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import *
from spotify import SpotifyAPI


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