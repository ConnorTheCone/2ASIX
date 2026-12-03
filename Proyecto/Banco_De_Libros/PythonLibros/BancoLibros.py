import tkinter as tk
from tkinter import ttk
import psycopg2

import formularioAlumno
import formularioCurso
import formularioGrupo
import formularioAsignatura
import formularioLibro
import gestionLibrosMain

import dbUtils

class MainApp(tk.Frame):

    studentManagementTabFrame:tk.Frame()

    gradeFormTabFrame:tk.Frame()
    groupFormTabFrame:tk.Frame()
    subjectFormTabFrame:tk.Frame()
    bookManagementTabFrame:tk.Frame()

    dbConnection:psycopg2.connect()

    def popError(*args, inputTittle:str = "!Error!", inputMessage:str = "Algo no ha ido bien.", inputDetail:str = "Revise todas las opciones"):

        if len(args) == 1:

            return tk.messagebox.showerror(title=inputTittle, message=inputMessage, detail=inputDetail)

        if len(args) < 4:

            return tk.messagebox.showerror(title=args[1], message=args[2], detail="")

        return tk.messagebox.showerror(title=args[1], message=args[2], detail=args[3])

    

    def __init__(self, parent, *args, **kwargs):

        tk.Frame.__init__(self, parent, *args, **kwargs)

        #self.parent = parent



        jobIdList:list = []
        jobNameList:list = []

        employeeList:list = ["== Seleccionar empleado =="]

        def connectDB():

            try: 
                return psycopg2.connect(
                    database="ProyectoBancoLibros2",
                    user="postgres",
                    password="postgres",
                    host="192.168.1.128",
                    port="5432",
                )
            except:
                return False
            
            """
            try: 
                return psycopg2.connect(
                    database="ProyectoBancoLibros2",
                    user="postgres",
                    password="postgres",
                    host="10.113.52.247",
                    port="5432",
                )
            except:
                return False
            """


        def jobSelected(eventObject):
            resultadoConsulta:list = ["== Seleccionar empleado =="]
            cursor.execute("SELECT nom || cognoms FROM empleats WHERE id_treball LIKE (%s)", (jobIdList[jobDropDown.current()],))


            resultadoConsulta += cursor.fetchall()


            employeeDropDown['values'] = resultadoConsulta

            employeeDropDown.current(0)

        def fillJobLists():

            cursor.execute("SELECT id_treball, nom_treball FROM treballs")
            resultadoConsulta = cursor.fetchall()

            jobIdList.append("%")
            jobNameList.append("== Seleccione el trabajo ==")

            for resultado in resultadoConsulta:
                jobIdList.append(resultado[0])
                jobNameList.append(resultado[1])

        #sself.dbUtils = dbUtils.dbUtils(self, parent, *args, **kwargs)

        #self.dbConnection = connectDB()
        #self.dbUtils.setDbConnection()
        dbUtils.dbUtils().setDbConnection()
        self.dbConnection = dbUtils.dbUtils().getDbConnection()

        cursor = self.dbConnection.cursor()

        #fillJobLists()

        #cursor.execute("SELECT id_treball FROM treballs")

        #idTrabajo = cursor.fetchall()

        style = ttk.Style()

        style.configure("Custom.TNotebook", tabposition="wn")

        mainTabs = ttk.Notebook(root, style="Custom.TNotebook")

        mainTabs.pack(expand=True,fill="both")

        rentManagementTabFrame = tk.Frame(mainTabs,width=1000, height=500)
        self.studentManagementTabFrame = tk.Frame(mainTabs,width=1000, height=500)
        self.bookManagementTabFrame = tk.Frame(mainTabs,width=1000, height=500)
        gradeManagementTabFrame = tk.Frame(mainTabs,width=1000, height=500)



        rentManagementTabFrame.pack()
        self.studentManagementTabFrame.pack()
        self.bookManagementTabFrame.pack()

        mainTabs.add(rentManagementTabFrame, text="Gestion Prestamos")
        mainTabs.add(self.studentManagementTabFrame, text="Gestion Alumnos")
        mainTabs.add(self.bookManagementTabFrame, text="Gestion de Libros")
        mainTabs.add(gradeManagementTabFrame, text="Gestion de Cursos")

        workerSelectionFrame = tk.Frame(rentManagementTabFrame)
        workerSelectionFrame.pack()


        #region Pestañas secundarias para la gestion de cursos
        gradeManagementTabs = ttk.Notebook(gradeManagementTabFrame)
        gradeManagementTabs.pack(expand=True,fill="both")

        self.gradeFormTabFrame = tk.Frame(gradeManagementTabFrame,width=1000, height=500 )
        self.groupFormTabFrame = tk.Frame(gradeManagementTabFrame,width=1000, height=500 )
        self.subjectFormTabFrame = tk.Frame(gradeManagementTabFrame,width=1000, height=500 )



        gradeManagementTabs.add(self.gradeFormTabFrame, text="Creacion de curso")
        gradeManagementTabs.add(self.groupFormTabFrame, text="Creacion de grupo")
        gradeManagementTabs.add(self.subjectFormTabFrame, text="Creacion de Asignaturas")
        #endregion


        #Antiguo selector de empleado, obsoleto por ahora

        #jobDropDown = ttk.Combobox(workerSelectionFrame)
        #jobDropDown['values'] = jobNameList
        #jobDropDown['state'] = "readonly"
        #jobDropDown.current(0)

        #jobDropDown.bind("<<ComboboxSelected>>",jobSelected)

        #employeeDropDown = ttk.Combobox(workerSelectionFrame)
        #employeeDropDown['values'] = employeeList
        #employeeDropDown['state'] = "readonly"
        #employeeDropDown.current(0)

        #jobSelected(None)


        self.studentForm = formularioAlumno.studentInsertForm(self, parent, *args, **kwargs)
        self.studentForm.pack()

        self.gradeForm = formularioCurso.gradeInsertForm(self, parent, *args, **kwargs)
        self.gradeForm.pack()

        self.groupForm = formularioGrupo.groupInsertForm(self, parent, *args, **kwargs)
        self.groupForm.pack()

        self.subjectForm = formularioAsignatura.subjectInsertForm(self, parent, *args, **kwargs)
        self.subjectForm.pack()

        self.bookManagement = gestionLibrosMain.bookManagementMain(self, parent, *args, **kwargs)
        self.bookManagement.pack()

        #self.bookForm = formularioLibro.bookInsertForm(self, parent, *args, **kwargs)
        #self.bookForm.pack()

        #jobDropDown.grid(column=0,row=0)
        #employeeDropDown.grid(column=1,row=0)

        #otherWindow = tk.Tk()
        #canvas = tk.Canvas(otherWindow, height=500, width=500)
        #canvas.pack()

   
 
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry('1500x1000')

    MainApp(root).pack()
    root.mainloop()

