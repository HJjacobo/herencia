#referenciar a las clases
from clases.alumnos import Alumno
from clases.profesores import Profesor
from clases.exalumnos import Exalumno
def main():
    #Aplicacion de herencia
    #crear objeto de las clases
    #al = Alumno()
    #llamada a los metodos 
    #al.leerDatospersonas()
    #al.leerDatosAlumno()
    #al.mostrarDatospersonas()
    #al.mostrarDatosAlumno()
    #prof = Profesor()
    #prof.leerDatosProfesor()
    #prof.mostrarDatosProfesor()
    #Aplicacion de herencia multiple
    #Crear objeto de la clase Exalumno
    exa = Exalumno() 
    exa.leerDatospersonas() 
    exa.leerDatosAlumno() 
    exa.leerDatosProfesor() 
    exa.leerDatosExalumno() 
    print("********************") 
    exa.mostrarDatosperonas()
    exa.mostrarDatosAlumno() 
    exa.mostrarDatosProfesor() 
    exa.mostrarDatosExalumno()
        

if __name__ == "__main__":
        main()