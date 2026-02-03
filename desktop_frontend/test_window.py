import sys
from PyQt5.QtWidgets import QApplication, QLabel

print("Starting App...")  
app = QApplication(sys.argv)
label = QLabel("If you see this, PyQt5 works!")
label.show()
print("Window Shown...")
sys.exit(app.exec_())