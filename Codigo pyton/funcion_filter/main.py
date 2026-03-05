def main():
    voltajes = [1.2, -0.5, 3.3, 0.2, 4.5, -1.0, 0.8]
    f = lambda t: t>0.5   #Retorna un True si cumpre voltaje mayor a 0.5
    voltajes_limpios = list(filter(f, voltajes))
    print(f"voltajes_limpios: {voltajes_limpios}")

if __name__ == "__main__":
    lecturas = [10.5, 2.1, 15.8, 1.1]
    fases = ["Iniciación", "Cálculo", "Finalización"]
    ordenados = sorted(lecturas,reverse=True)
    print(ordenados)
    for fase in enumerate(lecturas):
        print(f" {fase}")
    main() 