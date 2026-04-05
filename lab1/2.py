#!/usr/bin/env python3
import sys
import os

def solve(n_socios: int, cliens: dict[int, list[int]]):
    # 1. Ordenar por ID de cliente de forma ascendente para manejar empates 
    # Al estar ordenados, el primero que encontremos con el máximo valor será el de ID menor.
    cliens_sorted = dict(sorted(cliens.items()))

    # 2. Identificar al cliente más fiel para cada socio
    # Los socios están indexados de 1 a N
    for i in range(n_socios):
        max_compras = 0
        id_fiel = -1
        
        for client_id, compras_por_socio in cliens_sorted.items():
            # compras_por_socio[i] es la cantidad de transacciones para el socio i+1
            if compras_por_socio[i] > max_compras:
                max_compras = compras_por_socio[i]
                id_fiel = client_id
            # Si compras_por_socio[i] == max_compras, no actualizamos id_fiel 
            # porque cliens_sorted ya nos garantiza que el id_fiel actual es el menor.
        
        # 3. Mostrar ID de socio (i+1) y el ID de su cliente más fiel 
        print(f"{i + 1} {id_fiel}")

def main(filename=None):
    if filename and os.path.exists(filename):
        input_source = open(filename, 'r')
    else:
        input_source = sys.stdin

    try:
        line = input_source.readline()
        if not line: return
        
        # N: socios, M: terminales, S: transacciones
        N, M, S = [int(x) for x in line.strip().split()]
        
        # Mapeo de Terminal -> Socio
        term_to_socio = {}
        for _ in range(M):
            socio_id, term_id = [int(x) for x in input_source.readline().split()]
            term_to_socio[term_id] = socio_id
            
        # Mapeo de Cliente -> Lista de compras por cada socio
        cliens = {}
        for _ in range(S):
            client_id, term_id = [int(x) for x in input_source.readline().split()]
                
            socio_idx = term_to_socio[term_id] - 1
            
            if client_id not in cliens:
                cliens[client_id] = [0] * N
            
            cliens[client_id][socio_idx] += 1
            
        # Llamada al método de resolución lógica
        solve(N, cliens)

    finally:
        if input_source is not sys.stdin:
            input_source.close()

if __name__ == "__main__":
    target_file = sys.argv[1] if len(sys.argv) > 1 else None
    main(target_file)
