@echo off
setlocal
title JobPilot AI - Inicio
rem Arranca JobPilot AI en Docker: n8n, Ollama (Llama 3.2) y el panel web.
rem Ponlo en la carpeta del proyecto (junto a docker-compose.yml) y haz doble clic.

cd /d "%~dp0"

if not exist "docker-compose.yml" (
  echo [ERROR] No encuentro docker-compose.yml en esta carpeta:
  echo         %cd%
  echo         Pon este archivo en la carpeta del proyecto JobPilot AI.
  pause
  exit /b 1
)

echo.
echo === JobPilot AI ===
echo.

rem 1. Docker Desktop en marcha?
docker info >nul 2>&1
if %errorlevel%==0 goto docker_ok

echo [1/4] Docker no esta en marcha. Abriendo Docker Desktop...
if exist "%ProgramFiles%\Docker\Docker\Docker Desktop.exe" (
  start "" "%ProgramFiles%\Docker\Docker\Docker Desktop.exe"
) else (
  echo [ERROR] No encuentro Docker Desktop. Abrelo a mano y vuelve a ejecutar este archivo.
  pause
  exit /b 1
)

set /a intentos=0
:wait_docker
timeout /t 5 /nobreak >nul
set /a intentos+=1
docker info >nul 2>&1
if %errorlevel%==0 goto docker_ok
if %intentos% geq 36 (
  echo [ERROR] Docker no ha arrancado en 3 minutos. Revisa Docker Desktop y prueba otra vez.
  pause
  exit /b 1
)
echo       Esperando a Docker... (%intentos%)
goto wait_docker

:docker_ok
echo [1/4] Docker esta en marcha.

rem 2. Levantar los contenedores
echo [2/4] Arrancando n8n, Ollama y el panel web...
docker compose up -d
if errorlevel 1 (
  echo [ERROR] docker compose ha fallado. Mira el mensaje de arriba.
  pause
  exit /b 1
)

rem 3. Modelo de IA local (solo se descarga la primera vez, unos 1,3 GB)
echo [3/4] Comprobando el modelo de IA llama3.2:1b...
docker compose exec -T ollama ollama list | findstr /i "llama3.2:1b" >nul
if %errorlevel%==0 (
  echo       El modelo ya esta descargado.
) else (
  echo       Descargando llama3.2:1b. La primera vez tarda unos minutos...
  docker compose exec -T ollama ollama pull llama3.2:1b
  if errorlevel 1 echo [AVISO] No se pudo descargar el modelo. El analisis con IA no funcionara hasta descargarlo.
)

rem 4. Abrir el panel y n8n
echo [4/4] Abriendo el navegador...
timeout /t 5 /nobreak >nul
start "" "http://localhost:8080"
start "" "http://localhost:5678"

echo.
echo ===================================================
echo  JobPilot AI esta en marcha
echo    Panel web : http://localhost:8080
echo    n8n       : http://localhost:5678
echo.
echo  Para pararlo: docker compose down
echo  (NO uses "down -v": borraria flujos, credenciales y el modelo)
echo ===================================================
echo.
docker compose ps
echo.
pause
