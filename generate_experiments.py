#!/usr/bin/env python3
"""
Script simplificado para generar experimentos de Kaggle con Grid Search
Sin dependencias externas - solo bibliotecas estándar de Python
"""

import json
import csv

# Datos de los mejores hiperparámetros del Grid Search
grid_search_results = [
    {"posicion": 1, "cp": -1, "maxdepth": 6, "minsplit": 600, "minbucket": 300},
    {"posicion": 2, "cp": -0.5, "maxdepth": 6, "minsplit": 600, "minbucket": 300},
    {"posicion": 5, "cp": -1, "maxdepth": 6, "minsplit": 1000, "minbucket": 250},
    {"posicion": 10, "cp": -0.5, "maxdepth": 6, "minsplit": 800, "minbucket": 200},
    {"posicion": 50, "cp": -0.5, "maxdepth": 6, "minsplit": 2000, "minbucket": 250},
    {"posicion": 100, "cp": -0.5, "maxdepth": 12, "minsplit": 2000, "minbucket": 286}
]

# Competencias por nivel
competencias = {
    "gerencial": "data-mining-gerencial-2025-a",
    "junior": "data-mining-analista-jr-2025-a", 
    "senior": "data-mining-analista-sr-2025-a"
}

def create_experiment_notebook(posicion, cp, maxdepth, minsplit, minbucket, nivel="senior"):
    """Crea un notebook modificado para un experimento específico"""
    
    try:
        # Leer el notebook base
        with open('dm2025a/src/rpart/z102_FinalTrain.ipynb', 'r', encoding='utf-8') as f:
            notebook = json.load(f)
        
        # Encontrar y modificar la celda con los parámetros
        for cell in notebook['cells']:
            if 'source' in cell and isinstance(cell['source'], list):
                # Buscar la celda con param_final
                source_text = ''.join(cell['source'])
                if 'param_final <- list' in source_text:
                    # Modificar los parámetros
                    new_source = [
                        f"# Experimento Grid Search - Posición {posicion}\n",
                        f"# Nivel: {nivel.upper()}\n",
                        "param_final <- list (\n",
                        f'  "cp"= {cp}, # complejidad minima\n',
                        f'  "minsplit"= {minsplit}, # minima cantidad de regs en un nodo para hacer el split\n',
                        f'  "minbucket"= {minbucket}, # minima cantidad de regs en una hoja\n',
                        f'  "maxdepth"= {maxdepth} # profundidad máxima del arbol\n',
                        ")"
                    ]
                    cell['source'] = new_source
                
                # Modificar la competencia de Kaggle
                if 'data-mining-analista-sr-2025-a' in source_text:
                    for i, line in enumerate(cell['source']):
                        if 'data-mining-analista-sr-2025-a' in line:
                            cell['source'][i] = f'competencia <- "-c {competencias[nivel]}"\n'
                
                # Modificar el nombre del archivo de salida
                if 'K101_001.csv' in source_text:
                    for i, line in enumerate(cell['source']):
                        if 'K101_001.csv' in line:
                            cell['source'][i] = f'archivo_kaggle <- "GridSearch_Pos{posicion}_{nivel}.csv"\n'
        
        # Guardar el notebook modificado
        output_filename = f"experiment_pos{posicion}_{nivel}.ipynb"
        with open(output_filename, 'w', encoding='utf-8') as f:
            json.dump(notebook, f, indent=2, ensure_ascii=False)
        
        return output_filename
        
    except Exception as e:
        print(f"❌ Error creando experimento pos{posicion}_{nivel}: {e}")
        return None

def create_results_csv():
    """Crea un CSV con los resultados para completar"""
    
    with open("C3-GridSearch_Template.csv", 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        
        # Encabezado
        writer.writerow([
            "Posicion", "cp", "maxdepth", "minsplit", "minbucket", 
            "Public_Leaderboard_Gerencial", "Public_Leaderboard_Junior", "Public_Leaderboard_Senior"
        ])
        
        # Datos
        for result in grid_search_results:
            writer.writerow([
                result["posicion"], result["cp"], result["maxdepth"], 
                result["minsplit"], result["minbucket"], "", "", ""
            ])

def main():
    print("🚀 GENERANDO EXPERIMENTOS DE KAGGLE PARA GRID SEARCH")
    print("=" * 55)
    
    # Generar experimentos para un nivel específico (puedes cambiar esto)
    nivel = "senior"  # Cambia a "gerencial" o "junior" si es necesario
    
    print(f"\n📁 Generando experimentos para nivel: {nivel.upper()}")
    print(f"🎯 Competencia: {competencias[nivel]}")
    print("-" * 55)
    
    experiments_created = []
    for result in grid_search_results:
        filename = create_experiment_notebook(
            posicion=result["posicion"],
            cp=result["cp"],
            maxdepth=result["maxdepth"],
            minsplit=result["minsplit"],
            minbucket=result["minbucket"],
            nivel=nivel
        )
        if filename:
            experiments_created.append(filename)
            print(f"   ✅ {filename}")
    
    # Crear template de resultados
    create_results_csv()
    print(f"\n📊 Template creado: C3-GridSearch_Template.csv")
    
    print(f"\n🎯 PRÓXIMOS PASOS:")
    print(f"   1. Sube cada notebook a Google Colab")
    print(f"   2. Ejecuta cada uno y haz submit a Kaggle")
    print(f"   3. Anota los resultados del Public Leaderboard")
    print(f"   4. Completa la hoja C3-GridSearch en tu Google Sheets")
    
    print(f"\n🔍 EXPERIMENTOS CREADOS ({len(experiments_created)}):")
    for exp in experiments_created:
        print(f"   📝 {exp}")
    
    print(f"\n💡 ANÁLISIS DE HIPERPARÁMETROS:")
    print("-" * 55)
    for result in grid_search_results:
        print(f"Pos {result['posicion']:2d}: cp={result['cp']:4.1f}, maxdepth={result['maxdepth']:2d}, "
              f"minsplit={result['minsplit']:4d}, minbucket={result['minbucket']:3d}")

if __name__ == "__main__":
    main() 