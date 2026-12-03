import psycopg2
import tkinter as tk


class dbUtils:

    dbConnection:psycopg2.connect()
    instance = None

    def tryConnectDB(self):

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

        pass

    def setDbConnection(self):

        self.dbConnection = self.tryConnectDB()
        pass

    def getDbConnection(self):

        return self.dbConnection

    def getGrade(self):
        """
        Devuelve [0]codigoCurso, [1]nombreCurso
        sin parametros
        """
        cursor = self.dbConnection.cursor()
        cursor.execute("""SELECT "codigoCurso", "nombreCurso" FROM "Curso" """)
        return cursor.fetchall()

    def getGroupsOfGrade(self, gradeID:str = "%"):
        """
        Devuelve [0]codigoCurso, [1]nombreGrupo, [2]codigoGrupo de un curso
        si no se especifica devuelve todos
        """
        
        cursor = self.dbConnection.cursor()
        cursor.execute("""SELECT "codigoCurso", "nombreGrupo", "codigoGrupo" FROM "Grupo" WHERE "codigoCurso" LIKE %s """,(gradeID))
        return cursor.fetchall()

    def getSubjectsOfGrade(self, gradeID:str = "%"):
        """
        Devuelve [0]codigoAsingatura, [1]codigoCurso, [2]nombreAsignatura, [3]esOptativa
        de un curso, si no se especifica devuelve todos
        """

        cursor = self.dbConnection.cursor()
        cursor.execute("""SELECT "codigoAsignatura", "codigoCurso", "nombreAsignatura", "esOptativa" FROM "Asignatura" WHERE "codigoCurso" LIKE %s """,(gradeID))
        return cursor.fetchall()

    def getSecondaryBooks(self, ISBN:str):
        """
        Devuelve un solo valor [0] con la cantidad de cuadernos de un libro
        """

        cursor = self.dbConnection.cursor()
        cursor.execute("""SELECT COUNT(*) FROM "Libro" WHERE "Libro"."ISBN" LIKE %s""", (ISBN,))        
        return cursor.fetchall()

    def getGroupAndGrade(self):
        """
        Devuelve una lista de [0]codigoCurso,[1]codigoGrupo,[2]nombreCurso,[3]nombreGrupo 
        """

        cursor = self.dbConnection.cursor()
        cursor.execute("""SELECT "Grupo"."codigoCurso","Grupo"."codigoGrupo","Curso"."nombreCurso", "Grupo"."nombreGrupo" FROM "Grupo"
            INNER JOIN "Curso" ON "Curso"."codigoCurso" = "Grupo"."codigoCurso" """)        
        return cursor.fetchall()

    def insertStudent(self, nia:str, nombre:str, apellido1:str, apellido2:str, tlf1:str, tlf2:str, tlf3:str, email1:str, email2:str, codigoCurso:str, codigoGrupo:str):

        cursor = self.dbConnection.cursor()
        cursor.execute("""
        INSERT INTO "Alumno" ("NIA", "nombre", "primerApellido", "segundoApellido", "telefono1", "telefono2", "telefono3", "email1", "email2", "codigoCurso", "codigoGrupo") 
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
        (nia, nombre, apellido1, apellido2, tlf1, tlf2, tlf3, email1, email2, codigoCurso, codigoGrupo) 
        )

        self.dbConnection.commit()

    def insertGrade(self, codigoCurso:str, nombreCurso:str):
        
        cursor = self.dbConnection.cursor()
        cursor.execute("""
        INSERT INTO "Curso" ("codigoCurso", "nombreCurso") 
         VALUES (%s, %s)""",
        codigoCurso, nombreCurso) 
        
        self.dbConnection.commit()

    def insertSubject(self, codigoAsignatura, codigoCurso, nombreAsignatura, esOptativa):

        cursor = self.dbConnection.cursor()

        cursor.execute("""
        INSERT INTO "Asignatura" ("codigoAsignatura","codigoCurso", "nombreAsignatura", "esOptativa") 
        VALUES (%s, %s, %s, %s)""",
        (codigoAsignatura, codigoCurso, nombreAsignatura, esOptativa) 
        )

        self.dbConnection.commit()


    #TODO actualizar datos alumno

    def __new__(cls):

        if cls.instance is None:

            cls.instance = super().__new__(cls)
            cls.instance.initialized = False
        return cls.instance

    def __init__(self):

        if not self.initialized:
            self.initialized = True

        pass
        

#    def __init__(self, parent,frame, *args, **kwargs):
#
#        tk.Frame.__init__(self, parent, *args, **kwargs)
        

