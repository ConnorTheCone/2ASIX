import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import psycopg2


class groupInsertForm(tk.Frame):

    textVariable:tk.StringVar()


    def __init__(self, parent, frame, *args, **kwargs):

        checkBoxValue = tk.BooleanVar()

        gradeIDList:list = []
        gradeNameList:list = []


        def onSendButtonPressed():

            if requiredFieldsFilled() == False:
                errorwindow = parent.popError("¡Error!", "Debe de seleccionar un Curso y introducir un ID")
                return

            insertsGroupDataOnDB()
            clearGroupFormFields()

        def clearGroupFormFields():

            groupIdImput.delete(first=0,last="end")
            groupNameImput.delete(first=0,last="end")

            checkBoxValue.set(True)
            groupNameImput.config(state="disabled")
            gradeDropDown.current(0)

            
        def requiredFieldsFilled():

            if  len(groupIdImput.get()) == 0 or gradeDropDown.current() == 0:

                return False

            return True

        def onSameIdNameChecked():

            if checkBoxValue.get() == True:

                groupNameImput.config(state="disabled")
            else:

                groupNameImput.config(state="enabled")

        def insertsGroupDataOnDB():

            cursor = parent.dbConnection.cursor()

            if checkBoxValue.get() == True:

                cursor.execute("""
                INSERT INTO "Grupo" ("codigoGrupo","codigoCurso", "nombreGrupo") 
                VALUES (%s, %s, %s)""",
                (groupIdImput.get(), gradeIDList[gradeDropDown.current()], groupIdImput.get()) 
                )
            else:

                cursor.execute("""
                INSERT INTO "Grupo" ("codigoGrupo","codigoCurso", "nombreGrupo") 
                VALUES (%s, %s, %s)""",
                (groupIdImput.get(), gradeIDList[gradeDropDown.current()], groupNameImput.get()) 
                )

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
        
            gradeDropDown['values'] = gradeNameList
            gradeDropDown.current(0)

        tk.Frame.__init__(self, parent, *args, **kwargs)

        groupTabFrame = tk.Frame(parent.groupFormTabFrame)
        groupTabFrame.pack()


        #region Formulario de inserccion de Grupo

        #region Frames Formulario Grupo
        frameGradeDropdown = tk.Frame(groupTabFrame)
        frameGradeDropdown.pack(fill=tk.X, pady=5) 

        frameGroupData = tk.Frame(groupTabFrame)
        frameGroupData.pack(fill=tk.X, pady=5) 

        frameButtons = tk.Frame(groupTabFrame)
        frameButtons.pack(fill=tk.X, pady=5)
        #endregion

        #region fila - Dropdown - Y boton

        gradeDropDown = ttk.Combobox(frameGradeDropdown)
        fillGradeLists()
        gradeDropDown['state'] = "readonly"
        gradeDropDown.pack(side=tk.LEFT)

        gradeUpdateButton = tk.Button(frameGradeDropdown, text="Actualizar", command=fillGradeLists)
        gradeUpdateButton.pack(side=tk.LEFT)

        #endregion


        #region fila - NIA y nombre 
        groupIdLabel = tk.Label(frameGroupData, text="ID del grupo:")
        groupIdLabel.pack(side=tk.LEFT)

        groupIdImput = ttk.Entry(frameGroupData)
        groupIdImput.pack(side=tk.LEFT)

        groupNameLabel = tk.Label(frameGroupData, text="Nombre del grupo:")
        groupNameLabel.pack(side=tk.LEFT)

        groupNameImput = ttk.Entry(frameGroupData)
        groupNameImput.pack(side=tk.LEFT)

        sameIdNameCheckbox = ttk.Checkbutton(frameGroupData, text="¿Mismo ID y nombre?", variable=checkBoxValue, onvalue=True, offvalue=False, command=onSameIdNameChecked)
        sameIdNameCheckbox.pack(side=tk.LEFT)

        #endregion

        #region fila - Botones de accion 
        studentSendButton = tk.Button(frameButtons, text="Enviar", command=onSendButtonPressed)
        studentSendButton.pack(side=tk.LEFT)

        studentResetButton = tk.Button(frameButtons, text="Reiniciar", command=clearGroupFormFields)
        studentResetButton.pack(side=tk.LEFT)
        #endregion
        
        #endregion

        clearGroupFormFields()