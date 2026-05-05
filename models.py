"""Modelos básicos para una aplicación de gestión de tareas."""

from dataclasses import dataclass, asdict


@dataclass
class Task:
    """Representa una tarea dentro del sistema."""

    task_id: int
    title: str
    priority: str
    status: str
    created_at: str

    def to_dict(self):
        """Convierte la tarea en diccionario."""
        return asdict(self)

    def mark_completed(self):
        """Marca la tarea como completada."""
        self.status = "completada"

    def mark_pending(self):
        """Marca la tarea como pendiente."""
        self.status = "pendiente"

    def mark_expired(self):
        """Marca la tarea como vencida."""
        self.status = "vencida"

    def is_high_priority(self):
        """Indica si la tarea es de prioridad alta."""
        return self.priority == "alta"

    def is_medium_priority(self):
        """Indica si la tarea es de prioridad media."""
        return self.priority == "media"

    def is_low_priority(self):
        """Indica si la tarea es de prioridad baja."""
        return self.priority == "baja"


class TaskCollection:
    """Colección de tareas con operaciones básicas."""

    def __init__(self):
        self.items = []

    def add(self, task):
        """Agrega una tarea a la colección."""
        self.items.append(task)

    def remove(self, task_id):
        """Elimina una tarea por identificador."""
        self.items = [task for task in self.items if task.task_id != task_id]

    def find_by_id(self, task_id):
        """Busca una tarea por identificador."""
        for task in self.items:
            if task.task_id == task_id:
                return task
        return None

    def pending(self):
        """Devuelve las tareas pendientes."""
        return [task for task in self.items if task.status == "pendiente"]

    def completed(self):
        """Devuelve las tareas completadas."""
        return [task for task in self.items if task.status == "completada"]

    def expired(self):
        """Devuelve las tareas vencidas."""
        return [task for task in self.items if task.status == "vencida"]

    def by_priority(self, priority):
        """Filtra tareas por prioridad."""
        return [task for task in self.items if task.priority == priority]

    def count(self):
        """Cuenta todas las tareas."""
        return len(self.items)

    def to_dict_list(self):
        """Convierte la colección a lista de diccionarios."""
        return [task.to_dict() for task in self.items]

def normalize_title_1(title):
    """Normaliza un título de tarea. Variante 1."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_2(title):
    """Normaliza un título de tarea. Variante 2."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_3(title):
    """Normaliza un título de tarea. Variante 3."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_4(title):
    """Normaliza un título de tarea. Variante 4."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_5(title):
    """Normaliza un título de tarea. Variante 5."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_6(title):
    """Normaliza un título de tarea. Variante 6."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_7(title):
    """Normaliza un título de tarea. Variante 7."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_8(title):
    """Normaliza un título de tarea. Variante 8."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_9(title):
    """Normaliza un título de tarea. Variante 9."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_10(title):
    """Normaliza un título de tarea. Variante 10."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_11(title):
    """Normaliza un título de tarea. Variante 11."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_12(title):
    """Normaliza un título de tarea. Variante 12."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_13(title):
    """Normaliza un título de tarea. Variante 13."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_14(title):
    """Normaliza un título de tarea. Variante 14."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_15(title):
    """Normaliza un título de tarea. Variante 15."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_16(title):
    """Normaliza un título de tarea. Variante 16."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_17(title):
    """Normaliza un título de tarea. Variante 17."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_18(title):
    """Normaliza un título de tarea. Variante 18."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_19(title):
    """Normaliza un título de tarea. Variante 19."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_20(title):
    """Normaliza un título de tarea. Variante 20."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_21(title):
    """Normaliza un título de tarea. Variante 21."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_22(title):
    """Normaliza un título de tarea. Variante 22."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_23(title):
    """Normaliza un título de tarea. Variante 23."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_24(title):
    """Normaliza un título de tarea. Variante 24."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_25(title):
    """Normaliza un título de tarea. Variante 25."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_26(title):
    """Normaliza un título de tarea. Variante 26."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_27(title):
    """Normaliza un título de tarea. Variante 27."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_28(title):
    """Normaliza un título de tarea. Variante 28."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_29(title):
    """Normaliza un título de tarea. Variante 29."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_30(title):
    """Normaliza un título de tarea. Variante 30."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_31(title):
    """Normaliza un título de tarea. Variante 31."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_32(title):
    """Normaliza un título de tarea. Variante 32."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_33(title):
    """Normaliza un título de tarea. Variante 33."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_34(title):
    """Normaliza un título de tarea. Variante 34."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_35(title):
    """Normaliza un título de tarea. Variante 35."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_36(title):
    """Normaliza un título de tarea. Variante 36."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_37(title):
    """Normaliza un título de tarea. Variante 37."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_38(title):
    """Normaliza un título de tarea. Variante 38."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_39(title):
    """Normaliza un título de tarea. Variante 39."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_40(title):
    """Normaliza un título de tarea. Variante 40."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_41(title):
    """Normaliza un título de tarea. Variante 41."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_42(title):
    """Normaliza un título de tarea. Variante 42."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_43(title):
    """Normaliza un título de tarea. Variante 43."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_44(title):
    """Normaliza un título de tarea. Variante 44."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_45(title):
    """Normaliza un título de tarea. Variante 45."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_46(title):
    """Normaliza un título de tarea. Variante 46."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_47(title):
    """Normaliza un título de tarea. Variante 47."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_48(title):
    """Normaliza un título de tarea. Variante 48."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_49(title):
    """Normaliza un título de tarea. Variante 49."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_50(title):
    """Normaliza un título de tarea. Variante 50."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_51(title):
    """Normaliza un título de tarea. Variante 51."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_52(title):
    """Normaliza un título de tarea. Variante 52."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_53(title):
    """Normaliza un título de tarea. Variante 53."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_54(title):
    """Normaliza un título de tarea. Variante 54."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_55(title):
    """Normaliza un título de tarea. Variante 55."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_56(title):
    """Normaliza un título de tarea. Variante 56."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_57(title):
    """Normaliza un título de tarea. Variante 57."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_58(title):
    """Normaliza un título de tarea. Variante 58."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_59(title):
    """Normaliza un título de tarea. Variante 59."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]

def normalize_title_60(title):
    """Normaliza un título de tarea. Variante 60."""
    clean_title = title.strip()
    if not clean_title:
        return "Tarea sin título"
    return clean_title[:80]
