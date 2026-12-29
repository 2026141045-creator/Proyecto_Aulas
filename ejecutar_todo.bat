@echo off
set "PATH=%LOCALAPPDATA%\Programs\Python\Python313;%PATH%"
echo =====================================================
echo   PROYECTO INTEGRADOR - EJECUCION COMPLETA
echo =====================================================
echo.

echo [1/3] Instalando librerias necesarias...
python -m pip install pandas matplotlib fpdf2 --quiet
echo.

echo [2/3] Generando datos y analisis (Unidad I - Python)...
cd Python
python generar_datos.py
python analisis.py
cd ..
echo.

echo [3/3] Corriendo simulacion Monte Carlo (Unidad III)...
cd simulacion
python simulacion_monte_carlo.py
cd ..
echo.

echo [4/4] Generando reporte automatizado (Unidad IV)...
cd automatizacion
python generar_reporte.py
cd ..
echo.

echo =====================================================
echo   PROCESO COMPLETO. Revisa reporte_final.pdf
echo   en la carpeta "automatizacion"
echo =====================================================
echo.
pause
