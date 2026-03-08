import discord
from discord.ext import commands, tasks
import json
from datetime import datetime, timedelta
import os
import re
import asyncio
import random

# Configuración del bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# Archivo para guardar las reuniones (usa variable de entorno si existe)
REUNIONES_FILE = os.getenv('REUNIONES_FILE_PATH', 'reuniones.json')

# Frases filosóficas, irónicas e insights sobre el vibecode
FRASES_VIBECODE = [
    # Filosóficas sobre programación
    "🧠 El código es poesía que solo las máquinas comprenden... hasta que tienes un bug.",
    "🎭 Programar es como ser Dios: creas mundos, pero siempre hay algo que se rompe.",
    "⚡ El código perfecto no existe, pero el esfuerzo por alcanzarlo nos hace mejores desarrolladores.",
    "🌊 Como el agua que toma la forma del recipiente, el código se adapta a la mente que lo escribe.",
    "🎯 Un programador sin bugs es como un escritor sin errores de ortografía: probablemente no está escribiendo lo suficiente.",
    
    # Irónicas y agudas
    "😏 'Funciona en mi máquina' - La frase más honesta y frustrante del desarrollo.",
    "🤡 Los comentarios en el código son como las promesas de año nuevo: todos sabemos que no las vamos a mantener.",
    "🔥 El mejor programador es el que puede debuggear su propio código de hace 6 meses sin llorar.",
    "🎪 La documentación está siempre actualizada... en un universo paralelo.",
    "🚀 'Es solo un cambio pequeño', dijo el PM. El servidor se cayó 3 veces esa semana.",
    
    # Insights profundos
    "💡 El verdadero arte está en escribir código que otros puedan leer y mantener.",
    "🏗️ La arquitectura de software es como construir una casa: si los cimientos están mal, todo se tambalea.",
    "🌱 El código legacy no es malo código, es código que ha sobrevivido lo suficiente para contar historias.",
    "⚖️ Entre velocidad y calidad, el programador sabio elige el equilibrio que no lo mantenga despierto por las noches.",
    "🎨 Refactorizar código es como renovar una casa: nunca sabes qué vas a encontrar detrás de las paredes.",
    
    # Vibecode y cultura dev
    "🌟 El mejor código es el que resuelve problemas reales, no el que impresiona en GitHub.",
    "🔮 Los frameworks van y vienen, pero los fundamentos de programación son eternos.",
    "🎵 El código tiene ritmo: cuando fluye bien, es música; cuando se rompe, es ruido.",
    "🧘 La paciencia de un programador se mide en la cantidad de errores de compilación que puede soportar sin gritar.",
    "⭐ En programación, como en la vida, los errores no son fallas, son oportunidades de aprendizaje caras.",
    
    # Más filosóficas
    "🌌 El código es la manifestación física de nuestros pensamientos lógicos.",
    "🏛️ Cada función es un ladrillo, cada clase es una habitación, cada sistema es una ciudad digital.",
    "🎭 Programar es actuar: interpretas las necesidades del usuario y las traduces al lenguaje de las máquinas.",
    "🌈 La diversidad en un equipo dev es como los colores en una paleta: cada uno aporta su matiz único al proyecto.",
    "⚡ El código eficiente no es el más rápido, sino el que mejor equilibra rendimiento, legibilidad y mantenibilidad.",
    
    # Irónicas avanzadas
    "🎯 'Solo necesito 5 minutos para arreglar esto' - Famosas últimas palabras antes de 3 horas de debugging.",
    "🤹 Un programador full-stack es como un malabarista: impresionante hasta que se le caen las pelotas.",
    "📚 Stack Overflow no es solo un recurso, es nuestro mentor silencioso y sabio.",
    "🎪 Los estimados de tiempo en desarrollo siguen la física cuántica: son inciertos hasta que los observas.",
    "🏆 El mejor programador del equipo es siempre el que se fue hace 6 meses y nadie recuerda por qué.",
    
    # Insights sobre el proceso
    "🌊 El desarrollo ágil es como navegar: ajustas las velas según el viento, pero siempre mantienes el rumbo.",
    "🎯 Un bug encontrado en producción vale por diez encontrados en desarrollo.",
    "🧩 Integrar código es como armar un rompecabezas donde las piezas cambian de forma mientras las colocas.",
    "⚗️ El code review es alquimia moderna: transforma ego en sabiduría colectiva.",
    "🎨 Escribir tests es como pintar: primero el boceto (casos básicos), luego los detalles (edge cases).",
    
    # Vibecode zen
    "🧘 El programador zen no pelea con los bugs, los acepta como parte del flujo natural del código.",
    "🌸 Como las flores que crecen en primavera, las buenas ideas de código florecen cuando menos las esperas.",
    "🎋 El código flexible es como el bambú: se dobla con los requisitos cambiantes, pero no se rompe.",
    "🌙 En la oscuridad del debugging nocturno, el console.log es nuestra única luz.",
    "⚖️ El balance entre innovación y estabilidad es el arte supremo del arquitecto de software.",
    
    # Meta-programación filosófica
    "🤖 Un bot que habla de programación es recursión en su forma más pura.",
    "🔄 Cada commit es una pequeña muerte de la versión anterior y el nacimiento de una nueva.",
    "🌊 El versionado es como el tiempo: siempre avanza, pero a veces necesitas volver al pasado.",
    "🎭 Los comentarios TODO son promesas que nos hacemos a nosotros mismos y que rara vez cumplimos.",
    "🌟 En el universo del código, cada bug corregido es una pequeña victoria de la lógica sobre el caos."
]

