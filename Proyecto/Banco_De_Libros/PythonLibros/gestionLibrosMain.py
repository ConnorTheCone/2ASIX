import tkinter as tk
import numpy as np
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog
from io import BytesIO
import psycopg2
import sys
from PIL import Image, ImageTk



import marcoLibro
import formularioLibro


class bookManagementMain(tk.Frame):


    dbConnection:psycopg2.connect()


    

    def __init__(self, parent, frame, *args, **kwargs):

        tk.Frame.__init__(self, parent, *args, **kwargs)


        self.dbConnection = parent.dbConnection

        def getBooks():

            cursor = self.dbConnection.cursor()
            #cursor.execute("""SELECT "Libro"."ISBN", "Libro"."nombreLibro", "Curso"."nombreCurso", "Asignatura"."nombreAsignatura", 
            #               "Asignatura"."esOptativa", "Libro"."ISBNLibroPrincipal", "Libro"."portada" 
            #               FROM "Libro"
            #               INNER JOIN "Asignatura" on "Asignatura"."codigoAsignatura" = "Libro"."codigoAsignatura"
            #               INNER JOIN "Curso" ON "Curso"."codigoCurso" = "Asignatura"."codigoCurso" """)

            cursor.execute("""SELECT "Libro"."ISBN", "Libro"."nombreLibro", "Curso"."nombreCurso","Curso"."codigoCurso", 
                            "Asignatura"."nombreAsignatura","Asignatura"."codigoAsignatura" ,"Asignatura"."esOptativa", 
                            "Libro"."ISBNLibroPrincipal", "Libro"."portada", count("Ejemplar"."ISBN")
                            FROM "Libro"
                            INNER JOIN "Asignatura" ON "Asignatura"."codigoCurso" = "Libro"."codigoCurso"
                            INNER JOIN "Curso" ON "Curso"."codigoCurso" = "Asignatura"."codigoCurso"
							LEFT JOIN "Ejemplar" ON "Ejemplar"."ISBN" = "Libro"."ISBN"
							GROUP BY ("Libro"."ISBN", "Libro"."nombreLibro", "Curso"."nombreCurso","Curso"."codigoCurso", 
                            "Asignatura"."nombreAsignatura","Asignatura"."codigoAsignatura" ,"Asignatura"."esOptativa", 
                            "Libro"."ISBNLibroPrincipal", "Libro"."portada")
                            """)
    
            resultadoConsulta = cursor.fetchall()

            indice = 0

            booksGrid.portadas = []
            

            for datos in resultadoConsulta:

                #Consulta
                #0-ISBN | 1-Nombre-Libro | 2-Nombre-Curso | 3-Codigo-Curso | 4-Nombre-Asignatura | 5-CodigoA-signatura | 6-Optativa | 7-ISBN-Principal | 8-Portada(Bytea) | 9-Cantidad-ejemplares

                #Tabla
                # 0-ISBN | 1-Nombre-Libro | 2-Nombre-Asignatura | 3-Nombre-Curso | 4-Optiativa | 5-Ejemplares


                img = imageFromBytea(datos[8])
                resizedImg = img.resize((75,100))

                self.finalImage = ImageTk.PhotoImage(resizedImg)

                booksGrid.insert(parent="",index=indice, image=self.finalImage, values=(datos[0],datos[1],datos[4],datos[2], datos[6], datos[9]))
                booksGrid.portadas.append(self.finalImage)
                indice += 1

        def imageFromBytea(_bits):

            img = None

            if _bits is None:
                img = Image.open("./Media/Libros/portadaPorDefecto.png", "r")
                #img = Image.open("PythonLibros/Media/Libros/portadaPorDefecto.png", "r")

            else:

                bytsImage = BytesIO(_bits)
                img = Image.open(bytsImage, "r")


            return img

        def showBookImportForm():

            booksTreeViewContainer.pack_forget()
            newBookButton.pack_forget()

            formReturnButton.pack(side=tk.LEFT)

            mainFormFrame.pack()

        def showManagementMain():

            mainFormFrame.pack_forget()
            formReturnButton.pack_forget()
            booksTreeViewContainer.pack()
            newBookButton.pack(side=tk.LEFT)

        def onBookEdit():
            showBookImportForm()

            if len(booksGrid.focus()) == 0:

                parent.popError(inputMessage="Debe elegir un libro", inputDetail="Para ver los detalles de un libro debe de elegir un libro")
                return

            #print(booksGrid.item(booksGrid.selection()).get("values")[0])

            self.bookForm.preFillForm(booksGrid.item(booksGrid.selection()).get("values"))
            pass

        def newBookForm():
            showBookImportForm()

            self.bookForm.newBookForm()
            pass

        mainFrame = tk.Frame(parent.bookManagementTabFrame)
        mainFrame.pack(fill=tk.X)

        topFrame = tk.Frame(mainFrame)
        topFrame.pack()

        midFrame = tk.Frame(mainFrame)
        midFrame.pack()

        bottomFrame = tk.Frame(mainFrame)
        bottomFrame.pack(fill=tk.X)

        mainFormFrame = tk.Frame(midFrame)


        booksGridContainer = tk.Frame(midFrame)
        booksGridContainer.pack()

        booksTreeViewContainer = tk.Frame(booksGridContainer)
        booksTreeViewContainer.pack()

        booksTopFiltersFrame = tk.Frame(booksGridContainer)
        booksTopFiltersFrame.pack(side=tk.TOP, fill=tk.X)

        bookGradeDropDown = ttk.Combobox(booksTopFiltersFrame)

        booksGrid = ttk.Treeview(booksTreeViewContainer,height="5")
        
        booksGridButtons = tk.Frame(booksGridContainer)
        booksGridButtons.pack(side=tk.BOTTOM, fill=tk.X)

        bottomButtonsFrame = tk.Frame(bottomFrame)
        bottomButtonsFrame.pack(fill=tk.X, padx=120)

        estiloTabla = ttk.Style()
        estiloTabla.configure("Treeview", rowheight=100)

        booksGrid["columns"] = ("ISBN", "Nombre" ,"Asignatura", "Curso", "Optativa", "Ejemplares")

        booksGrid.column("#0", anchor="center", width=100, stretch=False)
        #booksGrid.column("ISBN", anchor=tk.W, width=100)
        #booksGrid.column("Nombre", anchor=tk.W, width=120)
        #booksGrid.column("Asignatura", anchor=tk.W, width=100)
        #booksGrid.column("Curso", anchor=tk.W, width=100)

        booksGrid.heading("ISBN", text="ISBN", anchor=tk.W)
        booksGrid.heading("Nombre", text="Nombre", anchor=tk.W)
        booksGrid.heading("Asignatura", text="Asignatura", anchor=tk.W,)        
        booksGrid.heading("Curso", text="Curso", anchor=tk.W)
        booksGrid.heading("Optativa", text="Optativa", anchor=tk.W)
        booksGrid.heading("Ejemplares", text="Ejemplares", anchor=tk.W)


        booksGrid.pack(side=tk.LEFT)

        verticalSscroll = ttk.Scrollbar(booksTreeViewContainer, orient="vertical", command=booksGrid.yview)
        verticalSscroll.pack(side=tk.RIGHT, fill="y")

        booksGrid.configure(yscrollcommand=verticalSscroll.set)

        newBookButton = tk.Button(bottomButtonsFrame, text="Nuevo libro", command=showBookImportForm)
        newBookButton.pack(side=tk.LEFT)

        importBooksButton = tk.Button(bottomButtonsFrame, text="Importar Libros")
        importBooksButton.pack(side=tk.LEFT)

        bookEditButton = tk.Button(bottomButtonsFrame, text="Editar", command=onBookEdit)
        #bookEditButton.config(state=tk.DISABLED)
        bookEditButton.pack(side=tk.RIGHT)

        formReturnButton = tk.Button(bottomButtonsFrame, text="Volver", command=showManagementMain)

        self.bookForm = formularioLibro.bookInsertForm(self, parent, mainFormFrame, *args, **kwargs)
        self.bookForm.pack()


        getBooks()

        #self.pruebaMarco = marcoLibro.marcoLibroMain(self, parent, mainFrame, *args, **kwargs, )
        #self.pruebaMarco.pack()








