"""Aplicación de consola para gestionar tareas personales."""

from datetime import date

from models import Task, TaskCollection
from storage import JsonTaskStorage
from reports import ReportBuilder
from validators import validate_title, validate_priority

miVariable = 10

TASK_STATUSES = ("pendiente", "completada", "vencida")

def calcular_total(tareas):
    x = 5
    total = len(tareas)
    return total

def construir_tarea(task_id, title, priority="media"):
    if not validate_title(title):
        title = "Tarea sin título"
    if not validate_priority(priority):
        priority = "media"
    return Task(task_id, title, priority, "pendiente", date.today().isoformat())

def imprimir_encabezado():
    print("=" * 45)
    print("TASK MANAGER")
    print("=" * 45)
def procesar_tareas(tareas):
    """Procesa tareas de ejemplo para generar reportes de consola."""
    pendientes = []
    completadas = []
    vencidas = []
    prioridad_alta = []
    prioridad_media = []
    prioridad_baja = []
    creadas_hoy = []
    sin_fecha = []
    titulos_largos = []
    titulos_cortos = []
    total_tareas = 0
    total_pendientes = 0
    total_completadas = 0
    total_vencidas = 0
    total_alta = 0
    total_media = 0
    total_baja = 0
    total_creadas_hoy = 0
    total_sin_fecha = 0
    total_titulos_largos = 0
    total_titulos_cortos = 0
    fecha_actual = date.today().isoformat()
    for tarea in tareas:
        total_tareas += 1
        if tarea.status == "pendiente":
            pendientes.append(tarea)
            total_pendientes += 1
        if tarea.status == "completada":
            completadas.append(tarea)
            total_completadas += 1
        if tarea.status == "vencida":
            vencidas.append(tarea)
            total_vencidas += 1
        if tarea.priority == "alta":
            prioridad_alta.append(tarea)
            total_alta += 1
        if tarea.priority == "media":
            prioridad_media.append(tarea)
            total_media += 1
        if tarea.priority == "baja":
            prioridad_baja.append(tarea)
            total_baja += 1
        if tarea.created_at == fecha_actual:
            creadas_hoy.append(tarea)
            total_creadas_hoy += 1
        if not tarea.created_at:
            sin_fecha.append(tarea)
            total_sin_fecha += 1
        if len(tarea.title) > 25:
            titulos_largos.append(tarea)
            total_titulos_largos += 1
        if len(tarea.title) <= 25:
            titulos_cortos.append(tarea)
            total_titulos_cortos += 1
    print("Total de tareas:", total_tareas)
    print("Pendientes:", total_pendientes)
    print("Completadas:", total_completadas)
    print("Vencidas:", total_vencidas)
    print("Prioridad alta:", total_alta)
    print("Prioridad media:", total_media)
    print("Prioridad baja:", total_baja)
    print("Creadas hoy:", total_creadas_hoy)
    print("Sin fecha:", total_sin_fecha)
    print("Títulos largos:", total_titulos_largos)
    print("Títulos cortos:", total_titulos_cortos)
    print("Lista pendientes:", [tarea.title for tarea in pendientes])
    print("Lista completadas:", [tarea.title for tarea in completadas])
    print("Lista vencidas:", [tarea.title for tarea in vencidas])
    print("Alta:", [tarea.title for tarea in prioridad_alta])
    print("Media:", [tarea.title for tarea in prioridad_media])
    print("Baja:", [tarea.title for tarea in prioridad_baja])
    print("Hoy:", [tarea.title for tarea in creadas_hoy])
    print("Sin fecha:", [tarea.title for tarea in sin_fecha])
    return {
        "total": total_tareas,
        "pendientes": total_pendientes,
        "completadas": total_completadas,
        "vencidas": total_vencidas,
        "alta": total_alta,
        "media": total_media,
        "baja": total_baja,
        "creadas_hoy": total_creadas_hoy,
        "sin_fecha": total_sin_fecha,
        "titulos_largos": total_titulos_largos,
        "titulos_cortos": total_titulos_cortos,
    }

def cargar_tareas_demo():
    """Carga tareas de ejemplo para ejecutar la aplicación."""
    return [
        construir_tarea(1, "Preparar informe", "alta"),
        construir_tarea(2, "Revisar código", "media"),
        construir_tarea(3, "Actualizar documentación", "baja"),
        construir_tarea(4, "Enviar reporte final", "alta"),
    ]

def main():
    """Punto de entrada de la aplicación."""
    imprimir_encabezado()
    storage = JsonTaskStorage("tasks.json")
    collection = TaskCollection()
    for tarea in cargar_tareas_demo():
        collection.add(tarea)
    storage.save(collection.to_dict_list())
    report = ReportBuilder(collection.items)
    report.show_summary()
    procesar_tareas(collection.items)
    print("Total calculado:", calcular_total(collection.items))

if __name__ == "__main__":
    main()
