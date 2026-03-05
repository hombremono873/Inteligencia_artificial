import math
def calcular_raices(a,b,d):
    sd = math.sqrt(d)
    x1 = (-b + sd)/(2*a)
    x2 = (-b - sd)/(2*a)
    return x1,x2
def main():
    x1 =0.0
    x2 =0.0
    a = float(input("Digite el parametro a: "))
    b = float(input("Digite el parametro b: "))
    c = float(input("Digite el parametro c: "))
    discriminante = b**2-4*a*c
    if a == 0:
        print("La funcion es lineal")
        return 
    if discriminante < 0:
        print("Las reices son imaginarias")
        return 
    elif discriminante > 0:
         print("Tenemos dos raices reales diferentes")
         x1, x2 = calcular_raices(a,b,discriminante)
             
    else:
        print("Tenemos una raíz real única (raíz doble).")
        x1 = -b / (2 * a)
        print(f"La raíz es: X: {x1}") 
        
    print(f"Las raices son: X1: {x1}, X2: {x2}")       
if __name__ == "__main__":
    main()            
            