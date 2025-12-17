# 🎂 mando - Asistente de Comandos con IA

## Dedicatoria Especial

Este proyecto está dedicado con cariño y admiración a **Ingeniero Armando Luis Cotes De Armas** en celebración de su cumpleaños.

Mi tío Armando fue el **primer Ingeniero de Sistemas de Valledupar**, un pionero que abrió camino para generaciones de profesionales de la tecnología en nuestra región. Su legado como docente universitario respetado en la **Universidad Popular del Cesar** ha inspirado a cientos de estudiantes a perseguir la excelencia en el campo de la ingeniería y la computación.

Este humilde proyecto de código es un pequeño homenaje a su trayectoria, su dedicación a la enseñanza y su pasión por la tecnología que ha inspirado mi propio camino en el desarrollo de software.

*¡Feliz cumpleaños, tío Armando!*

---

## Descripción

**mando** es un asistente de línea de comandos multi-plataforma potenciado por inteligencia artificial que te ayuda a encontrar los comandos correctos para tu sistema operativo, sin importar si usas Windows, Linux o macOS.

Detecta automáticamente tu sistema operativo y proporciona respuestas precisas adaptadas a tu entorno (PowerShell/CMD para Windows, bash para Linux/macOS).

## Características

- 🤖 **IA Integrada**: Utiliza Gemini 2.5 Flash Lite o llama-server local
- 🔄 **Fallback Automático**: Si Gemini no está disponible, usa automáticamente llama-server
- 💻 **Multi-plataforma**: Detecta automáticamente Windows, Linux y macOS
- 🎯 **Respuestas Concisas**: Comandos directos sin explicaciones innecesarias
- ⚡ **Rápido y Ligero**: Una sola dependencia (requests)
- 🌐 **Sin Configuración Compleja**: Funciona de inmediato

## Requisitos Previos

- **Python 3.7 o superior**
- Conexión a internet (para Gemini) o llama-server local en puerto 8080
- Variable de entorno `GEMINI_API_KEY` (necesaria si se usa Gemini)

## Instalación Rápida

### Opción 1: Instalación Automática (Windows)

1. Asegúrate de tener Python instalado
2. Haz doble clic en `install.bat`
3. El script instalará todo automáticamente

### Opción 2: Instalación Manual

```bash
# Instalar dependencias
pip install -r requirements.txt

# Instalar mando globalmente
pip install -e .
```

## Configuración

### Usar con Gemini (Recomendado)

1. Obtén una API key gratuita de Google AI Studio:
   - Visita: https://aistudio.google.com/app/apikey
   - Crea una nueva API key

2. Configura la variable de entorno:

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY="tu_api_key_aqui"
# Para hacerlo permanente:
[System.Environment]::SetEnvironmentVariable('GEMINI_API_KEY','tu_api_key_aqui','User')
```

**Windows (CMD):**
```cmd
set GEMINI_API_KEY=tu_api_key_aqui
# Para hacerlo permanente, usa las variables de entorno del sistema
```

**Linux/macOS:**
```bash
export GEMINI_API_KEY="tu_api_key_aqui"
# Para hacerlo permanente, agrégalo a ~/.bashrc o ~/.zshrc
echo 'export GEMINI_API_KEY="tu_api_key_aqui"' >> ~/.bashrc
```

### Usar con llama-server Local

Si prefieres no usar Gemini o quieres trabajar sin conexión:

1. Instala y ejecuta llama-server en puerto 8080
2. mando detectará automáticamente que no hay `GEMINI_API_KEY` y usará llama-server

## Uso

### Después de la Instalación

```bash
# Pregunta sobre cualquier comando
mando como listar archivos

# Comandos del sistema
mando como ver procesos corriendo

# Navegación
mando comando para cambiar de directorio

# Administración
mando como matar un proceso

# Redes
mando como ver mi dirección IP

# Cualquier pregunta sobre comandos
mando como comprimir archivos
```

### Uso Directo (Sin Instalación)

```bash
python mando.py como listar archivos
```

## Ejemplos de Uso

### Windows
```cmd
C:\> mando como ver puertos abiertos
netstat -ano

