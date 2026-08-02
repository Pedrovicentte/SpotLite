import sys
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import *

class HeaderWidget(QWidget):
    def __init__(self):
        super().__init__()
        
        frame = QFrame()
        layout = QHBoxLayout(self)
        
        self.avatar_label = QLabel("[Foto]")
        self.name_label = QLabel("My Name")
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
            
            layout.setAlignment(Qt.AlignmentFlag.AlignJustify)
            layout.addWidget(self.playlist_name_label)
            layout.addWidget(self.music_image)
            layout.addWidget(self.music_name_label)

class MusicPlayer(QWidget):
    def __init__(self):
        super().__init__()
         
        layout = QHBoxLayout(self)
        
        self.previous_song = QPushButton("PREVIOUS SONG")
        layout.addStretch()
        self.pause_button = QPushButton("PAUSE/PLAY")
        layout.addStretch()
        self.next_song = QPushButton("NEXT SONG")
        layout.addStretch()
        
        
        layout.setAlignment(
            Qt.AlignmentFlag.AlignBottom |
            Qt.AlignmentFlag.AlignVCenter
        )
        
        layout.addWidget(self.previous_song)
        layout.addWidget(self.pause_button)
        layout.addWidget(self.next_song)

