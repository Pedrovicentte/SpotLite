import sys
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import *
from spotipy import SpotifyAPI

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # config da janela principal
        self.setWindowTitle('SpotLite')
        self.setFixedSize(QSize(400,500)) # X=400 Y=500
        self.window = QWidget()

        header = QVBoxLayout()      
       
app = QApplication(sys.argv)
janela = MainWindow()
janela.show()


app.exec()