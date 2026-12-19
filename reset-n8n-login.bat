@echo off
setlocal
title JobPilot AI - Restablecer acceso a n8n
rem Restablece el usuario de n8n (si olvidaste la contrasena).
rem Mantiene los flujos y las credenciales. Despues n8n pide crear un usuario nuevo.
cd /d "%~dp0"

docker info >nul 2>&1
if errorlevel 1 (
  echo [ERROR] Docker no esta en marcha. Abre Docker Desktop o ejecuta start-jobpilot.bat primero.
  pause
  exit /b 1
)

echo Restableciendo el acceso a n8n...
docker compose exec -T n8n n8n user-management:reset
if errorlevel 1 (
  echo [ERROR] No se pudo restablecer. Comprueba que n8n esta en marcha: docker compose up -d
  pause
  exit /b 1
)

echo Reiniciando n8n...
docker compose restart n8n
timeout /t 10 /nobreak >nul
start "" "http://localhost:5678"

echo.
echo Listo. En el navegador, n8n te pedira crear un usuario nuevo (email y contrasena).
echo Tus flujos y credenciales se mantienen.
echo.
pause
