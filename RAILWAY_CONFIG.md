# 🚂 Configuración para Railway - Myriam Bot

## Información del Proyecto
- **Nombre**: Myriam
- **Organización**: TD-MUNIVALPO  
- **Repositorio**: https://github.com/TD-MUNIVALPO/MyrIAm
- **Tipo**: Discord Bot para gestión de reuniones

## Variables de Entorno Requeridas

### Para Railway:
```bash
DISCORD_TOKEN=tu_token_de_discord_bot
```

## Configuración Railway Recomendada

### 1. Configuración del Servicio
```json
{
  "name": "myriam-bot",
  "type": "worker",
  "region": "us-west1"
}
```

### 2. Recursos
- **RAM**: 512MB (suficiente para el bot)
- **CPU**: Compartida (básica)
- **Storage**: Persistente (para reuniones.json)

### 3. Configuración de Deploy
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `python start.py`
- **Python Version**: 3.8+

## Pasos de Despliegue Rápido

### Desde Railway Dashboard:
1. New Project → "Deploy from GitHub repo"
2. Seleccionar: `TD-MUNIVALPO/MyrIAm`
3. Variables → Add: `DISCORD_TOKEN`
4. Settings → Start Command: `python start.py`
5. Deploy!

### Verificación:
```bash
# En los logs de Railway deberías ver:
🤖 Iniciando Myriam - Bot Inteligente de TD-MUNIVALPO
✅ Configuración verificada
🚀 Iniciando Myriam...
🤖 Myriam conectada como Myriam#1234
🆔 ID: 1435612505593610382
🏢 Proyecto: TD-MUNIVALPO
🔗 GitHub: https://github.com/TD-MUNIVALPO/MyrIAm
```

## Monitoreo

### Logs importantes:
- ✅ "Myriam conectada" - Bot online
- 🔔 "Recordatorios automáticos iniciados" - Tareas programadas activas
- ✅ "Recordatorio enviado al canal" - Funcionamiento correcto

### Comandos de verificación en Discord:
```
@myriam ayuda              # Ver comandos disponibles  
@myriam reuniones          # Verificar gestión de reuniones
@myriam cuéntame algo      # Verificar frases vibecode
@myriam recordatorios estado # Verificar recordatorios
```

## Costos Estimados
- **Railway Free Tier**: $5 USD crédito mensual
- **Consumo estimado**: $1-2 USD/mes
- **Uptime**: 24/7 sin costo adicional

## Contacto
- Repositorio: https://github.com/TD-MUNIVALPO/MyrIAm
- Issues: https://github.com/TD-MUNIVALPO/MyrIAm/issues