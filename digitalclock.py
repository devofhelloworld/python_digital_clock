import sys 
import os
from PyQt5.QtWidgets import QApplication , QWidget , QVBoxLayout , QLabel
from PyQt5.QtCore import Qt , QTimer , QTime
from PyQt5.QtGui import QFont ,QFontDatabase

class DigitalClock(QWidget):
  def __init__(self):
    super().__init__()
    self.setGeometry(500,300,500,100)
    self.timer = QTimer(self)
    self.time_label = QLabel(self)
    self.initUI()

  def initUI(self):
    self.setWindowTitle("Digital Clock")
    self.time_label.setStyleSheet("color:green;"
                                  )
    
    font_path = os.path.join(os.path.dirname(__file__), "DS-DIGIT.TTF")
    font_id = QFontDatabase.addApplicationFont(font_path)
    if font_id != -1:
      font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
      my_font = QFont(font_family, 150)
    else:
      my_font = QFont("Arial", 40)
    self.time_label.setFont(my_font)
    

    vbox = QVBoxLayout()
    vbox.addWidget(self.time_label)
    self.setLayout(vbox)
    self.time_label.setAlignment(Qt.AlignCenter)
    self.setStyleSheet("background-color:black")

    self.timer.timeout.connect(self.update)
    self.timer.start(1000)

  def update(self):
    current_time = QTime.currentTime().toString("hh:mm:ss AP")
    self.time_label.setText(current_time)



if __name__ == '__main__':
  app = QApplication(sys.argv)
  clock = DigitalClock()
  clock.show()
  sys.exit(app.exec_())