C:\> mando como limpiar la pantalla
cls
```

### Linux/macOS
```bash
$ mando como buscar archivos por nombre
find . -name "archivo.txt"

$ mando como ver espacio en disco
df -h
```

## Cómo Funciona

1. **Detección de SO**: mando detecta automáticamente si estás en Windows, Linux o macOS
2. **Procesamiento**: Envía tu pregunta a la IA con el contexto de tu sistema operativo
3. **Fallback Inteligente**:
   - Intenta usar Gemini si `GEMINI_API_KEY` está configurada
   - Si falla o no está disponible, usa llama-server local automáticamente
4. **Respuesta**: Muestra el comando apropiado para tu sistema

## Estructura del Proyecto

```
mando/
├── mando.py           # Script principal
├── requirements.txt   # Dependencias
├── setup.py          # Configuración de instalación
├── install.bat       # Instalador automático para Windows
└── LEEME.md          # Este archivo
```

## Solución de Problemas

### "Python no está instalado"
- Descarga Python desde: https://www.python.org/downloads/
- Durante la instalación, marca "Add Python to PATH"

### "Error con gemini: ..."
- Verifica que tu `GEMINI_API_KEY` sea válida
- O deja que mando use llama-server automáticamente

### "Error con llama: No se puede conectar"
- Asegúrate de que llama-server esté corriendo en puerto 8080
- O configura `GEMINI_API_KEY` para usar Gemini

### "mando no se reconoce como comando"
- Cierra y abre una nueva terminal
- O usa: `python mando.py <tu pregunta>`

## Contribuir

Las contribuciones son bienvenidas. Si deseas mejorar mando:

1. Haz fork del proyecto
2. Crea una rama para tu característica (`git checkout -b feature/nueva-caracteristica`)
3. Haz commit de tus cambios (`git commit -am 'Agrega nueva característica'`)
4. Haz push a la rama (`git push origin feature/nueva-caracteristica`)
5. Abre un Pull Request

## Licencia

MIT License

Copyright (c) 2025 Fabio Rafael Alberto Cotes Zuleta

Se concede permiso, libre de cargos, a cualquier persona que obtenga una copia de este software y de los archivos de documentación asociados (el "Software"), para utilizar el Software sin restricción, incluyendo sin limitación los derechos a usar, copiar, modificar, fusionar, publicar, distribuir, sublicenciar, y/o vender copias del Software, y a permitir a las personas a las que se les proporcione el Software a hacer lo mismo, sujeto a las siguientes condiciones:

El aviso de copyright anterior y este aviso de permiso se incluirán en todas las copias o partes sustanciales del Software.

EL SOFTWARE SE PROPORCIONA "COMO ESTA", SIN GARANTÍA DE NINGÚN TIPO, EXPRESA O IMPLÍCITA, INCLUYENDO PERO NO LIMITADO A GARANTÍAS DE COMERCIALIZACIÓN, IDONEIDAD PARA UN PROPÓSITO PARTICULAR E INCUMPLIMIENTO. EN NINGÚN CASO LOS AUTORES O PROPIETARIOS DE DERECHOS DE AUTOR SERÁN RESPONSABLES DE NINGUNA RECLAMACIÓN, DAÑOS U OTRAS RESPONSABILIDADES, YA SEA EN UNA ACCIÓN DE CONTRATO, AGRAVIO O CUALQUIER OTRO MOTIVO, DERIVADAS DE, FUERA DE O EN CONEXIÓN CON EL SOFTWARE O SU USO U OTRO TIPO DE ACCIONES EN EL SOFTWARE.

## Autor

**Fabio Rafael Alberto Cotes Zuleta**

🌐 Sitio web: [fabiocotes.md](https://fabiocotes.md)

Desarrollado con dedicación y cariño en honor al Ingeniero Armando Luis Cotes De Armas, pionero de la ingeniería de sistemas en Valledupar y educador ejemplar.

---

*"La tecnología es una herramienta, pero la educación es el fundamento que permite a las personas usarla para transformar el mundo."* - Inspirado en la trayectoria del Ing. Armando Luis Cotes De Armas
