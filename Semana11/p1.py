

def main():
    
    notasAula=[]
    for i in range(3):
        notasAlumno=[]
        for j in range(3):
            nota=int(input("Ingrese nota:"))
            notasAlumno.append(nota)
        notasAula.append(notasAlumno)
    
    suma=0
    conta=0
    for i in range(len(notasAula)):
        for j in range(len(notasAula[i])):
           suma=suma+notasAula[i][j]
           conta=conta+1
           
    print("el promedio es",suma/conta)      
            

main()










