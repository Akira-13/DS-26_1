# Laboratorio 1 - Desarrollo de Software

Ambas soluciones desarrolladas pueden recibir entradas desde un archivo de entradas. En caso este no sea provisto, aceptan entradas desde entrada estándar.

## 1. Enrutador

Para esta solución, se mantienen dos diccionarios de rutas y una lista:

- Un diccionario tendrá las rutas que no tengan parámetros.

- El otro diccionario tendrá las rutas que contengan parámetros.

- La lista tendrá las transacciones a determinar.

La solución en el método `router(routes: dict[str, str], par_routes: dict[str, str], trans_list: list[str])` se basa en tres casos:

- El caso directo en el que la transacción a analizar se encuentra en el diccionario de rutas sin parámetros, para lo cual se retorna directamente el contenido.

- El caso parametrizado en el que la transacción se compara segmento por segmento con la ruta parametrizada guardada (ignorando el segmento del parámetro) para asegurarnos que sea la ruta buscada.

  - En caso la ruta y la transacción sean iguales (segmento por segmento), se retorna el contenido con el parámetro de la transacción.

- En caso no se encuentre la transacción en ningún diccionario, se retorna "404 Not Found".

![Salida del primer ejercicio](../img/lab1/1.png)

## 2. Programa de lealtad

Para esta solución, se tiene un diccionario intermedio y un diccionario para la solución:

- El diccionario intermedio mapeará cada terminal al socio al que pertenece.

  - Aunque mapear cada socio a sus terminales resulta más intuitivo, hallar la solución se vuelve más difícil.

- El diccionario final de clientes tendrá por claves la ID de los clientes y como valores arreglos con el número de veces que usaron terminales de un socio dado.

  - Por ejemplo, si el cliente 1500 usó terminales del socio 1 una vez y tres terminales del socio 2 con cuatro socios en total, en el diccionario será representado como `{1500: [1, 3, 0, 0]}`

La solución en el método `solve(n_socios: int, cliens: dict[int, list[int]])` se vuelve directa con esta configuración:

- Se ordena el diccionario por cliente.
  
  - De esta forma se simplifica el trabajo al encontrar empates y quedarnos con el ID de cliente menor.

- Se itera por cada cliente y socio por socio para encontrar el cliente que usó mayor cantidad de veces las terminales de un socio dado.
  
  - En caso las terminales de un socio no hayan sido usadas por ningún cliente, se imprime `-1`.

- Finalmente, se imprimen los resultados de ID de socio e ID de cliente.

![Salida del segundo ejercicio](../img/lab1/2.png)
