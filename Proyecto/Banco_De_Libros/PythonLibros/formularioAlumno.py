import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import psycopg2

import dbUtils

class studentInsertForm(tk.Frame):

    textVariable:tk.StringVar()

    gradeAndGroupData:list = []
    gradeAndGroupNames:list = []


    def __init__(self, parent, frame, *args, **kwargs):




        def onSendButtonPressed():

            if requiredFieldsFilled() == False:
                errorwindow = parent.popError("¡Error!", "Los campos Nia, nombre, apellidos y el curso/grupo son requeridos")

                return

            insertstudentDataOnDB()
            clearstudentFormFields()

        def clearstudentFormFields():

            studentNiaInput.delete(first=0,last="end")
            studentNameInput.delete(first=0,last="end")
            
            studentSuername1Input.delete(first=0,last="end")
            studentSuername2Input.delete(first=0,last="end")

            studentPhone1Input.delete(first=0,last="end")
            studentPhone2Input.delete(first=0,last="end")
            studentPhone3Input.delete(first=0,last="end")
            #studentPostalInput.delete(first=0,last="end")
            studentMail1Input.delete(first=0,last="end")
            studentMail2Input.delete(first=0,last="end")
 
        def requiredFieldsFilled():

            if  len(studentNiaInput.get()) == 0 or len(studentNameInput.get()) == 0 or len(studentSuername1Input.get()) == 0 or len(studentSuername2Input.get()) == 0 or gradeAndGroupDropDown.current() == 0:

                return False

            return True

        def insertstudentDataOnDB():

            #cursor = parent.dbConnection.cursor()
            #cursor.execute("""
            #INSERT INTO "Alumno" ("NIA", "nombre", "primerApellido", "segundoApellido", "telefono1", "telefono2", "telefono3", "email1", "email2", "codigoCurso", "codigoGrupo") 
            #VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
            #(studentNiaInput.get(), studentNameInput.get(), studentSuername1Input.get(), studentSuername2Input.get(), studentPhone1Input.get(), 
            #studentPhone2Input.get(), studentPhone3Input.get(), studentMail1Input.get(), studentMail2Input.get(), self.gradeAndGroupData[gradeAndGroupDropDown.current() - 1][0], self.gradeAndGroupData[gradeAndGroupDropDown.current() - 1][1]) 
            #)
            dbUtils.dbUtils().insertStudent(studentNiaInput.get(), studentNameInput.get(), studentSuername1Input.get(), studentSuername2Input.get(), studentPhone1Input.get(), 
            studentPhone2Input.get(), studentPhone3Input.get(), studentMail1Input.get(), studentMail2Input.get(), self.gradeAndGroupData[gradeAndGroupDropDown.current() - 1][0], self.gradeAndGroupData[gradeAndGroupDropDown.current() - 1][1])
            #parent.dbConnection.commit()
            pass

        def getGradeAndGroup():
        
            #cursor = parent.dbConnection.cursor()

            #cursor.execute("""
            #SELECT "Grupo"."codigoCurso","Grupo"."codigoGrupo","Curso"."nombreCurso" || '-' || "Grupo"."nombreGrupo" FROM "Grupo"
            #INNER JOIN "Curso" ON "Curso"."codigoCurso" = "Grupo"."codigoCurso" """)

            #self.gradeAndGroupData = cursor.fetchall()
            
            self.gradeAndGroupData = dbUtils.dbUtils().getGroupAndGrade()
            self.gradeAndGroupNames.clear()
            self.gradeAndGroupNames.append("== Seleccione el grupo ==")

            for item in self.gradeAndGroupData:


                self.gradeAndGroupNames.append(item[2] + "-" + item[3])

            gradeAndGroupDropDown['values'] = self.gradeAndGroupNames
            gradeAndGroupDropDown.current(0) #TODO Arreglar




        tk.Frame.__init__(self, parent, *args, **kwargs)

        #frameMain = tk.Frame(parent.tab2Frame)
        #frameMain.pack()

        studentFromFrame = tk.Frame(parent.studentManagementTabFrame)
        studentFromFrame.pack()

        #studentCreationTabs.add(xmlImportTab, text="XML")

        #region Formulario de inserccion de Alumno

        #region Frames Formulario Alumno

        

        frameNIA = tk.Frame(studentFromFrame)
        frameNIA.pack(fill=tk.X, pady=5) 

        frameNames = tk.Frame(studentFromFrame)
        frameNames.pack(fill=tk.X, pady=5)

        framePhones = tk.Frame(studentFromFrame)
        framePhones.pack(fill=tk.X, pady=5)

        frameMails = tk.Frame(studentFromFrame)
        frameMails.pack(fill=tk.X, pady=5)

        #framePostal = tk.Frame(studentFromFrame)
        #framePostal.pack(fill=tk.X, pady=5)

        frameButtons = tk.Frame(studentFromFrame)
        frameButtons.pack(fill=tk.X, pady=5)
        #endregion

        #region fila - NIA y nombre 
        studentNiaLabel = tk.Label(frameNIA, text="NIA:")
        studentNiaLabel.pack(side=tk.LEFT)

        studentNiaInput = ttk.Entry(frameNIA)
        studentNiaInput.pack(side=tk.LEFT)

        studentNameLabel = tk.Label(frameNIA, text="Nombre:")
        studentNameLabel.pack(side=tk.LEFT)

        studentNameInput = ttk.Entry(frameNIA)
        studentNameInput.pack(side=tk.LEFT)

        studentGradeLabel = tk.Label(frameNIA, text="Curso:")
        studentGradeLabel.pack(side=tk.LEFT)

        gradeAndGroupDropDown = ttk.Combobox(frameNIA)
        gradeAndGroupDropDown['state'] = "readonly"
        #gradeAndGroupDropDown.bind("<<ComboboxSelected>>",gradeSelected)
        gradeAndGroupDropDown.pack(side=tk.LEFT)

        gradeUpdateButton = tk.Button(frameNIA, text="Actualizar", command=getGradeAndGroup)
        gradeUpdateButton.pack(side=tk.LEFT)


        #endregion

       #region fila - Nombre


        studentSuername1Label = tk.Label(frameNames, text="Primer apellido")
        studentSuername1Label.pack(side=tk.LEFT)

        studentSuername1Input = ttk.Entry(frameNames)
        studentSuername1Input.pack(side=tk.LEFT)

        studentSuername2Label = tk.Label(frameNames, text="Segundo apellido")
        studentSuername2Label.pack(side=tk.LEFT)

        studentSuername2Input = ttk.Entry(frameNames)
        studentSuername2Input.pack(side=tk.LEFT)



        #endregion

        #region fila - Telefono
        studentPhone1Label = tk.Label(framePhones, text="Telefono 1")
        studentPhone1Label.pack(side=tk.LEFT)

        studentPhone1Input = ttk.Entry(framePhones)
        studentPhone1Input.pack(side=tk.LEFT)

        studentPhone2Label = tk.Label(framePhones, text="Telefono 2")
        studentPhone2Label.pack(side=tk.LEFT)

        studentPhone2Input = ttk.Entry(framePhones)
        studentPhone2Input.pack(side=tk.LEFT)

        studentPhone3Label = tk.Label(framePhones, text="Telefono 3")
        studentPhone3Label.pack(side=tk.LEFT)

        studentPhone3Input = ttk.Entry(framePhones)
        studentPhone3Input.pack(side=tk.LEFT)

        #endregion

        #region fila - Email
        studentMail1Label = tk.Label(frameMails, text="Mail 1")
        studentMail1Label.pack(side=tk.LEFT)

        studentMail1Input = ttk.Entry(frameMails)
        studentMail1Input.pack(side=tk.LEFT)

        studentMail2Label = tk.Label(frameMails, text="Mail 2")
        studentMail2Label.pack(side=tk.LEFT)

        studentMail2Input = ttk.Entry(frameMails)
        studentMail2Input.pack(side=tk.LEFT)       

        #endregion

        #region fila - Direccion postal
        #studentPostalLabel = tk.Label(framePostal, text="Direccion")
        #studentPostalLabel.pack(side=tk.LEFT)

        #studentPostalInput = ttk.Entry(framePostal)
        #studentPostalInput.pack(side=tk.LEFT)
        #endregion

        #region fila - Botones de accion 
        studentSendButton = tk.Button(frameButtons, text="Enviar", command=onSendButtonPressed)
        studentSendButton.pack(side=tk.LEFT)

        studentResetButton = tk.Button(frameButtons, text="Reiniciar", command=clearstudentFormFields)
        studentResetButton.pack(side=tk.LEFT)
        #endregion
        
        #endregion

        getGradeAndGroup()



