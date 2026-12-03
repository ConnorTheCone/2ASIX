import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import psycopg2

import dbUtils

class subjectInsertForm(tk.Frame):

    textVariable:tk.StringVar()


    def __init__(self, parent, frame, *args, **kwargs):

        sameIdNameCheckBoxValue = tk.BooleanVar()
        optionalSubjectCheckBoxValue = tk.BooleanVar()


        gradeIDList:list = []
        gradeNameList:list = []


        def onSendButtonPressed():

            if requiredFieldsFilled() == False:
                errorwindow = parent.popError("¡Error!", "Todos los campos son obligatorios")
                return

            insertSubjectOnDB()
            clearGroupFormFields()

        def clearGroupFormFields():

            subjectIdImput.delete(first=0,last="end")
            subjectNameImput.delete(first=0,last="end")

            sameIdNameCheckBoxValue.set(False)
            optionalSubjectCheckBoxValue.set(False)
            subjectNameImput.config(state="enabled")
            gradeDropDown.current(0)
          
        def requiredFieldsFilled():

            if  len(subjectIdImput.get()) == 0 or gradeDropDown.current() == 0:

                return False

            return True

        def onSameIdNameChecked():

            if sameIdNameCheckBoxValue.get() == True:

                subjectNameImput.config(state="disabled")
            else:

                subjectNameImput.config(state="enabled")

        #TODO eliminar
        def insertSubjectOnDB():


            if sameIdNameCheckBoxValue.get() == True:

                dbUtils.dbUtils().insertSubject(subjectIdImput.get(), gradeIDList[gradeDropDown.current()], subjectIdImput.get(), optionalSubjectCheckBoxValue.get())
            else:
                dbUtils.dbUtils().insertSubject(subjectIdImput.get(), gradeIDList[gradeDropDown.current()], subjectNameImput.get(), optionalSubjectCheckBoxValue.get())



        def fillGradeLists():

            #cursor = parent.dbConnection.cursor()
            #cursor.execute("""SELECT "codigoCurso", "nombreCurso" FROM "Curso" """)
            resultadoConsulta = dbUtils.dbUtils().getGrade()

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

        #frameMain = tk.Frame(parent.tab2Frame)
        #frameMain.pack()

        subjectTabFrame = tk.Frame(parent.subjectFormTabFrame)
        subjectTabFrame.pack()


        #region Formulario de inserccion de Asignatura

        #region Frames Formulario Asignatura
        frameGradeDropdown = tk.Frame(subjectTabFrame)
        frameGradeDropdown.pack(fill=tk.X, pady=5) 

        frameSubjectData = tk.Frame(subjectTabFrame)
        frameSubjectData.pack(fill=tk.X, pady=5)

        frameOptionalSubject = tk.Frame(subjectTabFrame)
        frameOptionalSubject.pack(fill=tk.X, pady=5) 

        frameButtons = tk.Frame(subjectTabFrame)
        frameButtons.pack(fill=tk.X, pady=5)
        #endregion

        #region fila - Dropdown - Y boton

        gradeDropDown = ttk.Combobox(frameGradeDropdown)
        fillGradeLists()
        gradeDropDown['state'] = "readonly"
        gradeDropDown.pack(side=tk.LEFT)

        updateGradeButton = tk.Button(frameGradeDropdown, text="Actualizar", command=fillGradeLists)
        updateGradeButton.pack(side=tk.LEFT)

        #endregion


        #region fila - NIA y nombre 
        subjectIdLabel = tk.Label(frameSubjectData, text="ID de la asignatura:")
        subjectIdLabel.pack(side=tk.LEFT)

        subjectIdImput = ttk.Entry(frameSubjectData)
        subjectIdImput.pack(side=tk.LEFT)

        subjectNameLabel = tk.Label(frameSubjectData, text="Nombre de la asignatura:")
        subjectNameLabel.pack(side=tk.LEFT)

        subjectNameImput = ttk.Entry(frameSubjectData)
        subjectNameImput.pack(side=tk.LEFT)

        sameIdNameCheckbox = ttk.Checkbutton(frameSubjectData, text="¿Mismo ID y nombre?", variable=sameIdNameCheckBoxValue, onvalue=True, offvalue=False, command=onSameIdNameChecked)
        sameIdNameCheckbox.pack(side=tk.LEFT)
        #endregion

        #region fila - Checkbox optativa 
        optionalSubjectCheckbox = ttk.Checkbutton(frameOptionalSubject, text="¿Optativa?", variable=optionalSubjectCheckBoxValue, onvalue=True, offvalue=False)
        optionalSubjectCheckbox.pack(side=tk.LEFT)
        #endregion        

        #region fila - Botones de accion 
        studentSendButton = tk.Button(frameButtons, text="Enviar", command=onSendButtonPressed)
        studentSendButton.pack(side=tk.LEFT)

        studentResetButton = tk.Button(frameButtons, text="Reiniciar", command=clearGroupFormFields)
        studentResetButton.pack(side=tk.LEFT)
        #endregion
        
        #endregion

        clearGroupFormFields()