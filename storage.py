"""Capa simple de persistencia en archivo JSON."""

import json
from pathlib import Path


class JsonTaskStorage:
    """Guarda y carga tareas en formato JSON."""

    def __init__(self, file_name):
        self.path = Path(file_name)

    def save(self, tasks):
        """Guarda una lista de tareas."""
        with self.path.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, ensure_ascii=False, indent=2)

    def load(self):
        """Carga las tareas existentes."""
        if not self.path.exists():
            return []
        with self.path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def clear(self):
        """Limpia el archivo de tareas."""
        self.save([])


def ensure_storage_file(file_name):
    """Garantiza que el archivo exista."""
    path = Path(file_name)
    if not path.exists():
        path.write_text("[]", encoding="utf-8")
    return path

def build_backup_name_1(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 1."""
    return f"{base_name}.backup.1.json"

def build_backup_name_2(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 2."""
    return f"{base_name}.backup.2.json"

def build_backup_name_3(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 3."""
    return f"{base_name}.backup.3.json"

def build_backup_name_4(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 4."""
    return f"{base_name}.backup.4.json"

def build_backup_name_5(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 5."""
    return f"{base_name}.backup.5.json"

def build_backup_name_6(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 6."""
    return f"{base_name}.backup.6.json"

def build_backup_name_7(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 7."""
    return f"{base_name}.backup.7.json"

def build_backup_name_8(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 8."""
    return f"{base_name}.backup.8.json"

def build_backup_name_9(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 9."""
    return f"{base_name}.backup.9.json"

def build_backup_name_10(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 10."""
    return f"{base_name}.backup.10.json"

def build_backup_name_11(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 11."""
    return f"{base_name}.backup.11.json"

def build_backup_name_12(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 12."""
    return f"{base_name}.backup.12.json"

def build_backup_name_13(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 13."""
    return f"{base_name}.backup.13.json"

def build_backup_name_14(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 14."""
    return f"{base_name}.backup.14.json"

def build_backup_name_15(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 15."""
    return f"{base_name}.backup.15.json"

def build_backup_name_16(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 16."""
    return f"{base_name}.backup.16.json"

def build_backup_name_17(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 17."""
    return f"{base_name}.backup.17.json"

def build_backup_name_18(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 18."""
    return f"{base_name}.backup.18.json"

def build_backup_name_19(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 19."""
    return f"{base_name}.backup.19.json"

def build_backup_name_20(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 20."""
    return f"{base_name}.backup.20.json"

def build_backup_name_21(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 21."""
    return f"{base_name}.backup.21.json"

def build_backup_name_22(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 22."""
    return f"{base_name}.backup.22.json"

def build_backup_name_23(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 23."""
    return f"{base_name}.backup.23.json"

def build_backup_name_24(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 24."""
    return f"{base_name}.backup.24.json"

def build_backup_name_25(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 25."""
    return f"{base_name}.backup.25.json"

def build_backup_name_26(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 26."""
    return f"{base_name}.backup.26.json"

def build_backup_name_27(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 27."""
    return f"{base_name}.backup.27.json"

def build_backup_name_28(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 28."""
    return f"{base_name}.backup.28.json"

def build_backup_name_29(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 29."""
    return f"{base_name}.backup.29.json"

def build_backup_name_30(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 30."""
    return f"{base_name}.backup.30.json"

def build_backup_name_31(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 31."""
    return f"{base_name}.backup.31.json"

def build_backup_name_32(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 32."""
    return f"{base_name}.backup.32.json"

def build_backup_name_33(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 33."""
    return f"{base_name}.backup.33.json"

def build_backup_name_34(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 34."""
    return f"{base_name}.backup.34.json"

def build_backup_name_35(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 35."""
    return f"{base_name}.backup.35.json"

def build_backup_name_36(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 36."""
    return f"{base_name}.backup.36.json"

def build_backup_name_37(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 37."""
    return f"{base_name}.backup.37.json"

def build_backup_name_38(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 38."""
    return f"{base_name}.backup.38.json"

def build_backup_name_39(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 39."""
    return f"{base_name}.backup.39.json"

def build_backup_name_40(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 40."""
    return f"{base_name}.backup.40.json"

def build_backup_name_41(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 41."""
    return f"{base_name}.backup.41.json"

def build_backup_name_42(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 42."""
    return f"{base_name}.backup.42.json"

def build_backup_name_43(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 43."""
    return f"{base_name}.backup.43.json"

def build_backup_name_44(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 44."""
    return f"{base_name}.backup.44.json"

def build_backup_name_45(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 45."""
    return f"{base_name}.backup.45.json"

def build_backup_name_46(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 46."""
    return f"{base_name}.backup.46.json"

def build_backup_name_47(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 47."""
    return f"{base_name}.backup.47.json"

def build_backup_name_48(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 48."""
    return f"{base_name}.backup.48.json"

def build_backup_name_49(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 49."""
    return f"{base_name}.backup.49.json"

def build_backup_name_50(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 50."""
    return f"{base_name}.backup.50.json"

def build_backup_name_51(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 51."""
    return f"{base_name}.backup.51.json"

def build_backup_name_52(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 52."""
    return f"{base_name}.backup.52.json"

def build_backup_name_53(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 53."""
    return f"{base_name}.backup.53.json"

def build_backup_name_54(base_name):
    """Genera un nombre de respaldo para el archivo. Variante 54."""
    return f"{base_name}.backup.54.json"
