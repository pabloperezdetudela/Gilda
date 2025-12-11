# Myriam - Bot Inteligente para Discord 🤖

Myriam es un bot inteligente de Discord desarrollado para TD-MUNIVALPO que permite gestionar reuniones y compartir sabiduría sobre programación.

## 📋 Requisitos

- Python 3.8 o superior
- discord.py

## 🚀 Instalación

1. Instala las dependencias:
```bash
pip install discord.py
```

2. Configura tu token:
   - Abre el archivo `config.py`
   - Reemplaza `'PEGA_TU_TOKEN_AQUI'` con tu token de Discord
   - Guarda el archivo

3. Ejecuta el bot:
```bash
python bot_reuniones.py
```

## 💬 Comandos

### Agendar una reunión:
```
@BotReuniones reunión DD/MM/YYYY HH:MM asunto de la reunión
```

**Ejemplos:**
- `@BotReuniones reunión 15/11/2025 14:30 Revisión de presupuesto`
- `@BotReuniones reunión 20/12/2025 09:00 Planificación anual`

### Ver reuniones:
```
@BotReuniones reuniones
```
Muestra todas las reuniones agendadas.

```
@BotReuniones reuniones de hoy
```
Muestra solo las reuniones de hoy.

```
@BotReuniones reuniones del día
```
Muestra solo las reuniones de hoy.

### Ayuda:
```
@BotReuniones
```
Menciona al bot sin comando para ver la ayuda.

## 📁 Archivos

- `bot_reuniones.py` - Código principal del bot
- `config.py` - Configuración (⚠️ NO compartir)
- `reuniones.json` - Base de datos de reuniones (se crea automáticamente)

## 🔒 Seguridad

⚠️ **IMPORTANTE:** Nunca compartas tu token de Discord. Mantenlo seguro en el archivo `config.py`.

## 📝 Notas

- Las reuniones se guardan en un archivo JSON local
- El bot debe estar ejecutándose para responder
- Para uso 24/7, considera hosting en un VPS o servicio cloud
