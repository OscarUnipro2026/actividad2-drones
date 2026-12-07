import math
import json


# Cargar los datos de una instancia
def cargar_instancia(archivo):
    with open(archivo, "r", encoding="utf-8") as fichero:
        return json.load(fichero)


# Calcular la distancia euclidea entre dos puntos
def distancia(a, b):
    return math.hypot(b["x"] - a["x"], b["y"] - a["y"])


# Calcular la orientacion de tres puntos
def orientacion(a, b, c):
    return ((b[0] - a[0]) * (c[1] - a[1])
            - (b[1] - a[1]) * (c[0] - a[0]))


# Comprobar si un punto pertenece a un segmento
def en_segmento(a, b, c):
    return (
        min(a[0], b[0]) <= c[0] <= max(a[0], b[0])
        and min(a[1], b[1]) <= c[1] <= max(a[1], b[1])
    )


# Detectar intersecciones entre dos segmentos
def intersectan(a, b, c, d):

    o1 = orientacion(a, b, c)
    o2 = orientacion(a, b, d)
    o3 = orientacion(c, d, a)
    o4 = orientacion(c, d, b)

    if o1 * o2 < 0 and o3 * o4 < 0:
        return True

    if o1 == 0 and en_segmento(a, b, c):
        return True

    if o2 == 0 and en_segmento(a, b, d):
        return True

    if o3 == 0 and en_segmento(c, d, a):
        return True

    if o4 == 0 and en_segmento(c, d, b):
        return True

    return False


# Comprobar si un trayecto evita las zonas restringidas
def trayecto_valido(a, b, zonas):

    inicio = (a["x"], a["y"])
    fin = (b["x"], b["y"])

    for zona in zonas:
        for i in range(len(zona)):

            c = zona[i]
            d = zona[(i + 1) % len(zona)]

            if intersectan(inicio, fin, c, d):
                return False

    return True


# Estimar el riesgo segun la proximidad a las zonas
def calcular_riesgo(a, b, zonas):

    riesgo = 0

    for zona in zonas:

        cx = sum(p[0] for p in zona) / len(zona)
        cy = sum(p[1] for p in zona) / len(zona)

        centro = {"x": cx, "y": cy}

        dx = b["x"] - a["x"]
        dy = b["y"] - a["y"]

        longitud = dx * dx + dy * dy

        if longitud == 0:
            continue

        t = ((cx - a["x"]) * dx
             + (cy - a["y"]) * dy) / longitud

        t = max(0, min(1, t))

        punto = {
            "x": a["x"] + t * dx,
            "y": a["y"] + t * dy
        }

        riesgo += distancia(a, b) / (1 + distancia(punto, centro))

    return riesgo


# Calcular el consumo de bateria de un trayecto
def consumo_bateria(a, b):
    return distancia(a, b)


# Prueba de funcionamiento
if __name__ == "__main__":

    datos = cargar_instancia("datos/instancia_10.json")

    a = datos["hub"]
    b = datos["destinos"][0]
    zonas = datos["zonas_restringidas"]

    print("Distancia:", round(distancia(a, b), 2))
    print("Trayecto valido:", trayecto_valido(a, b, zonas))
    print("Riesgo:", round(calcular_riesgo(a, b, zonas), 2))
    print("Consumo bateria:", round(consumo_bateria(a, b), 2))