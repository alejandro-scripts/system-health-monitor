import shutil
import psutil
from datetime import datetime

def revisar_salud():
    # 1. Revisar disco C:
    total, usado, libre = shutil.disk_usage("C:\\")
    porcentaje_disco = (usado / total) * 100

    # 2. Revisar CPU y RAM con psutil
    uso_cpu = psutil.cpu_percent(interval=1)
    uso_ram = psutil.virtual_memory().percent

    # 3. Construir reporte con marca de tiempo
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    estado = "OK"

    if porcentaje_disco > 85 or uso_ram > 85 or uso_cpu > 90:
        estado = "ALERTA"

    linea = (
        f"[{ahora}] Estado: {estado} | "
        f"Disco C: {porcentaje_disco:.1f}% ({libre // (1024**3)} GB libres) | "
        f"RAM: {uso_ram}% | CPU: {uso_cpu}%\n"
    )

    print(linea.strip())

    # 4. Guardar en archivo de log
    with open("salud_sistema.log", "a", encoding="utf-8") as archivo:
        archivo.write(linea)

if __name__ == "__main__":
    revisar_salud()