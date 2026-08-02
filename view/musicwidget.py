from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import *
from spotify import SpotifyAPI
import requests

class MusicWidget(QWidget):
        def __init__(self):
            super().__init__()
            
            self.sp = SpotifyAPI()
            
            layout =  QVBoxLayout(self)
            
            url = self.sp.music_image()
            response = requests.get(url)
            
            pixmap = QPixmap()
            pixmap.loadFromData(response.content)
            pixmap = pixmap.scaled(
                        200,
                        200,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
            )

            self.playlist_name_label = QLabel(self.sp.playlist_name())
            self.music_image = QLabel()
            self.music_image.setPixmap(pixmap)
            self.music_name_label = QLabel(self.sp.music_name())
            
            layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)
            layout.addWidget(self.playlist_name_label)
            layout.addWidget(self.music_image)
            layout.addWidget(self.music_name_label)