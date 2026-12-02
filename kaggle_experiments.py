#!/usr/bin/env python3
"""
Script para generar experimentos de Kaggle con los mejores hiperparámetros del Grid Search
Basado en los resultados de C3-GridSearch para el ITBA Data Mining 2025A
"""

import pandas as pd
import json
import os

# Datos de los mejores hiperparámetros del Grid Search
grid_search_results = [
    {"posicion": 1, "cp": -1, "maxdepth": 6, "minsplit": 600, "minbucket": 300, "ganancia_mean": 50804609.375},
    {"posicion": 2, "cp": -0.5, "maxdepth": 6, "minsplit": 600, "minbucket": 300, "ganancia_mean": 50804609.375},
    {"posicion": 5, "cp": -1, "maxdepth": 6, "minsplit": 1000, "minbucket": 250, "ganancia_mean": 50390468.75},
    {"posicion": 10, "cp": -0.5, "maxdepth": 6, "minsplit": 800, "minbucket": 200, "ganancia_mean": 50355625},
    {"posicion": 50, "cp": -0.5, "maxdepth": 6, "minsplit": 2000, "minbucket": 250, "ganancia_mean": 49684375},
    {"posicion": 100, "cp": -0.5, "maxdepth": 12, "minsplit": 2000, "minbucket": 286, "ganancia_mean": 49450000}
]

# Competencias por nivel
competencias = {
    "gerencial": "data-mining-gerencial-2025-a",
    "junior": "data-mining-analista-jr-2025-a", 
    "senior": "data-mining-analista-sr-2025-a"
}

def create_experiment_notebook(posicion, cp, maxdepth, minsplit, minbucket, nivel="senior"):
    """Crea un notebook modificado para un experimento específico"""
    
    # Leer el notebook base
    with open('dm2025a/src/rpart/z102_FinalTrain.ipynb', 'r', encoding='utf-8') as f:
        notebook = json.load(f)
    
    # Encontrar y modificar la celda con los parámetros
    for cell in notebook['cells']:
        if 'source' in cell and any('param_final <- list' in line for line in cell.get('source', [])):
            # Modificar los parámetros
            new_source = [
                f"# Experimento Grid Search - Posición {posicion}\n",
                f"# Ganancia esperada: {grid_search_results[posicion-1 if posicion <= 6 else 5]['ganancia_mean']}\n",
                "param_final <- list (\n",
                f'  "cp"= {cp}, # complejidad minima\n',
                f'  "minsplit"= {minsplit}, # minima cantidad de regs en un nodo para hacer el split\n',
                f'  "minbucket"= {minbucket}, # minima cantidad de regs en una hoja\n',
                f'  "maxdepth"= {maxdepth} # profundidad máxima del arbol\n',
                ")"
            ]
            cell['source'] = new_source
        
        # Modificar la celda de Kaggle competition
        if 'source' in cell and any('data-mining-analista-sr-2025-a' in line for line in cell.get('source', [])):
            for i, line in enumerate(cell['source']):
                if 'data-mining-analista-sr-2025-a' in line:
                    cell['source'][i] = f'competencia <- "-c {competencias[nivel]}"\n'
        
        # Modificar el nombre del archivo de salida
        if 'source' in cell and any('K101_001.csv' in line for line in cell.get('source', [])):
            for i, line in enumerate(cell['source']):
                if 'K101_001.csv' in line:
                    cell['source'][i] = f'archivo_kaggle <- "GridSearch_Pos{posicion}_{nivel}.csv"\n'
    
    # Guardar el notebook modificado
    output_filename = f"experiment_pos{posicion}_{nivel}.ipynb"
    with open(output_filename, 'w', encoding='utf-8') as f:
        json.dump(notebook, f, indent=2, ensure_ascii=False)
    
    return output_filename

def generate_all_experiments():
    """Genera todos los experimentos para los tres niveles"""
    
    print("🚀 Generando experimentos de Kaggle para Grid Search...")
    print("=" * 60)
    
    for nivel in ["gerencial", "junior", "senior"]:
        print(f"\n📁 Generando experimentos para nivel: {nivel.upper()}")
        
        for result in grid_search_results:
            filename = create_experiment_notebook(
                posicion=result["posicion"],
                cp=result["cp"],
                maxdepth=result["maxdepth"],
                minsplit=result["minsplit"],
                minbucket=result["minbucket"],
                nivel=nivel
            )
            print(f"   ✅ {filename}")
    
    print(f"\n🎯 Experimentos generados exitosamente!")
    print(f"📋 Próximos pasos:")
    print(f"   1. Elige tu nivel (gerencial/junior/senior)")
    print(f"   2. Ejecuta cada notebook en Google Colab")
    print(f"   3. Anota los resultados del Public Leaderboard")
    print(f"   4. Completa la columna 'Public_Leaderboard' en C3-GridSearch")

def create_results_template():
    """Crea una plantilla para anotar los resultados"""
    
    template_data = []
    for result in grid_search_results:
        template_data.append({
            "Posicion": result["posicion"],
            "cp": result["cp"],
            "maxdepth": result["maxdepth"],
            "minsplit": result["minsplit"],
            "minbucket": result["minbucket"],
            "ganancia_mean": result["ganancia_mean"],
            "Public_Leaderboard_Gerencial": "",
            "Public_Leaderboard_Junior": "",
            "Public_Leaderboard_Senior": ""
        })
    
    df = pd.DataFrame(template_data)
    df.to_csv("C3-GridSearch_resultados_completos.csv", index=False)
    print("📊 Plantilla de resultados creada: C3-GridSearch_resultados_completos.csv")

if __name__ == "__main__":
    generate_all_experiments()
    create_results_template()
    
    print("\n" + "=" * 60)
    print("🔍 ANÁLISIS DE LOS MEJORES HIPERPARÁMETROS:")
    print("=" * 60)
    
    for result in grid_search_results:
        print(f"Posición {result['posicion']:2d}: cp={result['cp']:4}, maxdepth={result['maxdepth']:2d}, "
              f"minsplit={result['minsplit']:4d}, minbucket={result['minbucket']:3d} "
              f"→ Ganancia: {result['ganancia_mean']:,.0f}")
    
    print(f"\n💡 OBSERVACIONES:")
    print(f"   • Los mejores resultados tienen cp negativo (sin poda)")
    print(f"   • maxdepth=6 domina los mejores resultados")
    print(f"   • La ganancia decrece consistentemente con la posición") 