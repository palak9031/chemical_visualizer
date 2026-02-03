import sys
import requests
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QPushButton, QLabel, QFileDialog, QMessageBox)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# URL of your Django Backend
API_URL = "http://127.0.0.1:8000/api/upload/"

class ChemicalApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chemical Visualizer (Desktop)")
        self.setGeometry(100, 100, 600, 700)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)

        # Title
        self.label = QLabel("Upload CSV to Analyze Equipment")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 16px; font-weight: bold; margin: 10px;")
        self.layout.addWidget(self.label)

        # Upload Button
        self.btn_upload = QPushButton("Select & Upload CSV")
        self.btn_upload.setStyleSheet("padding: 10px; font-size: 14px; background-color: #007bff; color: white;")
        self.btn_upload.clicked.connect(self.upload_file)
        self.layout.addWidget(self.btn_upload)

        # Stats
        self.stats_label = QLabel("")
        self.stats_label.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.stats_label)

        # Chart
        self.figure = Figure(figsize=(5, 4), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.layout.addWidget(self.canvas)

    def upload_file(self):
        fname, _ = QFileDialog.getOpenFileName(self, 'Open file', '.', "CSV files (*.csv)")
        if not fname: return

        self.label.setText(f"Uploading: {fname.split('/')[-1]}...")
        
        try:
            files = {'file': open(fname, 'rb')}
            response = requests.post(API_URL, files=files)
            
            if response.status_code == 201:
                self.update_ui(response.json())
                self.label.setText("Analysis Complete ✅")
            else:
                QMessageBox.critical(self, "API Error", f"Server said: {response.text}")
                self.label.setText("Error occurred.")
                
        except Exception as e:
            QMessageBox.critical(self, "Connection Error", 
                "Could not connect to Backend!\n\nIs your Django terminal running?")
            self.label.setText("Connection Failed")

    def update_ui(self, data):
        self.stats_label.setText(f"Avg Flow: {data['average_flowrate']:.2f} | Avg Press: {data['average_pressure']:.2f}")
        
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.pie(data['type_distribution'].values(), labels=data['type_distribution'].keys(), autopct='%1.1f%%')
        ax.set_title("Equipment Types")
        self.canvas.draw()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ChemicalApp()
    window.show()
    sys.exit(app.exec_())