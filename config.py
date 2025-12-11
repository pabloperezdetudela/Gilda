# Archivo de configuración del bot
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Token de Discord desde variable de entorno
# IMPORTANTE: Configura DISCORD_TOKEN en tu archivo .env o en Railway
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')

if not DISCORD_TOKEN:
    raise ValueError(
        "ERROR: DISCORD_TOKEN no configurado.\n"
        "Configura la variable de entorno DISCORD_TOKEN en:\n"
        "  - Archivo .env para desarrollo local\n"
        "  - Variables de entorno en Railway para producción"
    )
