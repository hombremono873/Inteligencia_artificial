#from src.calculador.gemometria.areas import area_rectangulo
#from src.calculador.gemometria.volumenes import area_circulo
#from src.calculador.visual.reporte import imprimir_reporte
from src import calculador
def main():
    lecturas_f = [32, 75, 100, 212]
    rectangulo = calculador.area_rectangulo(5,4.25)
    circulo = calculador.area_circulo(2.3)
    calculador.imprimir_reporte("Rectangulo",rectangulo)
    calculador.imprimir_reporte("Circulo", circulo)
    lado = 3
    operacion = lambda l: l**2
    print(f"ejecute lambda {operacion(lado)}")
    temperaturas_c = list(map(lambda f : (f-32)*5/9,lecturas_f))
    
    print(f"temperaturas {temperaturas_c}")
if __name__ == "__main__":
    main()