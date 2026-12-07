# Evaluar una ruta completa del dron
def evaluar_ruta(ruta, instancia, grafo):

    capacidad = instancia["capacidad_bateria"]
    bateria = capacidad

    estaciones = {
        punto["id"]
        for punto in instancia["estaciones_recarga"]
    }

    destinos = [
        punto["id"]
        for punto in instancia["destinos"]
    ]

    distancia_total = 0
    riesgo_total = 0
    recargas = 0

    # La ruta debe comenzar y terminar en el hub
    if len(ruta) < 2:
        return None

    if ruta[0] != 0 or ruta[-1] != 0:
        return None

    if 0 in ruta[1:-1]:
        return None

    # Comprobar que cada destino se visita una sola vez
    visitados = [
        punto for punto in ruta
        if punto in destinos
    ]

    if sorted(visitados) != sorted(destinos):
        return None

    # Evaluar cada trayecto
    for i in range(len(ruta) - 1):

        origen = ruta[i]
        destino = ruta[i + 1]

        if destino not in grafo.get(origen, {}):
            return None

        arista = grafo[origen][destino]

        consumo = arista["consumo"]

        # Comprobar la bateria disponible
        if consumo > bateria:
            return None

        bateria -= consumo

        distancia_total += arista["distancia"]
        riesgo_total += arista["riesgo"]

        # Recargar al llegar a una estacion
        if destino in estaciones:
            bateria = capacidad
            recargas += 1

    return {
        "ruta": ruta,
        "distancia": distancia_total,
        "riesgo": riesgo_total,
        "recargas": recargas,
        "bateria_restante": bateria
    }


# Prueba de funcionamiento
if __name__ == "__main__":

    from funciones_comunes import cargar_instancia
    from grafo import construir_grafo

    instancia = cargar_instancia("datos/instancia_10.json")
    grafo = construir_grafo(instancia)

    ruta = [0] + list(range(1, 11)) + [0]

    resultado = evaluar_ruta(ruta, instancia, grafo)

    if resultado is None:
        print("La ruta no es viable.")
    else:
        print(resultado)

    print("Evaluador de rutas ejecutado.")