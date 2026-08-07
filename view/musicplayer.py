from PyQt6.QtCore import Qt, QSize, QTimer
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QSlider
from spotify import SpotifyAPI

class MusicPlayer(QWidget):
    def __init__(self):
        super().__init__()
        
        self.sp = SpotifyAPI()
        # Ativando o fundo estilizado para o QSS funcionar perfeitamente
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(115)
        self.setObjectName("MusicPlayer")
        
        main_layout = QVBoxLayout(self)
        
        # A Barra de Progresso
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setCursor(Qt.CursorShape.PointingHandCursor)
        self.slider.setObjectName("barraProgresso")
        
        botoes_layout = QHBoxLayout()
        
        self.btn_prev = QPushButton()
        self.btn_play = QPushButton()
        self.btn_next = QPushButton()
        
        # Para mudar o icone do player
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_player)
        self.timer.start(500)
        self.update_player()
        
        # Volta para musica anterior
        self.btn_prev.setIcon(QIcon("assets/skip-back-fill.svg"))
        self.btn_prev.clicked.connect(self.sp.previous_music)
        
        # Troca Musica a cada click
        self.btn_next.setIcon(QIcon("assets/skip-forward-fill.svg"))
        self.btn_next.clicked.connect(self.sp.next_music)
        
        # Muda o icone play/start a cada click
        self.btn_play.setIcon(QIcon("assets/play-fill.svg"))
        self.btn_play.setCheckable(True)
        self.btn_play.clicked.connect(self.sp.estate_playback)
        self.btn_play.clicked.connect(self.change_icon)
        
        self.btn_prev.setObjectName("controleBtn")
        self.btn_play.setObjectName("playBtn") 
        self.btn_next.setObjectName("controleBtn")
        
        self.btn_prev.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_play.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_next.setCursor(Qt.CursorShape.PointingHandCursor)
        
        # Adicions os widgets na tela
        botoes_layout.addStretch() 
        botoes_layout.addWidget(self.btn_prev)
        botoes_layout.addWidget(self.btn_play)
        botoes_layout.addWidget(self.btn_next)
        botoes_layout.addStretch() 
        
        self.btn_prev.setIconSize(QSize(32, 32)) 
        self.btn_play.setIconSize(QSize(35, 35))
        self.btn_next.setIconSize(QSize(32, 32))

        main_layout.addWidget(self.slider)
        info = self.sp.get_progress()
        main_layout.addLayout(botoes_layout)
        
    def change_icon(self, checked):
        self.sp.estate_playback(checked)
        icon = "assets/play-fill.svg" if checked else "assets/pause-fill.svg"
        self.btn_play.setIcon(QIcon(icon))
        
    def update_player(self):
        playback = self.sp.current_playback()

        if playback:
            icon = (
                "assets/pause-fill.svg"
                if playback["is_playing"]
                else "assets/play-fill.svg"
            )
            self.btn_play.setIcon(QIcon(icon))
        
        info = self.sp.get_progress()

        if info:
            self.playing = info["playing"]
            self.slider.setMaximum(info["duration"])
            self.slider.setValue(info["progress"])

