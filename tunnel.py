#!/usr/bin/env python
from pyngrok import ngrok
import time
import os

# Detener cualquier túnel anterior
ngrok.kill()

# Crear túnel público
print("🚀 Creando túnel público...")
public_url = ngrok.connect(8000, "http")
print(f"\n✅ ¡TÚ PÁGINA ESTÁ PUBLICADA!")
print(f"\n🌐 URL PÚBLICA: {public_url}")
print(f"\nCompartir esta URL con tus clientes:")
print(f"   {public_url}")
print(f"\nLocal: http://localhost:8000")
print(f"\nPresiona Ctrl+C para detener el túnel...\n")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n\n🛑 Túnel cerrado")
    ngrok.kill()
