#!/usr/bin/env python3
"""
Script para generar experimentos de Kaggle para TODOS los niveles
"""

import json
import csv
import os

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

def create_experiment_notebook(posicion, cp, maxdepth, minsplit, minbucket, nivel):
    """Crea un notebook modificado para un experimento específico"""
    
    try:
        # Leer el notebook base
        with open('dm2025a/src/rpart/z102_FinalTrain.ipynb', 'r', encoding='utf-8') as f:
            notebook = json.load(f)
        
        # Encontrar y modificar la celda con los parámetros
        for cell in notebook['cells']:
            if 'source' in cell and isinstance(cell['source'], list):
                source_text = ''.join(cell['source'])
                
                # Modificar parámetros
                if 'param_final <- list' in source_text:
                    new_source = [
                        f"# Experimento Grid Search - Posición {posicion}\n",
                        f"# Nivel: {nivel.upper()}\n",
                        f"# Competencia: {competencias[nivel]}\n",
                        "param_final <- list (\n",
                        f'  "cp"= {cp}, # complejidad minima\n',
                        f'  "minsplit"= {minsplit}, # minima cantidad de regs en un nodo para hacer el split\n',
                        f'  "minbucket"= {minbucket}, # minima cantidad de regs en una hoja\n',
                        f'  "maxdepth"= {maxdepth} # profundidad máxima del arbol\n',
                        ")"
                    ]
                    cell['source'] = new_source
                
                # Modificar competencia
                if 'data-mining-analista-sr-2025-a' in source_text:
                    for i, line in enumerate(cell['source']):
                        if 'data-mining-analista-sr-2025-a' in line:
                            cell['source'][i] = f'competencia <- "-c {competencias[nivel]}"\n'
                
                # Modificar archivo de salida
                if 'K101_001.csv' in source_text:
                    for i, line in enumerate(cell['source']):
                        if 'K101_001.csv' in line:
                            cell['source'][i] = f'archivo_kaggle <- "GridSearch_Pos{posicion}_{nivel}.csv"\n'
        
        # Crear directorio para el nivel si no existe
        os.makedirs(f"experiments_{nivel}", exist_ok=True)
        
        # Guardar el notebook modificado
        output_filename = f"experiments_{nivel}/experiment_pos{posicion}_{nivel}.ipynb"
        with open(output_filename, 'w', encoding='utf-8') as f:
            json.dump(notebook, f, indent=2, ensure_ascii=False)
        
        return output_filename
        
    except Exception as e:
        print(f"❌ Error creando experimento pos{posicion}_{nivel}: {e}")
        return None

def main():
    print("🚀 GENERANDO EXPERIMENTOS DE KAGGLE PARA TODOS LOS NIVELES")
    print("=" * 60)
    
    total_created = 0
    
    for nivel in ["gerencial", "junior", "senior"]:
        print(f"\n📁 Generando experimentos para nivel: {nivel.upper()}")
        print(f"🎯 Competencia: {competencias[nivel]}")
        print("-" * 50)
        
        nivel_created = 0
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
                nivel_created += 1
                total_created += 1
                print(f"   ✅ {filename}")
        
        print(f"   📊 {nivel_created} experimentos creados para {nivel.upper()}")
    
    print(f"\n🎯 RESUMEN:")
    print(f"   📈 Total de experimentos creados: {total_created}")
    print(f"   📁 Directorios creados: experiments_gerencial/, experiments_junior/, experiments_senior/")
    
    print(f"\n🔍 INSTRUCCIONES:")
    print(f"   1. 🎓 Identifica tu nivel (Gerencial/Junior/Senior)")
    print(f"   2. 📂 Ve al directorio correspondiente (experiments_[tu_nivel]/)")
    print(f"   3. 📤 Sube cada notebook a Google Colab")
    print(f"   4. ▶️  Ejecuta cada notebook completo")
    print(f"   5. 🏆 Anota el resultado del Public Leaderboard")
    print(f"   6. 📋 Completa la hoja C3-GridSearch con los resultados")
    
    print(f"\n💡 PREDICCIÓN:")
    print(f"   🥇 La posición 1 debería dar el mejor resultado en Kaggle")
    print(f"   📉 Los resultados deberían empeorar con posiciones más altas")
    print(f"   ❓ ¿Se cumplirá esta hipótesis?")

if __name__ == "__main__":
    main() 