# Función para cargar reuniones desde el archivo
def cargar_reuniones():
    if os.path.exists(REUNIONES_FILE):
        with open(REUNIONES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

# Función para guardar reuniones en el archivo
def guardar_reuniones(reuniones):
    with open(REUNIONES_FILE, 'w', encoding='utf-8') as f:
        json.dump(reuniones, f, ensure_ascii=False, indent=4)

# Función para obtener una frase aleatoria sobre vibecode
def obtener_frase_vibecode():
    """
    Retorna una frase filosófica, irónica o insight aleatorio sobre programación
    """
    frase = random.choice(FRASES_VIBECODE)
    return frase

# Función para extraer fecha del texto
def extraer_fecha(texto):
    """
    Extrae la fecha del texto en formato natural.
    Soporta: DD/MM/YYYY, DD/MM, hoy, mañana, pasado mañana, lunes-domingo, DD de mes
    """
    texto_lower = texto.lower()
    hoy = datetime.now()
    
    # Patrón para fecha completa DD/MM/YYYY
    patron_fecha_completa = r'\b(\d{1,2})[/-](\d{1,2})[/-](\d{4})\b'
    match = re.search(patron_fecha_completa, texto)
    if match:
        dia, mes, año = match.groups()
        try:
            fecha = datetime(int(año), int(mes), int(dia))
            return fecha.strftime('%d/%m/%Y')
        except ValueError:
            pass
    
    # Patrón para fecha corta DD/MM (asume año actual)
    patron_fecha_corta = r'\b(\d{1,2})[/-](\d{1,2})\b'
    match = re.search(patron_fecha_corta, texto)
    if match:
        dia, mes = match.groups()
        try:
            año = hoy.year
            fecha = datetime(año, int(mes), int(dia))
            # Si la fecha ya pasó este año, usar el próximo año
            if fecha < hoy:
                fecha = datetime(año + 1, int(mes), int(dia))
            return fecha.strftime('%d/%m/%Y')
        except ValueError:
            pass
    
    # Palabras clave para fechas relativas
    if 'hoy' in texto_lower:
        return hoy.strftime('%d/%m/%Y')
    
    if 'mañana' in texto_lower or 'manana' in texto_lower:
        mañana = hoy + timedelta(days=1)
        return mañana.strftime('%d/%m/%Y')
    
    if 'pasado mañana' in texto_lower or 'pasado manana' in texto_lower:
        pasado_mañana = hoy + timedelta(days=2)
        return pasado_mañana.strftime('%d/%m/%Y')
    
    # Días de la semana
    dias_semana = {
        'lunes': 0, 'martes': 1, 'miércoles': 2, 'miercoles': 2,
        'jueves': 3, 'viernes': 4, 'sábado': 5, 'sabado': 5, 'domingo': 6
    }
    
    for dia_nombre, dia_num in dias_semana.items():
        if dia_nombre in texto_lower:
            dias_hasta = (dia_num - hoy.weekday()) % 7
            if dias_hasta == 0:  # Si es hoy, usar la próxima semana
                dias_hasta = 7
            fecha_objetivo = hoy + timedelta(days=dias_hasta)
            return fecha_objetivo.strftime('%d/%m/%Y')
    
    # Patrón para "DD de mes"
    meses = {
        'enero': 1, 'febrero': 2, 'marzo': 3, 'abril': 4,
        'mayo': 5, 'junio': 6, 'julio': 7, 'agosto': 8,
        'septiembre': 9, 'setiembre': 9, 'octubre': 10, 'noviembre': 11, 'diciembre': 12
    }
    
    patron_mes = r'\b(\d{1,2})\s+de\s+(' + '|'.join(meses.keys()) + r')\b'
    match = re.search(patron_mes, texto_lower)
    if match:
        dia, mes_nombre = match.groups()
        mes = meses[mes_nombre]
        año = hoy.year
        try:
            fecha = datetime(año, mes, int(dia))
            # Si la fecha ya pasó, usar el próximo año
            if fecha < hoy:
                fecha = datetime(año + 1, mes, int(dia))
            return fecha.strftime('%d/%m/%Y')
        except ValueError:
            pass
    
    return None

# Función para procesar consultas de reuniones en lenguaje natural
def procesar_consulta_reuniones(consulta, reuniones):
    """
    Procesa una consulta en lenguaje natural para filtrar reuniones.
    Retorna tupla (reuniones_filtradas, titulo)
    """
    hoy = datetime.now()
    
    # Palabras clave para diferentes filtros
    if 'todas' in consulta or 'all' in consulta or consulta.strip() == 'reuniones':
        return reuniones, "📅 Todas las reuniones"
    
    # Filtros por día específico
    if 'hoy' in consulta:
        fecha_objetivo = hoy.strftime('%d/%m/%Y')
        reuniones_filtradas = [r for r in reuniones if r['fecha'] == fecha_objetivo]
        return reuniones_filtradas, f"📅 Reuniones de hoy ({fecha_objetivo})"
    
    if 'mañana' in consulta or 'manana' in consulta:
        fecha_objetivo = (hoy + timedelta(days=1)).strftime('%d/%m/%Y')
        reuniones_filtradas = [r for r in reuniones if r['fecha'] == fecha_objetivo]
        return reuniones_filtradas, f"📅 Reuniones de mañana ({fecha_objetivo})"
    
    if 'ayer' in consulta:
        fecha_objetivo = (hoy - timedelta(days=1)).strftime('%d/%m/%Y')
        reuniones_filtradas = [r for r in reuniones if r['fecha'] == fecha_objetivo]
        return reuniones_filtradas, f"📅 Reuniones de ayer ({fecha_objetivo})"
    
    if 'pasado mañana' in consulta or 'pasado manana' in consulta:
        fecha_objetivo = (hoy + timedelta(days=2)).strftime('%d/%m/%Y')
        reuniones_filtradas = [r for r in reuniones if r['fecha'] == fecha_objetivo]
        return reuniones_filtradas, f"📅 Reuniones de pasado mañana ({fecha_objetivo})"
    
    # Filtros por días de la semana
    dias_semana = {
        'lunes': 0, 'martes': 1, 'miércoles': 2, 'miercoles': 2,
        'jueves': 3, 'viernes': 4, 'sábado': 5, 'sabado': 5, 'domingo': 6
    }
    
    for dia_nombre in dias_semana:
        if dia_nombre in consulta:
            # Buscar el próximo día de la semana
            dia_num = dias_semana[dia_nombre]
            dias_hasta = (dia_num - hoy.weekday()) % 7
            if dias_hasta == 0 and 'próximo' not in consulta and 'proximo' not in consulta:
                # Si es hoy el mismo día, mostrar de hoy
                fecha_objetivo = hoy.strftime('%d/%m/%Y')
            else:
                if dias_hasta == 0:
                    dias_hasta = 7  # Próxima semana
                fecha_objetivo = (hoy + timedelta(days=dias_hasta)).strftime('%d/%m/%Y')
            
            reuniones_filtradas = [r for r in reuniones if r['fecha'] == fecha_objetivo]
            return reuniones_filtradas, f"📅 Reuniones del {dia_nombre} ({fecha_objetivo})"
    
    # Filtros por períodos
    if 'semana' in consulta:
        if 'próxima' in consulta or 'proxima' in consulta:
            # Próxima semana
            inicio = hoy + timedelta(days=7-hoy.weekday())
            fin = inicio + timedelta(days=6)
            titulo = "📅 Reuniones de la próxima semana"
        else:
            # Esta semana
            inicio = hoy - timedelta(days=hoy.weekday())
            fin = inicio + timedelta(days=6)
            titulo = "📅 Reuniones de esta semana"
        
        reuniones_filtradas = []
        for r in reuniones:
            try:
                fecha_r = datetime.strptime(r['fecha'], '%d/%m/%Y')
                if inicio <= fecha_r <= fin:
                    reuniones_filtradas.append(r)
            except:
                pass
        
        return reuniones_filtradas, titulo
    
    if 'mes' in consulta:
        if 'próximo' in consulta or 'proximo' in consulta:
            # Próximo mes
            if hoy.month == 12:
                inicio = datetime(hoy.year + 1, 1, 1)
                fin = datetime(hoy.year + 1, 1, 31)
            else:
                inicio = datetime(hoy.year, hoy.month + 1, 1)
                try:
                    fin = datetime(hoy.year, hoy.month + 2, 1) - timedelta(days=1)
                except:
                    fin = datetime(hoy.year, hoy.month + 1, 31)
            titulo = "📅 Reuniones del próximo mes"
        else:
            # Este mes
            inicio = datetime(hoy.year, hoy.month, 1)
            if hoy.month == 12:
                fin = datetime(hoy.year + 1, 1, 1) - timedelta(days=1)
            else:
                fin = datetime(hoy.year, hoy.month + 1, 1) - timedelta(days=1)
            titulo = "📅 Reuniones de este mes"
        
        reuniones_filtradas = []
        for r in reuniones:
            try:
                fecha_r = datetime.strptime(r['fecha'], '%d/%m/%Y')
                if inicio <= fecha_r <= fin:
                    reuniones_filtradas.append(r)
            except:
                pass
        
        return reuniones_filtradas, titulo
    
    # Intentar extraer una fecha específica de la consulta
    fecha_extraida = extraer_fecha(consulta)
    if fecha_extraida:
        reuniones_filtradas = [r for r in reuniones if r['fecha'] == fecha_extraida]
        return reuniones_filtradas, f"📅 Reuniones del {fecha_extraida}"
    
    # Filtros por rango de tiempo
    if 'próximos días' in consulta or 'proximos dias' in consulta:
        # Próximos 7 días
        fin = hoy + timedelta(days=7)
        reuniones_filtradas = []
        for r in reuniones:
            try:
                fecha_r = datetime.strptime(r['fecha'], '%d/%m/%Y')
                if hoy <= fecha_r <= fin:
                    reuniones_filtradas.append(r)
            except:
                pass
        return reuniones_filtradas, "📅 Reuniones de los próximos 7 días"
    
    # Si no se entiende la consulta, mostrar todas
    return reuniones, "📅 Todas las reuniones"

# Función para extraer hora del texto
def extraer_hora(texto):
    """
    Extrae la hora del texto en múltiples formatos.
    Soporta: HH:MM, HH:MMam/pm, HHam/pm, HHh, a las HH
    """
    texto_lower = texto.lower()
    
    # Patrón para HH:MM (24 horas)
    patron_hora_completa = r'\b(\d{1,2}):(\d{2})\b'
    match = re.search(patron_hora_completa, texto)
    if match:
        hora, minutos = match.groups()
        hora = int(hora)
        minutos = int(minutos)
        if 0 <= hora <= 23 and 0 <= minutos <= 59:
            return f"{hora:02d}:{minutos:02d}"
    
    # Patrón para formato AM/PM con minutos (ej: 2:30pm, 10:15am)
    patron_ampm_minutos = r'\b(\d{1,2}):(\d{2})\s*(am|pm|a\.m\.|p\.m\.)\b'
    match = re.search(patron_ampm_minutos, texto_lower)
    if match:
        hora, minutos, periodo = match.groups()
        hora = int(hora)
        minutos = int(minutos)
        if periodo.startswith('p') and hora != 12:
            hora += 12
        elif periodo.startswith('a') and hora == 12:
            hora = 0
        if 0 <= hora <= 23 and 0 <= minutos <= 59:
            return f"{hora:02d}:{minutos:02d}"
    
    # Patrón para formato AM/PM sin minutos (ej: 3pm, 10am)
    patron_ampm = r'\b(\d{1,2})\s*(am|pm|a\.m\.|p\.m\.)\b'
    match = re.search(patron_ampm, texto_lower)
    if match:
        hora, periodo = match.groups()
        hora = int(hora)
        if periodo.startswith('p') and hora != 12:
            hora += 12
        elif periodo.startswith('a') and hora == 12:
            hora = 0
        if 0 <= hora <= 23:
            return f"{hora:02d}:00"
    
    # Patrón para formato "HHh" o "HHhs" (ej: 14h, 15hs)
    patron_hora_h = r'\b(\d{1,2})h[s]?\b'
    match = re.search(patron_hora_h, texto_lower)
    if match:
        hora = int(match.group(1))
        if 0 <= hora <= 23:
            return f"{hora:02d}:00"
    
    # Patrón para "a las HH" o "a las HH:MM"
    patron_a_las = r'a las (\d{1,2})(?::(\d{2}))?'
    match = re.search(patron_a_las, texto_lower)
    if match:
        hora = int(match.group(1))
        minutos = int(match.group(2)) if match.group(2) else 0
        if 0 <= hora <= 23 and 0 <= minutos <= 59:
            return f"{hora:02d}:{minutos:02d}"
    
    return None

# Función para extraer el asunto
def extraer_asunto(texto, fecha_match=None, hora_match=None):
    """
    Extrae el asunto eliminando palabras clave de comando, fecha y hora.
    """
    # Palabras a eliminar
    palabras_eliminar = ['reunión', 'reunion', 'agendar', 'tengamos', 'sobre', 'acerca de', 'para']
    
    # Eliminar la mención del bot
    texto_limpio = re.sub(r'<@\d+>', '', texto).strip()
    
    # Eliminar palabras de comando
    for palabra in palabras_eliminar:
        texto_limpio = re.sub(r'\b' + palabra + r'\b', '', texto_limpio, flags=re.IGNORECASE)
    
    # Si tenemos matches de fecha y hora, eliminarlos del texto
    if fecha_match:
        texto_limpio = texto_limpio.replace(fecha_match, '')
    if hora_match:
        texto_limpio = texto_limpio.replace(hora_match, '')
    
    # Limpiar espacios múltiples y strip
    asunto = re.sub(r'\s+', ' ', texto_limpio).strip()
    
    return asunto if asunto else 'Sin asunto especificado'

# Tarea programada para enviar recordatorios de reuniones cada 30 minutos
@tasks.loop(minutes=30)
async def recordatorio_reuniones():
    """Envía recordatorios de reuniones al canal específico cada 30 minutos"""
    canal_nombre = "📌┇reuniones"
    
    # Buscar el canal en todos los servidores
    canal = None
    for guild in bot.guilds:
        for channel in guild.channels:
            if channel.name == canal_nombre and isinstance(channel, discord.TextChannel):
                canal = channel
                break
        if canal:
            break
    
    if not canal:
        print(f"⚠️ No se encontró el canal '{canal_nombre}' en ningún servidor")
        return
    
    # Cargar reuniones
    reuniones = cargar_reuniones()
    if not reuniones:
        return  # No enviar mensaje si no hay reuniones
    
    # Filtrar reuniones relevantes (hoy y próximos días)
    hoy = datetime.now()
    reuniones_relevantes = []
    
    for reunion in reuniones:
        try:
            fecha_reunion = datetime.strptime(reunion['fecha'], '%d/%m/%Y')
            diferencia_dias = (fecha_reunion - hoy).days
            
            # Incluir reuniones de hoy y los próximos 2 días
            if 0 <= diferencia_dias <= 2:
                reuniones_relevantes.append(reunion)
        except:
            continue
    
    if not reuniones_relevantes:
        return  # No enviar si no hay reuniones relevantes
    
    # Ordenar por fecha y hora
    try:
        reuniones_relevantes.sort(key=lambda x: (
            datetime.strptime(x['fecha'], '%d/%m/%Y'),
            datetime.strptime(x['hora'], '%H:%M')
        ))
    except:
        pass
    
    # Crear embed para el recordatorio
    embed = discord.Embed(
        title="🔔 Recordatorio de Reuniones",
        description="Reuniones programadas para hoy y los próximos días",
        color=discord.Color.orange(),
        timestamp=datetime.now()
    )
    
    for reunion in reuniones_relevantes:
        try:
            fecha_reunion = datetime.strptime(reunion['fecha'], '%d/%m/%Y')
            diferencia_dias = (fecha_reunion - hoy).days
            
            if diferencia_dias == 0:
                etiqueta = "🔴 HOY"
            elif diferencia_dias == 1:
                etiqueta = "🟡 MAÑANA"
            elif diferencia_dias == 2:
                etiqueta = "🟢 PASADO MAÑANA"
            else:
                etiqueta = f"📅 EN {diferencia_dias} DÍAS"
            
            valor = f"🕐 **{reunion['hora']}**\n📝 {reunion['asunto']}\n👤 {reunion['creador']}"
            
            embed.add_field(
                name=f"{etiqueta} - {reunion['fecha']}",
                value=valor,
                inline=False
            )
        except:
            continue
    
    embed.set_footer(text=f"Recordatorio automático • Total: {len(reuniones_relevantes)} reunión(es)")
    
    try:
        await canal.send(embed=embed)
        print(f"✅ Recordatorio enviado al canal '{canal_nombre}' - {len(reuniones_relevantes)} reuniones")
    except discord.Forbidden:
        print(f"❌ Sin permisos para enviar mensajes en el canal '{canal_nombre}'")
    except Exception as e:
        print(f"❌ Error enviando recordatorio: {e}")

@recordatorio_reuniones.before_loop
async def before_recordatorio():
    """Espera a que el bot esté listo antes de iniciar la tarea"""
    await bot.wait_until_ready()

@bot.event
async def on_ready():
    print(f'🤖 Myriam conectada como {bot.user}')
    print(f'🆔 ID: {bot.user.id}')
    print(f'🏢 Proyecto: TD-MUNIVALPO')
    print(f'🔗 GitHub: https://github.com/TD-MUNIVALPO/MyrIAm')
    print('=' * 50)
    
    # Iniciar la tarea de recordatorios
    if not recordatorio_reuniones.is_running():
        recordatorio_reuniones.start()
        print("🔔 Recordatorios automáticos iniciados (cada 30 minutos)")
    
    # Mostrar información de canales disponibles
    print("\n📢 Canales disponibles:")
    for guild in bot.guilds:
        for channel in guild.channels:
            if isinstance(channel, discord.TextChannel):
                print(f"  - {guild.name}: #{channel.name}")
    print("------")

@bot.event
async def on_message(message):
    # Ignorar mensajes del propio bot
    if message.author == bot.user:
        return
    
    # Solo responder si mencionan al bot
    if bot.user.mentioned_in(message):
        contenido = message.content.replace(f'<@{bot.user.id}>', '').strip()
        contenido_lower = contenido.lower()
        
        # Comando para ver reuniones con procesamiento de lenguaje natural mejorado
        if (contenido_lower.startswith('reuniones') or 'listar reuniones' in contenido_lower or 
            'mostrar reuniones' in contenido_lower or 'ver reuniones' in contenido_lower or
            'qué reuniones' in contenido_lower or 'que reuniones' in contenido_lower or
            'reuniones del' in contenido_lower or 'reuniones de' in contenido_lower):
            
            reuniones = cargar_reuniones()
            
            if not reuniones:
                await message.channel.send('📭 No hay reuniones agendadas.')
                return
            
            # Procesamiento inteligente de la consulta
            reuniones_filtradas, titulo = procesar_consulta_reuniones(contenido_lower, reuniones)
            
            if not reuniones_filtradas:
                await message.channel.send(f'📭 No hay reuniones para el período solicitado.')
                return
            
            # Ordenar reuniones por fecha y hora
            try:
                reuniones_filtradas.sort(key=lambda x: (
                    datetime.strptime(x['fecha'], '%d/%m/%Y'),
                    datetime.strptime(x['hora'], '%H:%M')
                ))
            except:
                pass
            
            # Crear embed con las reuniones
            embed = discord.Embed(
                title=titulo,
                color=discord.Color.blue()
            )
            
            for reunion in reuniones_filtradas:
                # Calcular si la reunión es hoy, mañana, etc.
                try:
                    fecha_reunion = datetime.strptime(reunion['fecha'], '%d/%m/%Y')
                    hoy = datetime.now()
                    diferencia = (fecha_reunion - hoy).days
                    
                    if diferencia == 0:
                        etiqueta_fecha = "HOY"
                    elif diferencia == 1:
                        etiqueta_fecha = "MAÑANA"
                    elif diferencia == -1:
                        etiqueta_fecha = "AYER"
                    elif 0 < diferencia <= 7:
                        etiqueta_fecha = f"EN {diferencia} DÍAS"
                    elif diferencia < 0:
                        etiqueta_fecha = f"PASÓ"
                    else:
                        etiqueta_fecha = ""
                except:
                    etiqueta_fecha = ""
                
                valor = f"🕐 **Hora:** {reunion['hora']}\n📝 **Asunto:** {reunion['asunto']}\n👤 **Creador:** {reunion['creador']}"
                if etiqueta_fecha:
                    valor += f"\n⏰ {etiqueta_fecha}"
                
                embed.add_field(
                    name=f"Reunión #{reunion['id']} - {reunion['fecha']}",
                    value=valor,
                    inline=False
                )
            
            embed.set_footer(text=f"Total: {len(reuniones_filtradas)} reunión(es)")
            await message.channel.send(embed=embed)
        
        # Comando para agendar reunión
        elif 'reunión' in contenido_lower or 'reunion' in contenido_lower or 'agendar' in contenido_lower or 'tengamos' in contenido_lower:
            try:
                # Extraer fecha y hora usando las funciones de procesamiento natural
                fecha = extraer_fecha(contenido)
                hora = extraer_hora(contenido)
                
                if not fecha:
                    await message.channel.send('❌ No pude detectar la fecha. Intenta con: "mañana", "15/11/2025", "viernes", "10 de noviembre", etc.')
                    return
                
                if not hora:
                    await message.channel.send('❌ No pude detectar la hora. Intenta con: "14:30", "3pm", "15h", "a las 10", etc.')
                    return
                
                # Extraer el asunto
                asunto = extraer_asunto(contenido)
                
                # Cargar reuniones existentes
                reuniones = cargar_reuniones()
                
                # Crear nueva reunión
                nueva_reunion = {
                    'id': len(reuniones) + 1,
                    'fecha': fecha,
                    'hora': hora,
                    'asunto': asunto,
                    'creador': str(message.author),
                    'fecha_creacion': datetime.now().strftime('%d/%m/%Y %H:%M')
                }
                
                reuniones.append(nueva_reunion)
                guardar_reuniones(reuniones)
                
                # Confirmar al usuario
                embed = discord.Embed(
                    title="✅ Reunión agendada",
                    color=discord.Color.green()
                )
                embed.add_field(name="📅 Fecha", value=fecha, inline=True)
                embed.add_field(name="🕐 Hora", value=hora, inline=True)
                embed.add_field(name="📝 Asunto", value=asunto, inline=False)
                embed.set_footer(text=f"Reunión #{nueva_reunion['id']} • Creada por {message.author.display_name}")
                
                await message.channel.send(embed=embed)
                
            except Exception as e:
                await message.channel.send(f'❌ Error al agendar la reunión: {str(e)}')
        
        # Comando para frases filosóficas sobre vibecode
        elif ('cuéntame algo' in contenido_lower or 'cuentame algo' in contenido_lower or 
              'dime algo' in contenido_lower or 'frase' in contenido_lower or 
              'vibecode' in contenido_lower or 'filosofía' in contenido_lower or
              'filosofia' in contenido_lower or 'inspiración' in contenido_lower or
              'inspiracion' in contenido_lower):
            
            frase = obtener_frase_vibecode()
            
            # Crear embed elegante para la frase
            embed = discord.Embed(
                title="💭 Vibecode Wisdom",
                description=frase,
                color=discord.Color.purple(),
                timestamp=datetime.now()
            )
            
            embed.set_footer(text="Sabiduría del código • Generado aleatoriamente")
            
            # Agregar un campo con contexto adicional ocasionalmente
            if random.random() < 0.3:  # 30% de probabilidad
                contextos = [
                    "Reflexiona sobre esto mientras debuggeas tu próximo proyecto 🤔",
                    "Comparte esta sabiduría con tu equipo de desarrollo 👥",
                    "Ideal para motivarte en esas largas noches de programación 🌙",
                    "Perfecta para ese momento cuando el código no compila 🔧",
                    "Una dosis de filosofía entre commits 🚀"
                ]
                contexto = random.choice(contextos)
                embed.add_field(name="💡 Tip", value=contexto, inline=False)
            
            await message.channel.send(embed=embed)
        
        # Comandos administrativos para recordatorios
        elif 'recordatorios' in contenido_lower:
            if 'activar' in contenido_lower or 'iniciar' in contenido_lower:
                if not recordatorio_reuniones.is_running():
                    recordatorio_reuniones.start()
                    await message.channel.send("✅ Recordatorios automáticos activados (cada 30 minutos)")
                else:
                    await message.channel.send("ℹ️ Los recordatorios ya están activados")
            
            elif 'desactivar' in contenido_lower or 'parar' in contenido_lower or 'detener' in contenido_lower:
                if recordatorio_reuniones.is_running():
                    recordatorio_reuniones.stop()
                    await message.channel.send("⏹️ Recordatorios automáticos desactivados")
                else:
                    await message.channel.send("ℹ️ Los recordatorios ya están desactivados")
            
            elif 'estado' in contenido_lower or 'status' in contenido_lower:
                estado = "🟢 Activados" if recordatorio_reuniones.is_running() else "🔴 Desactivados"
                embed = discord.Embed(
                    title="📊 Estado de Recordatorios",
                    color=discord.Color.blue()
                )
                embed.add_field(name="Estado", value=estado, inline=True)
                embed.add_field(name="Frecuencia", value="Cada 30 minutos", inline=True)
                embed.add_field(name="Canal objetivo", value="📌┇reuniones", inline=True)
                
                if recordatorio_reuniones.is_running():
                    try:
                        next_iteration = recordatorio_reuniones.next_iteration
                        if next_iteration:
                            tiempo_restante = next_iteration - datetime.now(next_iteration.tzinfo)
                            minutos = int(tiempo_restante.total_seconds() / 60)
                            embed.add_field(name="Próximo recordatorio", value=f"En {minutos} minutos", inline=False)
                    except:
                        pass
                
                await message.channel.send(embed=embed)
            
            elif 'test' in contenido_lower or 'prueba' in contenido_lower:
                await message.channel.send("🧪 Ejecutando recordatorio de prueba...")
                await recordatorio_reuniones()
                await message.channel.send("✅ Recordatorio de prueba enviado")
            
            else:
                ayuda_recordatorios = """
🔔 **Comandos de Recordatorios:**
• `@bot recordatorios activar` - Activar recordatorios automáticos
• `@bot recordatorios desactivar` - Desactivar recordatorios
• `@bot recordatorios estado` - Ver estado actual
• `@bot recordatorios test` - Enviar recordatorio de prueba
                """
                await message.channel.send(ayuda_recordatorios)
        
        # Saludos en español
        elif (contenido_lower.startswith('hola') or contenido_lower.startswith('buenas') or
              'buenos días' in contenido_lower or 'buenos dias' in contenido_lower or
              'buenas tardes' in contenido_lower or 'buenas noches' in contenido_lower or
              contenido_lower.strip() in ('hola', 'hey', 'saludos', 'ey')):

            hora_actual = datetime.now().hour
            if 6 <= hora_actual < 12:
                saludo = "¡Buenos días"
            elif 12 <= hora_actual < 20:
                saludo = "¡Buenas tardes"
            else:
                saludo = "¡Buenas noches"

            embed = discord.Embed(
                title=f"{saludo}, {message.author.display_name}! 👋",
                description="Soy Myriam, tu asistente de reuniones. ¿En qué puedo ayudarte hoy?",
                color=discord.Color.green()
            )
            embed.add_field(
                name="💡 Tip rápido",
                value="Escribe `@bot ayuda` para ver todos los comandos disponibles.",
                inline=False
            )
            await message.channel.send(embed=embed)

        # Mensaje de ayuda si no entiende el comando
        else:
            ayuda = """
🤖 **Comandos disponibles:**

**📅 Consultar reuniones (lenguaje natural):**
Puedes preguntar de muchas formas:
• `@bot reuniones` - Ver todas las reuniones
• `@bot reuniones de hoy` - Solo las de hoy
• `@bot reuniones de mañana` - Solo las de mañana
• `@bot reuniones del viernes` - Del próximo viernes
• `@bot reuniones de la semana` - Esta semana
• `@bot reuniones del próximo mes` - Próximo mes
• `@bot reuniones del 15/11/2025` - De una fecha específica
• `@bot qué reuniones tengo hoy` - Consulta natural
• `@bot mostrar reuniones de los próximos días` - Próximos 7 días

**📝 Agendar reunión (lenguaje natural):**
Puedes usar frases como:
• `@bot reunión mañana 3pm revisión de proyecto`
• `@bot tengamos reunión el viernes 14:30 planificación`
• `@bot agendar reunión 15/11/2025 a las 10 reunión mensual`
• `@bot reunión pasado mañana 16h discutir presupuesto`
• `@bot reunión el 20 de diciembre 9am kick-off del proyecto`

**� Vibecode & Sabiduría:**
• `@bot cuéntame algo` - Frase filosófica sobre programación
• `@bot dime algo` - Insight sobre el mundo dev
• `@bot vibecode` - Sabiduría del código
• `@bot frase` - Reflexión sobre desarrollo
• `@bot inspiración` - Motivación para programadores

**�🔔 Recordatorios automáticos:**
• `@bot recordatorios estado` - Ver estado de recordatorios
• `@bot recordatorios activar/desactivar` - Controlar recordatorios
• `@bot recordatorios test` - Probar recordatorio

💡 **El bot entiende fechas como:** hoy, mañana, viernes, 15/11/2025, 20 de diciembre
💡 **Y horas como:** 3pm, 14:30, 16h, a las 10
            """
            await message.channel.send(ayuda)

# Iniciar el bot
if __name__ == '__main__':
    from config import DISCORD_TOKEN
    bot.run(DISCORD_TOKEN)