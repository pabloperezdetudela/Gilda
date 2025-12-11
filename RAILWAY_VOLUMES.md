# ✅ Cambios Implementados para Persistencia en Railway

## 🎯 Objetivo
Configurar el bot para que las reuniones NO se pierdan cuando Railway redespliega o reinicia el contenedor.

## 📝 Cambios Realizados

### 1. **Archivo `start.py`** - Detección inteligente de entorno
```python
# Detecta automáticamente dónde se ejecuta:
- Railway CON volumen → Usa RAILWAY_VOLUME_MOUNT_PATH (persistente)
- Railway SIN volumen → Usa /app (efímero, se pierde)
- Local → Usa directorio actual (./reuniones.json)
```

### 2. **Archivo `bot_reuniones.py`** - Uso de variable de entorno
```python
REUNIONES_FILE = os.getenv('REUNIONES_FILE_PATH', '  .json')
```

## 🚀 Pasos para Configurar en Railway

### Paso 1: Desplegar el Bot
1. Ve a [railway.app](https://railway.app)
2. Login con GitHub
3. "New Project" → "Deploy from GitHub repo"
4. Selecciona `TD-MUNIVALPO/MyrIAm`
5. Agrega variable de entorno:
   - `DISCORD_TOKEN` = tu_token_aqui

### Paso 2: Crear el Volumen (CRÍTICO para persistencia)

**Opción A: Desde Dashboard** (Recomendado)
1. En tu proyecto, presiona `Cmd+K` (Mac) o `Ctrl+K` (Windows)
2. Escribe "Create Volume" y presiona Enter
3. Configura:
   - **Volume Name**: `myriam-data`
   - **Mount Path**: `/data` (o la ruta que prefieras)
4. Click "Create"
5. Railway redesplegará automáticamente

**Opción B: Click derecho**
1. Click derecho en el canvas del proyecto
2. "Create" → "Volume"
3. Configura nombre y mount path
4. Guardar

### Paso 3: Verificar
Revisa los logs, debes ver:
```
🚂 Railway Volume detectado - Usando volumen persistente: /data
📁 Archivo de datos: /data/reuniones.json
✅ Archivo reuniones.json creado
```

## ✅ Cómo Funciona

### SIN Volumen (datos se pierden):
```
🚂 Entorno Railway detectado - Sin volumen (datos efímeros)
📁 Archivo de datos: /app/reuniones.json
⚠️  Datos se perderán en cada redeploy
```

### CON Volumen (datos persisten):
```
🚂 Railway Volume detectado - Usando volumen persistente: /data
📁 Archivo de datos: /data/reuniones.json
✅ Datos persisten entre redeploys
```

### En Local (desarrollo):
```
💻 Entorno local detectado
📁 Archivo de datos: ./reuniones.json
✅ Funciona normalmente
```

## 💰 Costos

- **Sin volumen**: $0 (pero pierdes datos)
- **Con volumen**: ~$0.25/GB/mes
- **Uso típico**: 10-50MB ≈ $0.01-0.02/mes
- **Plan gratis de Railway**: $5/mes (suficiente)

## 🧪 Prueba Rápida

1. Despliega el bot sin volumen
2. Agenda una reunión en Discord
3. Haz un cambio en el código y push
4. Railway redesplegará
5. ❌ La reunión desapareció

**Ahora con volumen:**
1. Crea el volumen en Railway
2. Agenda una reunión
3. Haz un redeploy
4. ✅ La reunión sigue ahí

## 📚 Referencias

- [Railway Volumes Docs](https://docs.railway.app/guides/volumes)
- Variable de entorno automática: `RAILWAY_VOLUME_MOUNT_PATH`
- Comando Railway CLI: `railway volume create`

## 🔄 No Requiere Cambios en tu Workflow

El código detecta automáticamente el entorno, así que:
- ✅ Desarrollo local funciona igual
- ✅ Railway sin volumen= funciona (sin persistencia)
- ✅ Railway con volumen = funciona (con persistencia)

¡No necesitas tocar nada más! 🎉
