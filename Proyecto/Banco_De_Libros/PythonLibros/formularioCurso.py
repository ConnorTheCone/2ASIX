import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import psycopg2

import dbUtils

class gradeInsertForm(tk.Frame):

    textVariable:tk.StringVar()
    

    def __init__(self, parent, frame, *args, **kwargs):


        checkBoxValue = tk.BooleanVar()

        def onSendButtonPressed():

            if requiredFieldsFilled() == False:
                errorwindow = parent.popError("¡Error!", "El campo del ID es obligatorio")
                return

            insertGradeInDB()
            clearGradeFormFields()

        def clearGradeFormFields():

            gradeIdInput.delete(first=0,last="end")
            gradeNameInput.delete(first=0,last="end")

            checkBoxValue.set(True)
            gradeNameInput.config(state="disabled")
            
        def requiredFieldsFilled():

            if  len(gradeIdInput.get()) == 0:

                return False

            return True

        def onSameIdNameChecked():

            if checkBoxValue.get() == True:

                gradeNameInput.config(state="disabled")
            else:

                gradeNameInput.config(state="enabled")

        def insertGradeInDB():

            cursor = parent.dbConnection.cursor()

            if checkBoxValue.get() == True:


                dbUtils.dbUtils().insertGrade(gradeIdInput.get(), gradeIdInput.get())


            else:
                
                dbUtils.dbUtils().insertGrade(gradeIdInput.get(), gradeNameInput.get())


            parent.dbConnection.commit()


        tk.Frame.__init__(self, parent, *args, **kwargs)

        #frameMain = tk.Frame(parent.tab2Frame)
        #frameMain.pack()

        gradeTabFrame = tk.Frame(parent.gradeFormTabFrame)
        gradeTabFrame.pack()


        #region Formulario de inserccion de Curso

        #region Frames Formulario Curso
        frameGradeData = tk.Frame(gradeTabFrame)
        frameGradeData.pack(fill=tk.X, pady=5) 

        frameButtons = tk.Frame(gradeTabFrame)
        frameButtons.pack(fill=tk.X, pady=5)
        #endregion

        #region fila - ID y nombre 
        gradeIDLabel = tk.Label(frameGradeData, text="ID del curso:")
        gradeIDLabel.pack(side=tk.LEFT)

        gradeIdInput = ttk.Entry(frameGradeData)
        gradeIdInput.pack(side=tk.LEFT)

        gradeNameLabel = tk.Label(frameGradeData, text="Nombre del curso:")
        gradeNameLabel.pack(side=tk.LEFT)

        gradeNameInput = ttk.Entry(frameGradeData)
        gradeNameInput.pack(side=tk.LEFT)

        sameIdNameCheckbox = ttk.Checkbutton(frameGradeData, text="¿Mismo ID y nombre?", variable=checkBoxValue, onvalue=True, offvalue=False, command=onSameIdNameChecked)
        sameIdNameCheckbox.pack(side=tk.LEFT)

        #endregion

        #region fila - Botones de accion 
        studentSendButton = tk.Button(frameButtons, text="Enviar", command=onSendButtonPressed)
        studentSendButton.pack(side=tk.LEFT)

        studentResetButton = tk.Button(frameButtons, text="Reiniciar", command=clearGradeFormFields)
        studentResetButton.pack(side=tk.LEFT)
        #endregion
        
        #endregion

        clearGradeFormFields()


