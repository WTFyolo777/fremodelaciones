#!/usr/bin/env python
"""
Deploya Fremodelaciones a Netlify automáticamente
"""
import os
import json
import sys

def create_deployment_guide():
    """Crea instrucciones para deploy en Netlify"""
    
    guide = """
╔════════════════════════════════════════════════════════════════════╗
║         DEPLOY A NETLIFY - GUÍA RÁPIDA (2 MINUTOS)                 ║
╚════════════════════════════════════════════════════════════════════╝

🚀 OPCIÓN 1: DRAG & DROP (MÁS FÁCIL)
────────────────────────────────────
1. Ve a: https://app.netlify.com/drop
2. Arrastra la carpeta "Fremodelaciones" a la página
3. ¡Listo! Tu sitio estará en línea

Carpeta para arrastrar:
  📁 C:\\Users\\yolodarck\\Desktop\\Fremodelaciones\\

────────────────────────────────────

📌 OPCIÓN 2: CON GITHUB (RECOMENDADO)
────────────────────────────────────
1. Ve a: https://github.com/signup (crea cuenta)
2. Ve a: https://github.com/new
3. Nombre: fremodelaciones
4. Crea el repo
5. Ejecuta en PowerShell:

   cd C:\\Users\\yolodarck\\Desktop\\Fremodelaciones
   git config user.email "tu_email@gmail.com"
   git config user.name "Tu Nombre"
   git remote add origin https://github.com/TU_USUARIO/fremodelaciones.git
   git branch -M main
   git push -u origin main

6. Ve a: https://app.netlify.com
7. Haz login con GitHub
8. Selecciona "New site from Git"
9. Elige tu repositorio "fremodelaciones"
10. Deploy automático (sin configurar nada)

────────────────────────────────────

✅ RESULTADO:
Tu página estará en:
   https://fremodelaciones.netlify.app

O con dominio personalizado:
   https://tudominio.com

════════════════════════════════════════════════════════════════════
"""
    
    return guide

if __name__ == "__main__":
    print(create_deployment_guide())
    
    # Crear archivo de instrucciones
    with open("DEPLOY_NETLIFY.txt", "w", encoding="utf-8") as f:
        f.write(create_deployment_guide())
    
    print("\n✅ Instrucciones guardadas en: DEPLOY_NETLIFY.txt")
