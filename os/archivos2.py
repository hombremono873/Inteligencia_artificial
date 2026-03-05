import os
def ver_opciones():
    print("Opcion 1: crear_carpeta ")
    print("Ocion  2: crear carpeta anidada ")
    print("Opcion 3: Abrir archivo para leer ")
    print("Opcion 4: Abrir archivo para escribir ")
    print("Opcion 5: Abrir archivo para actualizar ")
    print("Opcion 6: Apertura multiple archivos ")
    opcion = int(input("Digite su opción "))
    return opcion
def crear_carpeta1(name_dir):
    if not os.path.exists(name_dir):
           os.makedirs(name_dir)
    else:
        print("La carpeta ya existe")
    
    
def crear_carpeta1(name_dir):
    os.makedirs(name_dir, exist_ok=True) 
    
def crear_carpeta_anidada(name_dir):
     os.makedirs(name_dir)     
def escribir_texto(name_file):
    with open(name_file, "w") as f:
        texto =input("digite su texto ") + "\n"  
        f.write(texto) 
        f.close()   
def reescribir_texto(name_file):
    texto = input("Digite texto nuevo") + "\n"
    with open("prueba/test.txt", "a") as f:
        f.write(texto)
def apertura_multiple_archivos(list_archivos):
    for name_file in list_archivos:
        with open(name_file, "w") as f:
            f.write(name_file)
                       
def main():
    opcion = ver_opciones()
    if opcion == 1 :
        name_dir = input(f"Digite el nombre de la carpeta ")
        crear_carpeta1(name_dir)  
    if opcion == 2:
        name_dir = input(f"Digite el nombre de la carpeta ") 
        crear_carpeta_anidada(name_dir)
    if opcion == 3:
        open("prueba/test.txt", "w").close()    
    if opcion == 4:
       name_file = input("Digite nombre del archivo a procesar ") 
       escribir_texto(name_file) 
    if opcion == 5:
       name_file = input("Digite nombre del archivo ") 
       reescribir_texto(name_file)
    if opcion == 6:
       lista_archivos = ["a.txt","b.txt","c.txt"]  
       apertura_multiple_archivos(lista_archivos)  
       
if __name__ == "__main__":
    main()   