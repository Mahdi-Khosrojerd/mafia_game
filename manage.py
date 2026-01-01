import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton, QHBoxLayout, QVBoxLayout, QGridLayout, QLabel, QLayout, QSpacerItem
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

#-------------------------------------

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mafia")
        self.setGeometry(100, 100, 800, 600)
        self.setStyleSheet("background-color: #0a0a1a;")
        self.setup_panel()

    def setup_panel(self):
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # layout
        main_v_layout = QVBoxLayout(central_widget)  # Pass central_widget as parent
        btn_v_layout = QVBoxLayout()
        btn_h_layout = QHBoxLayout()
        
        # widgets
        title_label = QLabel("Mafia Game")
        start_btn = QPushButton("Start")
        setting_btn = QPushButton("Settings")
        close_btn = QPushButton("Close")
        spacer = QSpacerItem(240, 90)
        
        # create style
        button_style = """
            QPushButton {
                background-color: #2d2d5c;
                color: white;
                border: 1px solid #444488;
                padding: 10px;
                font-size: 14px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #3d3d7c;
            }
        """
        # create font
        font = QFont()
        font.setPointSize(60)
        font.setFamily("Arial")
        font.setBold(True)
        # add style
        start_btn.setStyleSheet(button_style)
        setting_btn.setStyleSheet(button_style)
        close_btn.setStyleSheet(button_style)
        # add font
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setFont(font)

        # Connect close button
        close_btn.clicked.connect(self.close)
        
        # Add stretch
        main_v_layout.addStretch()
        
        # add to layout
        btn_v_layout.addWidget(start_btn)
        btn_v_layout.addWidget(setting_btn)
        btn_v_layout.addWidget(close_btn)
        #----
        btn_h_layout.addSpacerItem(spacer)
        btn_h_layout.addLayout(btn_v_layout)
        btn_h_layout.addSpacerItem(spacer)
        #----
        main_v_layout.addWidget(title_label)
        main_v_layout.addSpacerItem(spacer)
        main_v_layout.addLayout(btn_h_layout)
        
        # Add stretch
        main_v_layout.addStretch()

#----------------------------------

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

#--------------------------

if __name__ == "__main__":
    main()