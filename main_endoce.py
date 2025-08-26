import sys
from PyQt6.QtWidgets import(QApplication, QMessageBox, QLabel, QVBoxLayout, QLineEdit, QPushButton, QFileDialog, QHBoxLayout, QWidget) # type: ignore
from PyQt6.QtGui import QFont # type: ignore
from PyQt6.QtCore import Qt # type: ignore
from PIL import Image # type: ignore
import random

class EncoderApp(QWidget):
    def __init__(self):
        super().__init__()
        self.filedata = ""

        self.setWindowTitle("Encoder")
        self.setGeometry(100, 100, 500, 250)
        self.setStyleSheet("background-color: #d9f1ff;") 

     
        layout = QVBoxLayout()


        heading = QLabel("Encoder")
        heading.setFont(QFont("Arial", 16, QFont.Weight.Bold))  
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet("color: #003366;")  
        layout.addWidget(heading)


        source_label = QLabel("Source File")
        source_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        source_label.setStyleSheet("color: #00796b;")  
        layout.addWidget(source_label)

        source_layout = QHBoxLayout()
        self.source_line_edit = QLineEdit()
        self.source_line_edit.setPlaceholderText("Select a .txt source file...")
        self.source_line_edit.setReadOnly(True)
        self.source_line_edit.setStyleSheet("background-color: #e0f7fa; color: #003366; border: 1px solid #003366;")
        source_layout.addWidget(self.source_line_edit)

        source_browse_button = QPushButton("Browse")
        source_browse_button.setStyleSheet(
            """
            QPushButton {
                background-color: #00796b; 
                color: white; 
                font-weight: bold; 
                padding: 5px;
                border: 1px solid #003366;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #005b4f; 
                color: #d9f1ff;
                transition: background-color 0.3s, color 0.3s;
            }
            """
        )
        source_browse_button.clicked.connect(self.browse_source_file)
        source_layout.addWidget(source_browse_button)
        layout.addLayout(source_layout)


        encrypted_label = QLabel("Encrypted File")
        encrypted_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        encrypted_label.setStyleSheet("color: #00796b;")  
        layout.addWidget(encrypted_label)

        encrypted_layout = QHBoxLayout()
        self.encrypted_line_edit = QLineEdit()
        self.encrypted_line_edit.setPlaceholderText("Select a .png file to save...")
        self.encrypted_line_edit.setReadOnly(True)
        self.encrypted_line_edit.setStyleSheet("background-color: #e0f7fa; color: #003366; border: 1px solid #003366;")
        encrypted_layout.addWidget(self.encrypted_line_edit)

        encrypted_browse_button = QPushButton("Browse")
        encrypted_browse_button.setStyleSheet(
            """
            QPushButton {
                background-color: #00796b; 
                color: white; 
                font-weight: bold; 
                padding: 5px;
                border: 1px solid #003366;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #005b4f; 
                color: #d9f1ff;
                transition: background-color 0.3s, color 0.3s;
            }
            """
        )
        encrypted_browse_button.clicked.connect(self.browse_encrypted_file)
        encrypted_layout.addWidget(encrypted_browse_button)
        layout.addLayout(encrypted_layout)


        self.process_button = QPushButton("Process")
        self.process_button.setStyleSheet(
            """
            QPushButton {
                background-color: #00796b; 
                color: white; 
                font-weight: bold; 
                padding: 10px;
                border: 1px solid #003366;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #005b4f; 
                color: #d9f1ff;
                transition: background-color 0.3s, color 0.3s;
            }
            """
        )
        self.process_button.clicked.connect(self.process_files)
        layout.addWidget(self.process_button)


        self.setLayout(layout)

    def half_encryption(self, text):
        n = len(text)
        m = (n + 1) // 2
        b = text[0:m]
        c = text[m:n]
        return c + b

    def even_odd_encryption(self, a):
        e = ""
        o = ""
        n = len(a)
        for i in range(n):
            if i % 2 == 0:
                e += a[i]
            else:
                o += a[i]
        return e + o
    
    def customize_image(self, s, half_encryption, even_odd_encryption):
        def sol(s, a):    
            x = 0
            y = 3
            for _ in range((a // 3)):
                a = [ord(i) for i in s[x:y]]
                x += 3
                y += 3  
                yield tuple(a) 
            yield tuple([12, 12, 12])   
            while True: 
                a = [random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)]
                yield tuple(a)  
        a = len(s)
        if a % 3 == 1:
            s = s + "  "
            a = len(s)
        elif a % 3 == 2:
            s = s + " "
            a = len(s)
        half_encryption = half_encryption(s)
        s = even_odd_encryption(half_encryption)
        image_size = (200, 200)

        image = Image.new('RGB', image_size)
        pixels = image.load()

        g = sol(s, a) 
        for y in range(image_size[1]):
            for x in range(image_size[0]):
                t = next(g)
                pixels[x, y] = t 
        return image

    def browse_source_file(self):
        
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Source File", "", "Text Files (*.txt)")
        if file_path:
            
            with open(file_path, "r") as file:
                self.filedata = file.read()


            if len(self.filedata) > 35000:
                self.show_error_message("File size exceeds 35,000 characters!")
                self.source_line_edit.clear()  
            else:
                self.source_line_edit.setText(file_path) 

    def show_error_message(self, message):
        
        error_msg = QMessageBox()
        error_msg.setIcon(QMessageBox.Icon.Critical)
        error_msg.setText(message)
        error_msg.setWindowTitle("Error")
        error_msg.exec()  
        
    def browse_encrypted_file(self):
        file_path, _ = QFileDialog.getSaveFileName(self, "Select Encrypted File Location", "", "Image Files (*.png)")
        if file_path:
            self.encrypted_line_edit.setText(file_path)

    def process_files(self):
        source_file = self.source_line_edit.text()
        encrypted_file = self.encrypted_line_edit.text()
        
        
        encrypted_image = self.customize_image(self.filedata, self.half_encryption, self.even_odd_encryption)
        
        if not source_file.endswith(".txt"):
            print("Invalid source file. Please select a .txt file.")
        elif not encrypted_file.endswith(".png"):
            print("Invalid encrypted file. Please select a .png file.")
        elif not source_file:
            print("No source file selected.")
        elif not encrypted_file:
            print("No encrypted file location selected.")
        else:
            
            encrypted_image.save(encrypted_file)
            print(f"Processing...\nSource File: {source_file}\nEncrypted File: {encrypted_file}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = EncoderApp()
    window.show()
    sys.exit(app.exec())
