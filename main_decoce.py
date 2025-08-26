import sys
from PyQt6.QtWidgets import(QApplication, QLabel, QVBoxLayout, QLineEdit, QPushButton, QFileDialog, QHBoxLayout, QWidget)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
from PIL import Image

class DecoderApp(QWidget):
    def __init__(self):
        super().__init__()


        self.setWindowTitle("Decoder")
        self.setGeometry(100, 100, 500, 250)
        self.setStyleSheet("background-color: #fbe7c6;")  
        

        layout = QVBoxLayout()


        heading = QLabel("Decoder")
        heading.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet("color: #6d4c41;")  
        layout.addWidget(heading)


        source_label = QLabel("Encoded Image File")
        source_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        source_label.setStyleSheet("color: #8d6e63;")  
        layout.addWidget(source_label)

        source_layout = QHBoxLayout()
        self.source_line_edit = QLineEdit()
        self.source_line_edit.setPlaceholderText("Select the encoded .png file...")
        self.source_line_edit.setReadOnly(True)
        self.source_line_edit.setStyleSheet("background-color: #fbe9e7; color: #5d4037; border: 1px solid #5d4037;")
        source_layout.addWidget(self.source_line_edit)

        source_browse_button = QPushButton("Browse")
        source_browse_button.setStyleSheet(
            "background-color: #8d6e63; color: white; font-weight: bold; padding: 5px;"
        )
        source_browse_button.clicked.connect(self.browse_source_file)
        source_layout.addWidget(source_browse_button)
        layout.addLayout(source_layout)


        decoded_label = QLabel("Decoded Text File")
        decoded_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        decoded_label.setStyleSheet("color: #8d6e63;")
        layout.addWidget(decoded_label)

        decoded_layout = QHBoxLayout()
        self.decoded_line_edit = QLineEdit()
        self.decoded_line_edit.setPlaceholderText("Select where to save the decoded .txt file...")
        self.decoded_line_edit.setReadOnly(True)
        self.decoded_line_edit.setStyleSheet("background-color: #fbe9e7; color: #5d4037; border: 1px solid #5d4037;")
        decoded_layout.addWidget(self.decoded_line_edit)

        decoded_browse_button = QPushButton("Browse")
        decoded_browse_button.setStyleSheet(
            "background-color: #8d6e63; color: white; font-weight: bold; padding: 5px;"
        )
        decoded_browse_button.clicked.connect(self.browse_decoded_file)
        decoded_layout.addWidget(decoded_browse_button)
        layout.addLayout(decoded_layout)


        self.process_button = QPushButton("Decode")
        self.process_button.setStyleSheet(
            "background-color: #8d6e63; color: white; font-weight: bold; padding: 10px;"
        )
        self.process_button.clicked.connect(self.process_files)
        layout.addWidget(self.process_button)


        self.setLayout(layout)

    def browse_source_file(self):
        
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Encoded Image File", "", "Image Files (*.png)"
        )
        if file_path:
            self.source_line_edit.setText(file_path)

    def browse_decoded_file(self):
        
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Select Decoded Text File Location", "", "Text Files (*.txt)"
        )
        if file_path:
            self.decoded_line_edit.setText(file_path)

    def even_odd_decryption(self, data):
        n = len(data)
        e_len = (n + 1) // 2
        e = data[:e_len]
        o = data[e_len:]
        original = ""
        for i in range(n):
            if i % 2 == 0:
                original += e[0]
                e = e[1:]
            else:
                original += o[0]
                o = o[1:]
        return original

    def half_decryption(self, encrypted):
        n = len(encrypted)
        m = (n + 1) // 2
        c = encrypted[:n - m]
        b = encrypted[n - m:]
        original = b + c
        return original

    def process_files(self):
        source_file = self.source_line_edit.text()
        decoded_file = self.decoded_line_edit.text()

        if not source_file:
            print("No source file selected.")
            return

        if not decoded_file:
            print("No decoded file location selected.")
            return

        try:
            
            image = Image.open(source_file)
            image = image.convert("RGB")
            pixels = image.load()
            width, height = image.size

            data = ""
            stop_flag = False

            for y in range(height):
                for x in range(width):
                    r, g, b = pixels[x, y]
                    if [r, g, b] == [12, 12, 12]:
                        stop_flag = True
                        break
                    data += chr(r) + chr(g) + chr(b)
                if stop_flag:
                    break


            decoded_data = self.half_decryption(self.even_odd_decryption(data))


            with open(decoded_file, "w") as file:
                file.write(decoded_data)

            print(f"Decoded successfully! Decoded file saved at: {decoded_file}")

        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DecoderApp()
    window.show()
    sys.exit(app.exec())