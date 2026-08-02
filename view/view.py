import sys
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import *
from widgets import HeaderWidget, MusicWidget, MusicPlayer

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # config da janela principal
        self.setWindowTitle('SpotLite')
        self.setFixedSize(QSize(400,600)) # X=400 Y=500
        
        window = QWidget()
        self.setCentralWidget(window)
        
        layout = QVBoxLayout(window)
        layout.addWidget(HeaderWidget())
        layout.addWidget(MusicWidget())
        layout.addWidget(MusicPlayer())    
       
app = QApplication(sys.argv)
janela = MainWindow()
janela.show()


app.exec()