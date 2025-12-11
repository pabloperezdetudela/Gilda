# Myriam - Bot Inteligente de TD-MUNIVALPO 🤖

Myriam es un bot inteligente de Discord desarrollado para TD-MUNIVALPO que permite gestionar reuniones con lenguaje natural y compartir sabiduría sobre programación (vibecode).

**Repositorio**: https://github.com/TD-MUNIVALPO/MyrIAm

## 🚀 Características

### 📅 Gestión de Reuniones
- **Agendado inteligente** con procesamiento de lenguaje natural
- **Consultas flexibles** de reuniones (hoy, mañana, semana, etc.)
- **Recordatorios automáticos** cada 30 minutos al canal específico
- **Interfaz elegante** con embeds y etiquetas contextuales

### 💭 Vibecode & Sabiduría
- **45+ frases filosóficas** sobre programación y desarrollo
- **Insights y reflexiones** sobre la cultura dev
- **Presentación elegante** con tips contextuales ocasionales

## 🛠️ Uso

### Agendar reuniones
```
@bot reunión mañana 3pm revisión de proyecto
@bot tengamos reunión el viernes 14:30 planificación
@bot agendar reunión 15/11/2025 a las 10 reunión mensual
```

### Consultar reuniones  
```
@bot reuniones
@bot reuniones de hoy
@bot reuniones de la semana
@bot qué reuniones tengo mañana
```

### Frases inspiradoras
```
@bot cuéntame algo
@bot vibecode
@bot inspiración
```

### Control de recordatorios
```
@bot recordatorios estado
@bot recordatorios activar/desactivar
@bot recordatorios test
```

## 🚂 Despliegue en Railway

### Método 1: Desde GitHub
1. Fork este repositorio
2. Conecta tu cuenta de Railway con GitHub
3. Crea un nuevo proyecto desde tu repositorio
4. Configura la variable de entorno `DISCORD_TOKEN`
5. ¡Despliega!

### Método 2: Railway CLI
```bash
# Instalar Railway CLI
npm install -g @railway/cli

# Login en Railway
railway login

# Inicializar proyecto
railway init

# Configurar variable de entorno
railway variables set DISCORD_TOKEN=tu_token_aqui

# Desplegar
railway up
```

## 🔧 Instalación Local

```bash
# Clonar repositorio
git clone <url-del-repo>
cd botdiscord

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tu DISCORD_TOKEN

# Ejecutar bot
python bot_reuniones.py
```

## 📁 Estructura del Proyecto

```
botdiscord/
├── bot_reuniones.py    # Bot principal
├── config.py          # Configuración y variables de entorno
├── reuniones.json     # Base de datos de reuniones
├── requirements.txt   # Dependencias Python
├── Procfile          # Configuración Railway
├── railway.json      # Configuración Railway
├── .env              # Variables de entorno (local)
├── .gitignore        # Archivos ignorados por Git
└── README.md         # Este archivo
```

## 🌟 Características Técnicas

- **Python 3.8+** compatible
- **discord.py 2.3.2** para interacción con Discord
- **Procesamiento de lenguaje natural** para fechas y horas
- **Tareas programadas** con discord.ext.tasks
- **Persistencia** en archivo JSON
- **Deploy-ready** para Railway

## 🔐 Configuración de Variables de Entorno

En Railway, configura:
- `DISCORD_TOKEN`: Token de tu bot de Discord

## 📝 Notas de Despliegue

- El bot se reinicia automáticamente en caso de fallo
- Los datos se persisten en `reuniones.json`
- Optimizado para Railway con Nixpacks
- Soporte para múltiples servidores Discord

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.