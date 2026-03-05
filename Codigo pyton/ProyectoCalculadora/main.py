from calculadora.basico import sumar
from calculadora.avanzado import potencia

def main():
    s =sumar(2,3)
    p =potencia(2,3)
    print("Suma ",s)
    print("Potencia", p)

if __name__ =="__main__":
   main()