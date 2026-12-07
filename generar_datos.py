import random
import json
import os

# Semilla fija para reproducir los experimentos
random.seed(42)

# Tamaños exigidos en el enunciado
tamanos = [10, 15, 20, 25]

# Zonas de vuelo restringido
zonas = [
    [[15, 15], [30, 15], [30, 30], [15, 30]],
    [[60, 20], [75, 20], [75, 35], [60, 35]],
    [[40, 65], [55, 65], [55, 80], [40, 80]]
]


def dentro_de_zona(x, y):
    for zona in zonas:
        xs = [punto[0] for punto in zona]
        ys = [punto[1] for punto in zona]

        if min(xs) <= x <= max(xs):
            if min(ys) <= y <= max(ys):
                return True

    return False


def generar_instancia(n):

    destinos = []
    ocupados = {(50, 50), (10, 50), (90, 50), (50, 90)}

    # Generar destinos fuera de las zonas restringidas
    while len(destinos) < n:

        x = random.randint(0, 100)
        y = random.randint(0, 100)

        if not dentro_de_zona(x, y) and (x, y) not in ocupados:

            destinos.append({
                "id": len(destinos) + 1,
                "x": x,
                "y": y
            })

            ocupados.add((x, y))

    instancia = {
        "nombre": f"instancia_{n}",
        "hub": {"id": 0, "x": 50, "y": 50},
        "destinos": destinos,
        "estaciones_recarga": [
            {"id": n + 1, "x": 10, "y": 50},
            {"id": n + 2, "x": 90, "y": 50},
            {"id": n + 3, "x": 50, "y": 90}
        ],
        "zonas_restringidas": zonas,
        "capacidad_bateria": 150
    }

    return instancia


# Crear y guardar las cuatro instancias
os.makedirs("datos", exist_ok=True)

for n in tamanos:

    instancia = generar_instancia(n)

    archivo = f"datos/instancia_{n}.json"

    with open(archivo, "w", encoding="utf-8") as fichero:
        json.dump(instancia, fichero, indent=4)

    print(f"Archivo generado: {archivo}")

print("Todas las instancias se han generado correctamente.")