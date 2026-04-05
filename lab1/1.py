#!/usr/bin/env python3

import sys
import os

def router(routes: dict[str, str], par_routes: dict[str, str], trans_list: list[str]):
    for transition in trans_list:
        found = False
        
        # 1. Caso directo: coincidencia exacta
        if transition in routes:
            yield routes[transition]
            found = True
        
        # 2. Caso parametrizado
        if not found:
            tran_segments = transition.strip('/').split('/')
            
            for path_pattern, content in par_routes.items():
                pattern_segments = path_pattern.strip('/').split('/')
                
                if len(pattern_segments) == len(tran_segments):
                    match = True
                    param_value = ""
                    
                    for p_seg, t_seg in zip(pattern_segments, tran_segments):
                        if p_seg.startswith(':'):
                            param_value = t_seg  # Capturamos el valor del parámetro
                        elif p_seg != t_seg:
                            match = False
                            break
                    
                    if match:
                        base_content = content.split(' {')[0] if ' {' in content else content
                        yield f"{base_content} {param_value}"
                        found = True
                        break
        
        # 3. Caso Error 404
        if not found:
            yield "404 Not Found"

def main(filename=None):
    # El script puede funcionar mediante entrada estándar o con archivos
    if filename and os.path.exists(filename):
        input_source = open(filename, 'r')
    else:
        input_source = sys.stdin

    try:
        # 1. Leer el número de rutas N
        line_n = input_source.readline()
        if not line_n or not line_n.strip():
            return
        
        n_routes = int(line_n.strip())
        routes = {}
        par_routes = {}
        
        # 2. Leer las N rutas y sus contenidos
        for _ in range(n_routes):
            line = input_source.readline().strip()
            if not line: continue
            parts = line.split(maxsplit=1)
            if len(parts) < 2: continue
            path, content = parts
            if ':' in path:
                par_routes[path] = content
            else:
                routes[path] = content
        
        # 3. Leer el número de transiciones M
        line_m = input_source.readline()
        if not line_m or not line_m.strip():
            return
        m_trans = int(line_m.strip())
        
        # 4. Leer las M transiciones
        trans_list = [input_source.readline().strip() for _ in range(m_trans)]
        
        # 5. Procesar y mostrar el contenido de cada ruta
        for response in router(routes, par_routes, trans_list):
            print(response)
            
    finally:
        # Solo cerramos el recurso si es un archivo físico
        if input_source is not sys.stdin:
            input_source.close()

if __name__ == "__main__":
    # Capturamos el primer argumento de la línea de comandos si existe
    # Ejemplo: python 1.py archivo.txt
    target = sys.argv[1] if len(sys.argv) > 1 else None
    main(target)
