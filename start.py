#!/usr/bin/env python3
"""
Script de inicialización para Myriam en Railway
Verifica que el archivo reuniones.json exista antes de iniciar el bot
"""
import os
import json
import sys

print("Iniciando Myriam - Bot Inteligente de TD-MUNIVALPO")
print("=" * 50)

# Detectar si estamos en Railway y usar el volumen montado
# Railway proporciona RAILWAY_VOLUME_MOUNT_PATH automáticamente cuando hay un volumen
if os.getenv('RAILWAY_VOLUME_MOUNT_PATH'):
    # En Railway con volumen, usar el path del volumen
    DATA_DIR = os.getenv('RAILWAY_VOLUME_MOUNT_PATH')
    print(f"Railway Volume detectado - Usando volumen persistente: {DATA_DIR}")
elif os.getenv('RAILWAY_ENVIRONMENT'):
    # En Railway sin volumen, usar directorio de la app
    DATA_DIR = '/app'
    print("Entorno Railway detectado - Sin volumen (datos efimeros)")
else:
    # En desarrollo local, usar directorio actual
    DATA_DIR = '.'
    print("Entorno local detectado")

# Asegurar que el directorio de datos existe
os.makedirs(DATA_DIR, exist_ok=True)

# Ruta del archivo de reuniones
REUNIONES_FILE = os.path.join(DATA_DIR, 'reuniones.json')
print(f"Archivo de datos: {REUNIONES_FILE}")

# Crear archivo reuniones.json si no existe
if not os.path.exists(REUNIONES_FILE):
    print("Creando archivo reuniones.json inicial...")
    with open(REUNIONES_FILE, 'w', encoding='utf-8') as f:
        json.dump([], f, ensure_ascii=False, indent=4)
    print("Archivo reuniones.json creado")
else:
    print("Archivo reuniones.json encontrado")

# Verificar variable de entorno
if not os.getenv('DISCORD_TOKEN'):
    print("ERROR: Variable de entorno DISCORD_TOKEN no configurada")
    print("Configura la variable en Railway:")
    print("   railway variables set DISCORD_TOKEN=tu_token")
    print("Mas info: https://github.com/TD-MUNIVALPO/MyrIAm")
    exit(1)

print("Configuracion verificada")
print("Iniciando Myriam...")

# Exportar la ruta del archivo para que bot_reuniones.py la use
os.environ['REUNIONES_FILE_PATH'] = REUNIONES_FILE

# Importar y ejecutar el bot
if __name__ == '__main__':
    import bot_reuniones