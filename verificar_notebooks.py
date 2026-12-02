#!/usr/bin/env python3
"""
Script para verificar que todos los notebooks estén correctamente configurados
antes de ejecutar en Google Colab
"""

import json
import os

def verificar_notebook(notebook_path, posicion_esperada, nivel):
    """Verifica que un notebook esté correctamente configurado"""
    try:
        with open(notebook_path, 'r', encoding='utf-8') as f:
            notebook = json.load(f)
        
        # Verificaciones
        checks = {
            "archivo_existe": True,
            "posicion_correcta": False,
            "nivel_correcto": False,
            "competencia_correcta": False,
            "archivo_salida_correcto": False
        }
        
        competencias = {
            "gerencial": "data-mining-gerencial-2025-a",
            "junior": "data-mining-analista-jr-2025-a", 
            "senior": "data-mining-analista-sr-2025-a"
        }
        
        for cell in notebook['cells']:
            if 'source' in cell and isinstance(cell['source'], list):
                source_text = ''.join(cell['source'])
                
                # Verificar posición
                if f"Posición {posicion_esperada}" in source_text:
                    checks["posicion_correcta"] = True
                
                # Verificar nivel
                if f"Nivel: {nivel.upper()}" in source_text:
                    checks["nivel_correcto"] = True
                
                # Verificar competencia
                if competencias[nivel] in source_text:
                    checks["competencia_correcta"] = True
                
                # Verificar archivo de salida
                if f"GridSearch_Pos{posicion_esperada}_{nivel}.csv" in source_text:
                    checks["archivo_salida_correcto"] = True
        
        return checks
        
    except Exception as e:
        return {"error": str(e)}

def main():
    print("🔍 VERIFICANDO NOTEBOOKS PARA KAGGLE SUBMISSION")
    print("=" * 55)
    
    niveles = ["gerencial", "junior", "senior"]
    posiciones = [1, 2, 5, 10, 50, 100]
    
    total_notebooks = 0
    notebooks_ok = 0
    
    for nivel in niveles:
        print(f"\n📁 Verificando nivel: {nivel.upper()}")
        print("-" * 40)
        
        for pos in posiciones:
            notebook_path = f"experiments_{nivel}/experiment_pos{pos}_{nivel}.ipynb"
            
            if os.path.exists(notebook_path):
                checks = verificar_notebook(notebook_path, pos, nivel)
                total_notebooks += 1
                
                if "error" in checks:
                    print(f"   ❌ Pos {pos:2d}: ERROR - {checks['error']}")
                else:
                    # Verificar si todas las checks pasaron
                    all_ok = all(checks.values())
                    status = "✅" if all_ok else "⚠️ "
                    
                    if all_ok:
                        notebooks_ok += 1
                    
                    print(f"   {status} Pos {pos:2d}: ", end="")
                    
                    # Mostrar detalles de las verificaciones
                    if not all_ok:
                        failed = [k for k, v in checks.items() if not v]
                        print(f"FALLAS: {', '.join(failed)}")
                    else:
                        print("LISTO PARA COLAB")
            else:
                print(f"   ❌ Pos {pos:2d}: Archivo no encontrado")
    
    print(f"\n🎯 RESUMEN:")
    print(f"   📊 Total notebooks: {total_notebooks}")
    print(f"   ✅ Notebooks OK: {notebooks_ok}")
    print(f"   ❌ Notebooks con problemas: {total_notebooks - notebooks_ok}")
    
    if notebooks_ok == total_notebooks:
        print(f"\n🚀 ¡TODOS LOS NOTEBOOKS ESTÁN LISTOS!")
        print(f"   🎯 Puedes subirlos a Google Colab y ejecutarlos")
        print(f"   📋 Cada uno hará submit automático a Kaggle")
    else:
        print(f"\n⚠️  Algunos notebooks necesitan revisión")
    
    print(f"\n💡 PRÓXIMOS PASOS:")
    print(f"   1. 🎓 Identifica tu nivel (gerencial/junior/senior)")
    print(f"   2. 📂 Ve a experiments_[tu_nivel]/")
    print(f"   3. 📤 Sube cada notebook a Google Colab")
    print(f"   4. ▶️  Ejecuta cada notebook completo")
    print(f"   5. 📝 Anota los scores del Public Leaderboard")

if __name__ == "__main__":
    main() 