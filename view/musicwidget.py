from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import *
from spotify import SpotifyAPI
import requests

class MusicWidget(QWidget):
    def __init__(self):
        super().__init__()
        # Ajustando tamanho e definindo classe
        self.setFixedHeight(400)        
        self.setObjectName("MusicWidget")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True) 

        self.sp = SpotifyAPI()
        layout = QVBoxLayout(self)
        
        self.musica_atual = "" 
    
        # 1. Cria as labels apenas uma vez, com os textos temporários
        self.playlist_name_label = QLabel("Carregando...")
        self.music_image = QLabel()
        self.music_name_label = QLabel("Aguardando Spotify...")
        
        # 2. Centraliza
        self.playlist_name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.music_image.setAlignment(Qt.AlignmentFlag.AlignCenter) 
        self.music_name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # 3. Adiciona botões na tela
        layout.addWidget(self.playlist_name_label)
        layout.addWidget(self.music_image)
        layout.addWidget(self.music_name_label)
        
        # 4. Cria um timer para atualizar 
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.atualizar_interface)
        self.timer.start(3000) 
        self.atualizar_interface() # Chama a primeira vez para não esperar 5s
            
    def atualizar_interface(self):
        novo_nome = self.sp.music_name()
        
        if novo_nome != self.musica_atual:
            
            self.musica_atual = novo_nome
            
            self.music_name_label.setText(novo_nome)
            self.playlist_name_label.setText(self.sp.playlist_name())
            
            # Pega a URL e faz o download apenas quando a música muda
            url = self.sp.music_image()
            response = requests.get(url)
            
            # Importando imagem da musica
            pixmap = QPixmap()
            pixmap.loadFromData(response.content)
            pixmap = pixmap.scaled(
                200,
                200,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            
            # Altera a imagem
            self.music_image.setPixmap(pixmap)