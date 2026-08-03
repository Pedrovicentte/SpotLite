import sys
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import *
from view.header import HeaderWidget
from view.musicwidget import MusicWidget
from view.musicplayer import MusicPlayer

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # config da janela principal
        self.setWindowTitle('SpotLite')
        self.setFixedSize(QSize(400,600)) # X=400 Y=500
        
        window = QWidget()
        self.setCentralWidget(window)


        layout = QVBoxLayout(window)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        layout.addWidget(HeaderWidget())
        layout.addWidget(MusicWidget())
        layout.addWidget(MusicPlayer())    
       
app = QApplication(sys.argv)
janela = MainWindow()

with open("assets/style.qss", "r", encoding="utf-8") as file:
    app.setStyleSheet(file.read())
    
janela.show()


app.exec()