\# System Health Monitor (Python CLI)



Herramienta de línea de comandos desarrollada en Python para monitorear el uso de recursos del sistema (CPU, memoria RAM y almacenamiento en disco), generar alertas tempranas por umbrales configurables y registrar historial de eventos en archivos `.log`.



\## Funcionalidades

\- \*\*Monitoreo de disco:\*\* calcula porcentaje utilizado y espacio libre disponible mediante `shutil`.

\- \*\*Métricas de rendimiento:\*\* mide el porcentaje de carga de CPU y uso de memoria RAM en tiempo real con `psutil`.

\- \*\*Detección de alertas:\*\* evalúa umbrales críticos y etiqueta cada ejecución como `OK` o `ALERTA`.

\- \*\*Registro histórico:\*\* almacena cada chequeo con marca de tiempo (`YYYY-MM-DD HH:MM:SS`) en `salud\_sistema.log`.



\## Requisitos

\- Python 3.8 o superior

\- Librería `psutil`



\## Instalación y ejecución

```bash

git clone \[https://github.com/alejandro-scripts/system-health-monitor.git](https://github.com/alejandro-scripts/system-health-monitor.git)

cd system-health-monitor

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

python system\_health.py

