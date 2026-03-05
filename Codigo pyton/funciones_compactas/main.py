def get_temperaturas(temp:list):
    grados_c = list(map(lambda t: (t-32)*5/9, temp))
    grados = [f"{c:.2f}" for c in grados_c]
    print(f"Temperaturas {grados}")
    
def main():
     lista_t =[32,45,212, 56] 
     get_temperaturas(lista_t)  
      
if __name__ =="__main__":
    print("Resultados")
    main()    