# 🚀 Despliegue de Myriam en Railway - TD-MUNIVALPO

## Información del Proyecto

- **Bot**: Myriam 🤖
- **Repositorio**: https://github.com/TD-MUNIVALPO/MyrIAm
- **Organización**: TD-MUNIVALPO
- **Propósito**: Gestión inteligente de reuniones y vibecode para Discord

---

## 📋 Pre-requisitos

1. **Cuenta Railway**: https://railway.app (conectar con GitHub)
2. **Acceso al repositorio**: https://github.com/TD-MUNIVALPO/MyrIAm
3. **Token Discord Bot**: Obtener desde Discord Developer Portal

---

## 🚂 Pasos de Despliegue

### Paso 1: Configurar Railway
```bash
# 1. Ir a https://railway.app
# 2. Login con GitHub
# 3. New Project → "Deploy from GitHub repo"
# 4. Seleccionar: TD-MUNIVALPO/MyrIAm
```

### Paso 2: Configurar Variables de Entorno
```bash
# En Railway Dashboard → Variables:
DISCORD_TOKEN = [tu_token_de_discord_bot]
```

### Paso 3: Verificar Configuración
```bash
# En Settings verificar:
✅ Start Command: python start.py
✅ Build Command: pip install -r requirements.txt  
✅ Python Version: 3.8+
```

### Paso 4: Deploy
```bash
# Railway iniciará el despliegue automáticamente
# Monitorear logs para ver:
🤖 Iniciando Myriam - Bot Inteligente de TD-MUNIVALPO
✅ Configuración verificada
🚀 Iniciando Myriam...
🤖 Myriam conectada como Myriam#XXXX
```

---

## ✅ Verificación del Despliegue

### En Railway Dashboard:
- ✅ Status: Deploy successful
- ✅ Logs: "Myriam conectada"
- ✅ Uptime: Running

### En Discord:
```
@myriam ayuda                    # Ver comandos
@myriam reuniones               # Gestión de reuniones  
@myriam cuéntame algo           # Frases vibecode
@myriam recordatorios estado    # Estado de recordatorios
```

---

## 🔧 Funcionalidades de Myriam

### 📅 Gestión de Reuniones
- Agendado con lenguaje natural
- Consultas inteligentes (hoy, mañana, semana)
- Recordatorios automáticos cada 30 min al canal `📌┇reuniones`

### 💭 Vibecode & Sabiduría
- 45+ frases filosóficas sobre programación
- Insights sobre cultura de desarrollo
- Motivación para el equipo

### 🔔 Recordatorios Automáticos
- Cada 30 minutos
- Solo reuniones relevantes (próximos 3 días)
- Canal específico: `📌┇reuniones`

---

## 📊 Monitoreo y Mantenimiento

### Logs Importantes:
```bash
# Ver logs en tiempo real:
railway logs --follow

# Logs importantes:
✅ "Myriam conectada" - Bot online
🔔 "Recordatorios automáticos iniciados" - OK
✅ "Recordatorio enviado al canal" - Funcionando
❌ "ERROR:" - Revisar configuración
```

### Comandos de Mantenimiento:
```bash
# Reiniciar bot:
railway restart

# Ver variables:
railway variables

# Redeployar:
railway redeploy
```

---

## 💰 Costos

- **Railway Free Tier**: $5 USD crédito/mes
- **Myriam consume**: ~$1-2 USD/mes
- **Uptime**: 24/7 dentro del crédito gratuito

---

## 🆘 Troubleshooting

### Bot no se conecta:
1. Verificar `DISCORD_TOKEN` en Railway
2. Verificar permisos del bot en Discord
3. Revisar logs: `railway logs`

### Recordatorios no funcionan:
1. Verificar canal `📌┇reuniones` existe
2. Bot tiene permisos de escritura
3. Reuniones programadas existen

### Build falla:
1. Verificar `requirements.txt`
2. Verificar sintaxis Python
3. Revisar logs de build

---

## 📞 Soporte

- **Issues**: https://github.com/TD-MUNIVALPO/MyrIAm/issues
- **Documentación**: README.md en el repositorio
- **Railway Docs**: https://docs.railway.app

---

**¡Myriam lista para servir a TD-MUNIVALPO 24/7! 🤖✨**