from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout,
    QPushButton, QLabel, QListWidget, QFileDialog)
from PIL import Image, ImageFilter
import os

class ImageProcessor():
    def __init__(self):
        self.image = None
        self.directory = None
        self.filename = None
        # Unificamos el nombre de la carpeta de guardado
        self.save_directory = 'edited/'

    def load_image(self, directory, filename):
        self.directory = directory
        self.filename = filename
        img_path = os.path.join(directory, filename)
        self.image = Image.open(img_path)

    def show_image(self, path):
        img_lb.hide()
        pix_imgmap = QPixmap(path)
        width = img_lb.width()
        height = img_lb.height()
        pix_imgmap = pix_imgmap.scaled(width, height, Qt.KeepAspectRatio)
        img_lb.setPixmap(pix_imgmap)
        img_lb.show()

    def save_image(self):
        # 1. Crear el directorio si no existe
        path = os.path.join(self.directory, self.save_directory)
        if not os.path.exists(path):
            os.mkdir(path)
        
        # 2. Guardar la imagen modificada en esa ruta
        img_path = os.path.join(path, self.filename)
        self.image.save(img_path)

    # LOS 5 MÉTODOS DE EDICIÓN
    def change_to_bw(self):
        if self.image:
            self.image = self.image.convert('L') # Corregido: conmvert -> convert
            self.save_image()
            img_path = os.path.join(self.directory, self.save_directory, self.filename)
            self.show_image(img_path)

    def turn_left(self):
        if self.image:
            self.image = self.image.transpose(Image.ROTATE_90)
            self.save_image()
            img_path = os.path.join(self.directory, self.save_directory, self.filename)
            self.show_image(img_path)

    def turn_right(self):
        if self.image:
            self.image = self.image.transpose(Image.ROTATE_270)
            self.save_image()
            img_path = os.path.join(self.directory, self.save_directory, self.filename)
            self.show_image(img_path)

    def mirror(self):
        if self.image:
            self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
            self.save_image()
            img_path = os.path.join(self.directory, self.save_directory, self.filename)
            self.show_image(img_path)

    def sharpen(self):
        if self.image:
            self.image = self.image.filter(ImageFilter.SHARPEN)
            self.save_image()
            img_path = os.path.join(self.directory, self.save_directory, self.filename)
            self.show_image(img_path)


working_directory = ""
current_image = ImageProcessor()

app = QApplication([])
# VENTANA PRINCIPAL
main_window = QWidget()
main_window.setWindowTitle('Image Editor')
main_window.resize(900, 600)

# APP INTERFACE WIDGETS
# COL 1
folder_btn = QPushButton('Carpeta')
images_list = QListWidget()

# COL 2
img_lb = QLabel('Image')
btn_left = QPushButton('Izquierda')
btn_right = QPushButton('Derecha')
btn_mirror = QPushButton('Espejo')
btn_sharp = QPushButton('Nitidez')
btn_bw = QPushButton('B/N')

# LAYOUTS
main_layout = QHBoxLayout()

# Layout col 1
col_1 = QVBoxLayout()
col_1.addWidget(folder_btn)
col_1.addWidget(images_list)

# Layout col 2
col_2 = QVBoxLayout()
col_2.addWidget(img_lb, stretch=90)
function_row = QHBoxLayout()
function_row.addWidget(btn_left)
function_row.addWidget(btn_right)
function_row.addWidget(btn_mirror)
function_row.addWidget(btn_sharp)
function_row.addWidget(btn_bw)
col_2.addLayout(function_row)

# ESTABLECIENDO LOS LAYOUTS
main_layout.addLayout(col_1, stretch=20)
main_layout.addLayout(col_2, stretch=80)
main_window.setLayout(main_layout)

# FUNCIONALIDAD
def choose_working_directory():
    global working_directory
    working_directory = QFileDialog.getExistingDirectory()

def filter(files, extensions):
    result = []
    for filename in files:
        for ext in extensions:
            # Añadido .lower() para aceptar extensiones en mayúsculas como .JPG
            if filename.lower().endswith(ext): 
                result.append(filename)
    return result

def show_filenames_list():
    extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
    choose_working_directory()
    if working_directory: # Verifica si el usuario no canceló la selección
        filenames = filter(os.listdir(working_directory), extensions)
        images_list.clear()
        for filename in filenames:
            images_list.addItem(filename)

def show_current_img():
    if images_list.currentRow() >= 0:
        filename = images_list.currentItem().text()
        current_image.load_image(working_directory, filename)     
        ruta_de_imagen = os.path.join(working_directory, current_image.filename)
        current_image.show_image(ruta_de_imagen)

# CONEXIÓN DE EVENTOS
images_list.currentRowChanged.connect(show_current_img)
folder_btn.clicked.connect(show_filenames_list)

# Conectando los botones de edición con los métodos de ImageProcessor
btn_bw.clicked.connect(current_image.change_to_bw)
btn_left.clicked.connect(current_image.turn_left)
btn_right.clicked.connect(current_image.turn_right)
btn_mirror.clicked.connect(current_image.mirror)
btn_sharp.clicked.connect(current_image.sharpen)

main_window.show()
app.exec()
