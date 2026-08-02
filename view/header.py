from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import *
from spotify import SpotifyAPI
import requests

class HeaderWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedHeight(80)        
        self.setObjectName("HeaderWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True) 
        
        self.sp = SpotifyAPI()
        
        layout = QHBoxLayout(self)

        url = self.sp.image_user()
        response = requests.get(url)
        
        pixmap = QPixmap()
        pixmap.loadFromData(response.content)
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

