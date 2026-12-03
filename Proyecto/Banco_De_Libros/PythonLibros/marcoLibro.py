import tkinter as tk
import numpy as np
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog
from io import BytesIO
import sys
from PIL import Image, ImageTk


class marcoLibroMain(tk.Frame):

    def __init__(self, parent, frame, contenedor, *args, **kwargs):


        selectedFile = None

        tk.Frame.__init__(self, parent, *args, **kwargs)

       
        mainFrame = tk.Frame(contenedor)
        mainFrame.pack()


        filePath:str = "PythonLibros/Media/Libros/portadaPorDefecto.png"



        def setUpBanner():

            with open(filePath, "r") as file:

                #selectedFile = file.read()
                img = Image.open(filePath)
                img = img.resize((100,100))

                print(img)

                selectedFile = ImageTk.PhotoImage(img)

                print(selectedFile)

                imageLabel.config(image=selectedFile)
                imageLabel.image = selectedFile

            pass


        #region contenido principal

        bookNameLabel = tk.Label(mainFrame, text="Libro")
        bookNameLabel.pack()

        imageLabel = tk.Label(mainFrame, image=selectedFile)
        imageLabel.pack()


        setUpBanner()
        

        #endregion




