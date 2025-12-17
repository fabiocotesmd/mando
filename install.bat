@echo off
echo ========================================
echo Instalador de mando
echo ========================================
echo.

:: Verificar si Python esta instalado
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python no esta instalado en tu sistema.
    echo.
    echo Por favor, instala Python desde: https://www.python.org/downloads/
    echo.
    echo IMPORTANTE: Durante la instalacion, marca la opcion "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

echo [OK] Python encontrado:
python --version
echo.

:: Verificar si pip esta disponible
python -m pip --version > nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] pip no esta disponible.
    echo.
    echo Intenta reinstalar Python y asegurate de incluir pip.
    echo.
    pause
    exit /b 1
)

echo [OK] pip encontrado:
python -m pip --version
echo.

:: Actualizar pip
echo [1/3] Actualizando pip...
python -m pip install --upgrade pip --quiet
if %errorlevel% neq 0 (
    echo [ADVERTENCIA] No se pudo actualizar pip, continuando...
)
echo.

:: Instalar dependencias
echo [2/3] Instalando dependencias desde requirements.txt...
python -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Fallo al instalar dependencias.
    pause
    exit /b 1
)
echo [OK] Dependencias instaladas correctamente.
echo.

:: Instalar mando globalmente
echo [3/3] Instalando mando globalmente...
python -m pip install -e .
if %errorlevel% neq 0 (
    echo [ERROR] Fallo al instalar mando.
    pause
    exit /b 1
)
echo [OK] mando instalado correctamente.
echo.

:: Verificar instalacion
echo ========================================
echo Verificando instalacion...
echo ========================================
mando --help > nul 2>&1
if %errorlevel% equ 0 (
    echo.
    echo [EXITO] mando esta instalado y listo para usar!
    echo.
    echo Ahora puedes ejecutar comandos como:
    echo   mando como listar archivos
    echo   mando como ver procesos corriendo
    echo   mando comando para cambiar de directorio
    echo.
) else (
    echo.
    echo [ADVERTENCIA] mando se instalo pero no esta en el PATH.
    echo.
    echo Intenta cerrar y abrir una nueva terminal, o ejecuta:
    echo   python mando.py ^<tu pregunta^>
    echo.
)

echo ========================================
echo Instalacion completada
echo ========================================
echo.
pause
