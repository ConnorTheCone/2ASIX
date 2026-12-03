import tkinter as tk
import numpy as np
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog
from io import BytesIO
import psycopg2
import sys
from PIL import Image, ImageTk



class bookInsertForm(tk.Frame):

    dbConnection:psycopg2.connect()

    textVariable:tk.StringVar()

    gradeAndSubjectIDsList:list = []
    isbnAndBookName:list = []
    rawBookIMage = None
    imageBin = None
    secondaryBookCheckBoxValue:tk.BooleanVar(value=False)

    updateMode:bool = False

    #region Seleccion del frame padre de BancoLibros.py
    bookTabFrame:tk.Frame()
    #endregion

    #region Formulario de inserccion de Asignatura

    #region Frames Formulario Asignatura
    frameGradeDropdown:tk.Frame()
    frameIsbnData:tk.Frame()
    frameBookName:tk.Frame()
    frameFileImportText:tk.Frame()
    frameFileImport:tk.Frame()
    frameButtons:tk.Frame()

    #endregion

    #region fila - Dropdown curso y asignatura y botones de refresco

    gradeDropDown:ttk.Combobox()
    subjectDropDown:ttk.Combobox()
    gradeUpdateButton:tk.Button()
    #endregion

    #region fila - ISBN  
    bookIsbnLabel:tk.Label()
    bookIsbnImput:ttk.Entry()
    secondaryBookCheckBox:ttk.Checkbutton()
    bookDropdown:ttk.Combobox()


    #endregion

    #region fila - Nombre del libro y editorial  
    bookNameLabel:tk.Label()
    bookNameImput:ttk.Entry()
    bookPublisherLabel:tk.Label()
    bookPublisherImput:ttk.Entry()
    #endregion

    #region fila - Textos Importar imagen
    importIMGLabel:tk.Label()
    importRouteLabel:tk.Label()
    #endergion

    #region fila - botones e imagen
    imageImportButton:tk.Button()
    imageLabel:tk.Label()
    #endergion

    #region fila - Botones de accion 
    bookSendButton:tk.Button()
    bookResetButton:tk.Button()
    #endregion

    def clearGroupFormFields(selfScript):

        selfScript.bookIsbnImput.delete(first=0,last="end")
        selfScript.bookNameImput.delete(first=0,last="end")
        selfScript.bookPublisherImput.delete(first=0,last="end")

        selfScript.secondaryBookCheckBoxValue.set(False)
        selfScript.bookDropdown.pack_forget()

        selfScript.gradeDropDown.current(0)
        selfScript.subjectDropDown.current(0)
        selfScript.imageLabel.image = None

    def newBookForm(selfScript):

        updateMode = False
        selfScript.clearGroupFormFields()

        selfScript.bookIsbnImput.config(state="enabled")

    def preFillForm(selfScript,values):

        selfScript.clearGroupFormFields()


        updateMode = True

        print(selfScript)

        print(values)

        selfScript.bookIsbnImput.insert(0,values[0])
        selfScript.bookIsbnImput.config(state="disabled")
        print(selfScript.bookIsbnImput.get())

        selfScript.secondaryBookCheckBoxValue.set(values[4])
        selfScript.secondaryBookCheckBox.config(state="disabled")

        selfScript.bookDropdown.configure(state="disabled")

        selfScript.gradeDropDown.config(state="disabled")
        selfScript.subjectDropDown.config(state="disabled")
        selfScript.gradeUpdateButton.config(state="disabled")

        pass


    def __init__(self, parent, frame, parentFrame, _IBSN = None, *args, **kwargs):

        tk.Frame.__init__(self, parent, *args, **kwargs)


        gradeIDList:list = []
        gradeNameList:list = []

        subjectIDList:list = []
        subjectNameList:list = []   

        selectedFile = None
        filePathText = tk.StringVar()
        self.secondaryBookCheckBoxValue = tk.BooleanVar(value=False)


        def onSendButtonPressed():

            if requiredFieldsFilled() == False:
                errorwindow = parent.popError("¡Error!", "La asignatura y el ISBN son obligatorios")
                return

            if checkIfTheBooxExists(self.bookIsbnImput.get()) == True and self.secondaryBookCheckBoxValue.get() == False:
                errorwindow = parent.popError("¡Error!", "El ISBN esta repetido")
                return

            if checkIfTheBooxExists(self.bookIsbnImput.get()) == False and self.secondaryBookCheckBoxValue.get() == True:
                errorwindow = parent.popError("¡Error!", "El ISBN no corresponde con el de ningun libro", "Los cuadernos necesitan un libro principal del que depender")
                return

            insertsGroupDataOnDB()
            self.clearGroupFormFields()
        """
        def clearGroupFormFields():

            self.bookIsbnImput.delete(first=0,last="end")
            self.bookNameImput.delete(first=0,last="end")
            self.bookPublisherImput.delete(first=0,last="end")

            secondaryBookCheckBoxValue.set(False)
            self.bookDropdown.pack_forget()

            self.gradeDropDown.current(0)
            self.subjectDropDown.current(0)
            self.imageLabel.image = None
        """
        def requiredFieldsFilled():

            if  len(self.bookIsbnImput.get()) == 0 or self.subjectDropDown.current() == 0:

                return False

            return True

        def insertsGroupDataOnDB():

            cursor = parent.dbConnection.cursor()
            
            if self.secondaryBookCheckBoxValue.get() == True:
            
                cantidadCuadernos:int 

                cursor.execute("""SELECT COUNT(*) FROM "Libro"
                WHERE "Libro"."ISBNLibroPrincipal" LIKE %s""", (self.bookIsbnImput.get(),))

                cantidadCuadernos = cursor.fetchall()

                cursor.execute("""
                INSERT INTO "Libro" ("ISBN","codigoAsignatura","codigoCurso", "nombreLibro", "editorial", "ISBNLibroPrincipal", "portada" ) 
                VALUES (%s, %s, %s ,%s, %s, %s, %s)""",
                (str((self.cantidadCuadernos[0][0] + 1))+"_"+str(self.bookIsbnImput.get()), self.gradeAndSubjectIDsList[subjectDropDown.current() -1][1], self.gradeAndSubjectIDsList[self.subjectDropDown.current() -1][0], self.bookNameImput.get(), self.bookPublisherImput.get(),
                self.bookIsbnImput.get(), self.imageBin) 
                )
            else:


                cursor.execute("""
                INSERT INTO "Libro" ("ISBN","codigoAsignatura","codigoCurso", "nombreLibro", "editorial", "portada" ) 
                VALUES (%s, %s, %s ,%s, %s, %s)""",
                (self.bookIsbnImput.get(), self.gradeAndSubjectIDsList[self.subjectDropDown.current() -1][1], self.gradeAndSubjectIDsList[subjectDropDown.current() -1][0], self.bookNameImput.get(), self.bookPublisherImput.get(), self.imageBin)) 
                

            self.rawBookIMage
            parent.dbConnection.commit()
            
        def fillGradeLists():

            cursor = parent.dbConnection.cursor()
            cursor.execute("""SELECT "codigoCurso", "nombreCurso" FROM "Curso" """)
            resultadoConsulta = cursor.fetchall()

            gradeIDList.clear()
            gradeNameList.clear()

            gradeIDList.append("%")
            gradeNameList.append("== Seleccione el curso ==")

            for resultado in resultadoConsulta:
                gradeIDList.append(resultado[0])
                gradeNameList.append(resultado[1])
        
            self.gradeDropDown['values'] = gradeNameList
            self.gradeDropDown.current(0)

        def gradeSelected(eventObject):

            cursor = parent.dbConnection.cursor()

            resultadoConsultaNombres:list = []


            #cursor.execute("""SELECT "nombreAsignatura" FROM "Asignatura" WHERE "codigoCurso" LIKE (%s)""", (gradeIDList[gradeDropDown.current()],))

            cursor.execute("""SELECT "Asignatura"."codigoAsignatura", "Curso"."nombreCurso" || ' - ' || "nombreAsignatura" FROM "Asignatura" 
                            INNER JOIN "Curso" ON "Curso"."codigoCurso" = "Asignatura"."codigoCurso"
                                WHERE "Asignatura"."codigoCurso" LIKE (%s)""", (gradeIDList[self.gradeDropDown.current()],))


            resultadoConsultaNombres += cursor.fetchall()

            cursor.execute("""SELECT  "Asignatura"."codigoCurso", "Asignatura"."codigoAsignatura" FROM "Asignatura" 
                                WHERE "Asignatura"."codigoCurso" LIKE (%s)""", (gradeIDList[self.gradeDropDown.current()],))

            #resultadoConsultaIDs = (("Null"),)
            #resultadoConsultaIDs = (("Null"),)
            self.gradeAndSubjectIDsList:list = cursor.fetchall()

            subjectIDList.clear()
            subjectNameList.clear()

            subjectIDList.append("%")
            subjectNameList.append("== Seleccione la asignatura ==")

            index:int = 0

            for resultado in resultadoConsultaNombres:
                 
                index += 1

                subjectIDList.append(resultado[0])
                subjectNameList.append(resultado[1])



            self.subjectDropDown['values'] = subjectNameList
            self.subjectDropDown.current(0)



            pass

        def onCheckBoxChecked():

            if self.secondaryBookCheckBoxValue.get() == True:

                cursor = parent.dbConnection.cursor()

                cursor.execute("""SELECT "ISBN", "Curso"."nombreCurso" || ' ' || "nombreLibro" FROM "Libro"
                INNER JOIN "Curso" on "Curso"."codigoCurso" = "Libro"."codigoCurso"
                WHERE "ISBNLibroPrincipal" IS NULL""")

                self.isbnAndBookName = cursor.fetchall()
                index:int = 0

                bookNameList:list = []

                for book in self.isbnAndBookName:
                    bookNameList.append(self.isbnAndBookName[index][1])
                    index += 1
 
                self.bookDropdown['values'] = bookNameList
                self.bookDropdown.pack(side=tk.LEFT)

            else:

                self.bookDropdown.pack_forget()

        def onBookSelected(eventObject):


            self.bookIsbnImput.insert(0,self.isbnAndBookName[bookDropdown.current()][0])

        def checkIfTheBooxExists(_isbn:str):

            cursor = parent.dbConnection.cursor()
            cantidadLibros:list = []
            cursor.execute("""SELECT COUNT(*) FROM "Libro"
            WHERE "Libro"."ISBN" LIKE %s""", (_isbn,))

            cantidadLibros = cursor.fetchall()

            if cantidadLibros[0][0] > 0:

                return True
            else:
                return False

        def selectFile():

            filePath = filedialog.askopenfilename()

            if filePath:
                """
                with open(filePath, "r") as file:

                    #selectedFile = file.read()
                    filePathText.set(filePath)
                    img = Image.open(filePathText.get())
                    img = img.resize((100,100))

                    print(img)

                    selectedFile = ImageTk.PhotoImage(img)

                    print(selectedFile)

                    imageLabel.config(image=selectedFile)
                    imageLabel.image = selectedFile
                """

                image = open(filePath, "rb") 
                self.rawBookIMage = image.read()
                self.imageBin = psycopg2.Binary(self.rawBookIMage)

                #selectedFile = file.read()
                filePathText.set(filePath)
                img = Image.open(filePathText.get())
                img = img.resize((100,100))

                print(img)

                selectedFile = ImageTk.PhotoImage(img)

                print(selectedFile)

                self.imageLabel.config(image=selectedFile)
                self.imageLabel.image = selectedFile

                pass
            else:

                pass

            pass

        def showImage():

            outFile = None
            cursor = parent.dbConnection.cursor()
            cursor.execute("""SELECT "portada" FROM "Libro" WHERE portada IS NOT NULL """)

            binData = cursor.fetchall()[0][0]

            bytsImage = BytesIO(binData)
            finalFIle = Image.open(bytsImage)

            tkfile = ImageTk.PhotoImage(finalFIle)

            self.imageLabel.config(image=tkfile)
            self.imageLabel.image = tkfile


        #region Seleccion del frame padre de BancoLibros.py
        self.bookTabFrame = tk.Frame(parentFrame)
        self.bookTabFrame.pack()
        #endregion

        #region Formulario de inserccion de Asignatura

        #region Frames Formulario Asignatura
        self.frameGradeDropdown = tk.Frame(self.bookTabFrame)
        self.frameGradeDropdown.pack(fill=tk.X, pady=5) 

        self.frameIsbnData = tk.Frame(self.bookTabFrame)
        self.frameIsbnData.pack(fill=tk.X, pady=5)

        self.frameBookName = tk.Frame(self.bookTabFrame)
        self.frameBookName.pack(fill=tk.X, pady=5)

        self.frameFileImportText = tk.Frame(self.bookTabFrame)
        self.frameFileImportText.pack(fill=tk.X, pady=5)

        self.frameFileImport = tk.Frame(self.bookTabFrame)
        self.frameFileImport.pack(fill=tk.X, pady=5)

        self.frameButtons = tk.Frame(self.bookTabFrame)
        self.frameButtons.pack(fill=tk.X, pady=5)

        #endregion

        #region fila - Dropdown curso y asignatura y botones de refresco

        self.gradeDropDown = ttk.Combobox(self.frameGradeDropdown)
        self.gradeDropDown['state'] = "readonly"
        self.gradeDropDown.bind("<<ComboboxSelected>>",gradeSelected)
        self.gradeDropDown.pack(side=tk.LEFT)


        self.subjectDropDown = ttk.Combobox(self.frameGradeDropdown)
        self.subjectDropDown['state'] = "readonly"
        self.subjectDropDown.pack(side=tk.LEFT)

        self.gradeUpdateButton = tk.Button(self.frameGradeDropdown, text="Actualizar", command=fillGradeLists)
        self.gradeUpdateButton.pack(side=tk.LEFT)
        #endregion

        #region fila - ISBN  
        self.bookIsbnLabel = tk.Label(self.frameIsbnData, text="ISBN:")
        self.bookIsbnLabel.pack(side=tk.LEFT)

        self.bookIsbnImput = ttk.Entry(self.frameIsbnData)
        self.bookIsbnImput.pack(side=tk.LEFT)

        self.secondaryBookCheckBox = ttk.Checkbutton(self.frameIsbnData, text="¿Es un cuaderno?", variable=self.secondaryBookCheckBoxValue, onvalue=True, offvalue=False, command=onCheckBoxChecked)
        self.secondaryBookCheckBox.pack(side=tk.LEFT)

        self.bookDropdown = ttk.Combobox(self.frameIsbnData)
        self.bookDropdown['state'] = "readonly"
        self.bookDropdown.bind("<<ComboboxSelected>>",onBookSelected)

        #endregion

        #region fila - Nombre del libro y editorial  
        self.bookNameLabel = tk.Label(self.frameBookName, text="Nombre:")
        self.bookNameLabel.pack(side=tk.LEFT)

        self.bookNameImput = ttk.Entry(self.frameBookName)
        self.bookNameImput.pack(side=tk.LEFT)

        self.bookPublisherLabel = tk.Label(self.frameBookName, text="Editorial:")
        self.bookPublisherLabel.pack(side=tk.LEFT)

        self.bookPublisherImput = ttk.Entry(self.frameBookName)
        self.bookPublisherImput.pack(side=tk.LEFT)
        #endregion

        #region fila - Textos Importar imagen

        self.importIMGLabel = tk.Label(self.frameFileImportText, text="Portada:")
        self.importIMGLabel.pack(side=tk.LEFT)

        self.importRouteLabel = tk.Label(self.frameFileImportText, textvariable=filePathText)
        self.importRouteLabel.pack(side=tk.LEFT)

        #endergion

        #region fila - botones e imagen

        self.imageImportButton = tk.Button(self.frameFileImport, text="Importar", command=selectFile)
        self.imageImportButton.pack(side=tk.LEFT)

        self.imageLabel = tk.Label(self.frameFileImport, image=selectedFile)
        self.imageLabel.pack(side=tk.LEFT)

        #endergion

        #region fila - Botones de accion 


        self.bookSendButton = tk.Button(self.frameButtons, text="Enviar", command=onSendButtonPressed)
        self.bookSendButton.pack(side=tk.RIGHT)

        self.bookResetButton = tk.Button(self.frameButtons, text="Reiniciar", command=self.clearGroupFormFields)
        self.bookResetButton.pack(side=tk.RIGHT)
        #endregion
        
        #endregion

        fillGradeLists()
        gradeSelected(None)

        self.clearGroupFormFields()
        #showImage()

