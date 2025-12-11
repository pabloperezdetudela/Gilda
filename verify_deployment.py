#!/usr/bin/env python3
"""
Script de verificación para Myriam en Railway
Verifica que todo esté configurado correctamente antes del despliegue
"""
import os
import json
import sys

def verificar_archivos_necesarios():
    """Verifica que todos los archivos necesarios existan"""
    archivos_requeridos = [
        'bot_reuniones.py',
        'config.py', 
        'requirements.txt',
        'Procfile',
        'start.py'
    ]
    
    print("🔍 Verificando archivos necesarios...")
    for archivo in archivos_requeridos:
        if os.path.exists(archivo):
            print(f"  ✅ {archivo}")
        else:
            print(f"  ❌ {archivo} - FALTANTE")
            return False
    return True

def verificar_requirements():
    """Verifica el contenido de requirements.txt"""
    print("\n📦 Verificando dependencias...")
    try:
        with open('requirements.txt', 'r') as f:
            requirements = f.read()
            if 'discord.py' in requirements:
                print("  ✅ discord.py encontrado")
            else:
                print("  ❌ discord.py no encontrado en requirements.txt")
                return False
            
            if 'python-dotenv' in requirements:
                print("  ✅ python-dotenv encontrado")
            else:
                print("  ❌ python-dotenv no encontrado en requirements.txt")
                return False
        return True
    except FileNotFoundError:
        print("  ❌ requirements.txt no encontrado")
        return False

def verificar_procfile():
    """Verifica el Procfile"""
    print("\n⚙️ Verificando Procfile...")
    try:
        with open('Procfile', 'r') as f:
            content = f.read().strip()
            if 'python start.py' in content:
                print("  ✅ Comando de inicio correcto")
                return True
            else:
                print(f"  ❌ Comando incorrecto: {content}")
                return False
    except FileNotFoundError:
        print("  ❌ Procfile no encontrado")
        return False

def verificar_estructura_codigo():
    """Verificaciones básicas del código"""
    print("\n🐍 Verificando estructura del código...")
    try:
        # Verificar que bot_reuniones.py tenga las importaciones necesarias
        with open('bot_reuniones.py', 'r', encoding='utf-8') as f:
            codigo = f.read()
            if 'import discord' in codigo:
                print("  ✅ Importación de discord encontrada")
            else:
                print("  ❌ Importación de discord no encontrada")
                return False
            
            if 'from config import DISCORD_TOKEN' in codigo:
                print("  ✅ Importación de config encontrada")
            else:
                print("  ❌ Importación de config no encontrada")
                return False
        
        return True
    except FileNotFoundError:
        print("  ❌ bot_reuniones.py no encontrado")
        return False
    except Exception as e:
        print(f"  ❌ Error leyendo bot_reuniones.py: {e}")
        return False

def main():
    print("🤖 Verificador de Despliegue - Myriam")
    print("🏢 TD-MUNIVALPO")
    print("🔗 https://github.com/TD-MUNIVALPO/MyrIAm")
    print("=" * 50)
    
    verificaciones = [
        verificar_archivos_necesarios(),
        verificar_requirements(),
        verificar_procfile(),
        verificar_estructura_codigo()
    ]
    
    print("\n" + "=" * 50)
    if all(verificaciones):
        print("🎉 ¡Todas las verificaciones pasaron!")
        print("✅ Myriam está lista para desplegar en Railway")
        print("\n📋 Próximos pasos:")
        print("1. Subir cambios a: https://github.com/TD-MUNIVALPO/MyrIAm")
        print("2. Configurar proyecto en Railway")
        print("3. Configurar variable DISCORD_TOKEN")
        print("4. ¡Desplegar!")
        return 0
    else:
        print("❌ Algunas verificaciones fallaron")
        print("🔧 Revisa los errores anteriores antes de desplegar")
        return 1

if __name__ == '__main__':
    sys.exit(main())