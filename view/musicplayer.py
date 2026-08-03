from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QSlider

class MusicPlayer(QWidget):
    def __init__(self):
        super().__init__()
        
        # 1. Ativando o fundo estilizado para o QSS funcionar perfeitamente
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        
        self.setObjectName("MusicPlayer")
        
        main_layout = QVBoxLayout(self)
        
        # 2. A Barra de Progresso
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setCursor(Qt.CursorShape.PointingHandCursor)
        self.slider.setObjectName("barraProgresso")
        
        botoes_layout = QHBoxLayout()
        
        self.btn_prev = QPushButton()
        self.btn_play = QPushButton()
        self.btn_next = QPushButton()
        
        self.btn_prev.setIcon(QIcon("assets/skip-back-fill.svg"))
        self.btn_play.setIcon(QIcon("assets/pause-fill.svg"))
        self.btn_next.setIcon(QIcon("assets/skip-forward-fill.svg"))
        
        self.btn_prev.setObjectName("controleBtn")
        self.btn_play.setObjectName("playBtn") 
        self.btn_next.setObjectName("controleBtn")
        
        self.btn_prev.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_play.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_next.setCursor(Qt.CursorShape.PointingHandCursor)
        
        botoes_layout.addStretch() 
        botoes_layout.addWidget(self.btn_prev)
        botoes_layout.addWidget(self.btn_play)
        botoes_layout.addWidget(self.btn_next)
        botoes_layout.addStretch() 
        
        self.btn_prev.setIconSize(QSize(32, 32)) 
        self.btn_play.setIconSize(QSize(40, 40)) # O do play geralmente é um pouquinho maior
        self.btn_next.setIconSize(QSize(32, 32))

        main_layout.addWidget(self.slider)
        main_layout.addLayout(botoes_layout)