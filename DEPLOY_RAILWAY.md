# 🚂 Guía de Despliegue de Myriam en Railway

## Paso a Paso para Desplegar Myriam

### Opción 1: Despliegue desde GitHub (Recomendado)

#### 1. Preparar el repositorio
El repositorio ya existe en: **https://github.com/TD-MUNIVALPO/MyrIAm**

```bash
# Clonar el repositorio (si no lo tienes localmente)
git clone https://github.com/TD-MUNIVALPO/MyrIAm.git
cd MyrIAm

# Si ya tienes cambios locales, subirlos
git add .
git commit -m "Add Railway deployment configuration"
git push origin main
```

#### 2. Configurar Railway
1. Ve a [railway.app](https://railway.app)
2. Haz clic en "Login" y conecta con GitHub
3. Clic en "New Project"
4. Selecciona "Deploy from GitHub repo"
5. Selecciona tu repositorio
6. Railway detectará automáticamente que es un proyecto Python

#### 3. Configurar Variables de Entorno
1. En el dashboard de Railway, ve a "Variables"
2. Agrega una nueva variable: `DISCORD_TOKEN`
3. Pega tu token de Discord como valor
4. Guarda los cambios

#### 4. Configurar el Servicio
1. En "Settings", cambia el nombre del servicio a "bot-reuniones"
2. Verifica que el "Start Command" sea: `python start.py`
3. En "Networking", no necesitas configurar un dominio (es un bot, no web)

#### 5. Desplegar
1. Railway iniciará el despliegue automáticamente
2. Monitorea los logs en la pestaña "Deployments"
3. Busca el mensaje: "🚀 Iniciando Bot de Reuniones..."
4. Luego: "Bot conectado como Bot Reuniones#XXXX"

### Opción 2: Railway CLI

#### 1. Instalar Railway CLI
```bash
# Con npm
npm install -g @railway/cli

# Con curl (Linux/Mac)
curl -fsSL https://railway.app/install.sh | sh
```

#### 2. Login y configurar
```bash
# Login en Railway
railway login

# Inicializar proyecto en el directorio del bot
cd c:\proyectos\botdiscord
railway init

# Configurar variables de entorno
railway variables set DISCORD_TOKEN=tu_token_aqui

# Desplegar
railway up
```

## ✅ Verificar el Despliegue

### En Railway Dashboard:
- ✅ Build exitoso (verde)
- ✅ Deploy exitoso (verde)  
- ✅ Logs muestran "Bot conectado"
- ✅ Variable DISCORD_TOKEN configurada

### En Discord:
- ✅ Bot aparece online
- ✅ Responde a menciones
- ✅ Recordatorios funcionan cada 30 min

## 🐛 Troubleshooting

### Error: "DISCORD_TOKEN no configurada"
```bash
railway variables set DISCORD_TOKEN=tu_token_real
railway redeploy
```

### Error: "Bot no responde"
1. Verifica que el token sea correcto
2. Verifica permisos del bot en Discord
3. Revisa logs: `railway logs`

### Error: "Build failed"
1. Verifica que requirements.txt esté presente
2. Revisa sintaxis en archivos Python
3. Checa logs de build en Railway

## 🔄 Updates y Mantenimiento

### Para actualizar el bot:
```bash
git add .
git commit -m "Update: descripción del cambio"
git push origin main
```
Railway redesplegará automáticamente.

### Para ver logs en tiempo real:
```bash
railway logs --follow
```

### Para escalar o reiniciar:
```bash
railway restart
```

## 💰 Costos

Railway ofrece:
- **Plan gratuito**: $5 USD de crédito mensual
- **Este bot consume**: ~$1-2 USD/mes
- **Suficiente para**: Funcionamiento 24/7

## 🔐 Seguridad

- ✅ Token en variables de entorno (no en código)
- ✅ .env y config.py en .gitignore
- ✅ Logs no exponen información sensible

¡Tu bot ya está listo para funcionar 24/7 en Railway! 🎉