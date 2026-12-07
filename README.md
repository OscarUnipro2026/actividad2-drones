\# Actividad 2. Planificación multiobjetivo de rutas de drones



\## Descripción



Proyecto realizado para la asignatura Diseño Avanzado de Algoritmos de UNIR.



El objetivo es encontrar rutas de reparto mediante drones, minimizando la distancia recorrida, el riesgo acumulado y el número de recargas de batería, evitando las zonas de vuelo restringido.



\## Algoritmos implementados



\- Branch-and-Bound con poda por dominancia de Pareto.

\- Heurística geométrica basada en conexiones permitidas.

\- Recocido simulado (Simulated Annealing).



\## Requisitos



\- Python 3.

\- Biblioteca Matplotlib.



Para instalar Matplotlib:



&#x20;   python -m pip install matplotlib



\## Ejecución del proyecto



Para generar las instancias, realizar los experimentos y obtener las gráficas:



&#x20;   python main.py



Para resolver una instancia concreta:



&#x20;   python main.py datos/instancia\_10.json



\## Estructura del proyecto



\- exact\_bb/: algoritmo Branch-and-Bound.

\- geo\_heuristic/: algoritmo geométrico.

\- metaheuristic/: algoritmo de recocido simulado.

\- datos/: instancias en formato JSON.

\- resultados/: resultados experimentales y gráficas.

\- generar\_datos.py: generación de instancias.

\- funciones\_comunes.py: funciones geométricas y cálculos.

\- grafo.py: construcción del grafo.

\- rutas.py: validación de rutas y batería.

\- experimentos.py: mediciones experimentales.

\- graficas.py: generación de gráficas.

\- main.py: ejecución del proyecto.



\## Experimentación



Se utilizan cuatro instancias de 10, 15, 20 y 25 destinos, con tres zonas restringidas y tres estaciones de recarga.



Se realizan cinco repeticiones por algoritmo e instancia, obteniendo un total de 60 mediciones.



Se analiza el tiempo de ejecución, la memoria pico de Python, el hipervolumen normalizado y la diversidad de las soluciones.



Branch-and-Bound tiene un límite de ejecución de cinco segundos, por lo que no se garantiza la optimalidad global.



\## Autor



Óscar Reja Ortega





