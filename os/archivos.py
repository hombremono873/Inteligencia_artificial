import os
donde_estoy = os.getcwd()
print(donde_estoy)
print(os.listdir())
print(os.listdir(os.getcwd()))

print("\n listado del directorio actual")
for name in os.listdir():
    print(name)
    
if os.path.exists("archivos.py") :
    print("L0 encontré")   
if os.path.exists("venv"):
    print("La carpeta venv existe")  
if os.path.exists("texto.txt"):
   texto = open("texto.txt")
   print(texto)
   
   