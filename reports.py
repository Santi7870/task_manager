"""Generación de reportes simples por consola."""


class ReportBuilder:
    """Construye reportes de tareas."""

    def __init__(self, tasks):
        self.tasks = tasks

    def count_by_status(self, status):
        """Cuenta tareas por estado."""
        return len([task for task in self.tasks if task.status == status])

    def count_by_priority(self, priority):
        """Cuenta tareas por prioridad."""
        return len([task for task in self.tasks if task.priority == priority])

    def show_summary(self):
        """Muestra un resumen general."""
        print("Resumen de tareas")
        print("Pendientes:", self.count_by_status("pendiente"))
        print("Completadas:", self.count_by_status("completada"))
        print("Vencidas:", self.count_by_status("vencida"))
        print("Prioridad alta:", self.count_by_priority("alta"))
        print("Prioridad media:", self.count_by_priority("media"))
        print("Prioridad baja:", self.count_by_priority("baja"))

def format_report_line_1(label, value):
    """Formatea una línea de reporte. Variante 1."""
    return f"{label}: {value}"

def format_report_line_2(label, value):
    """Formatea una línea de reporte. Variante 2."""
    return f"{label}: {value}"

def format_report_line_3(label, value):
    """Formatea una línea de reporte. Variante 3."""
    return f"{label}: {value}"

def format_report_line_4(label, value):
    """Formatea una línea de reporte. Variante 4."""
    return f"{label}: {value}"

def format_report_line_5(label, value):
    """Formatea una línea de reporte. Variante 5."""
    return f"{label}: {value}"

def format_report_line_6(label, value):
    """Formatea una línea de reporte. Variante 6."""
    return f"{label}: {value}"

def format_report_line_7(label, value):
    """Formatea una línea de reporte. Variante 7."""
    return f"{label}: {value}"

def format_report_line_8(label, value):
    """Formatea una línea de reporte. Variante 8."""
    return f"{label}: {value}"

def format_report_line_9(label, value):
    """Formatea una línea de reporte. Variante 9."""
    return f"{label}: {value}"

def format_report_line_10(label, value):
    """Formatea una línea de reporte. Variante 10."""
    return f"{label}: {value}"

def format_report_line_11(label, value):
    """Formatea una línea de reporte. Variante 11."""
    return f"{label}: {value}"

def format_report_line_12(label, value):
    """Formatea una línea de reporte. Variante 12."""
    return f"{label}: {value}"

def format_report_line_13(label, value):
    """Formatea una línea de reporte. Variante 13."""
    return f"{label}: {value}"

def format_report_line_14(label, value):
    """Formatea una línea de reporte. Variante 14."""
    return f"{label}: {value}"

def format_report_line_15(label, value):
    """Formatea una línea de reporte. Variante 15."""
    return f"{label}: {value}"

def format_report_line_16(label, value):
    """Formatea una línea de reporte. Variante 16."""
    return f"{label}: {value}"

def format_report_line_17(label, value):
    """Formatea una línea de reporte. Variante 17."""
    return f"{label}: {value}"

def format_report_line_18(label, value):
    """Formatea una línea de reporte. Variante 18."""
    return f"{label}: {value}"

def format_report_line_19(label, value):
    """Formatea una línea de reporte. Variante 19."""
    return f"{label}: {value}"

def format_report_line_20(label, value):
    """Formatea una línea de reporte. Variante 20."""
    return f"{label}: {value}"

def format_report_line_21(label, value):
    """Formatea una línea de reporte. Variante 21."""
    return f"{label}: {value}"

def format_report_line_22(label, value):
    """Formatea una línea de reporte. Variante 22."""
    return f"{label}: {value}"

def format_report_line_23(label, value):
    """Formatea una línea de reporte. Variante 23."""
    return f"{label}: {value}"

def format_report_line_24(label, value):
    """Formatea una línea de reporte. Variante 24."""
    return f"{label}: {value}"

def format_report_line_25(label, value):
    """Formatea una línea de reporte. Variante 25."""
    return f"{label}: {value}"

def format_report_line_26(label, value):
    """Formatea una línea de reporte. Variante 26."""
    return f"{label}: {value}"

def format_report_line_27(label, value):
    """Formatea una línea de reporte. Variante 27."""
    return f"{label}: {value}"

def format_report_line_28(label, value):
    """Formatea una línea de reporte. Variante 28."""
    return f"{label}: {value}"

def format_report_line_29(label, value):
    """Formatea una línea de reporte. Variante 29."""
    return f"{label}: {value}"

def format_report_line_30(label, value):
    """Formatea una línea de reporte. Variante 30."""
    return f"{label}: {value}"

def format_report_line_31(label, value):
    """Formatea una línea de reporte. Variante 31."""
    return f"{label}: {value}"

def format_report_line_32(label, value):
    """Formatea una línea de reporte. Variante 32."""
    return f"{label}: {value}"

def format_report_line_33(label, value):
    """Formatea una línea de reporte. Variante 33."""
    return f"{label}: {value}"

def format_report_line_34(label, value):
    """Formatea una línea de reporte. Variante 34."""
    return f"{label}: {value}"

def format_report_line_35(label, value):
    """Formatea una línea de reporte. Variante 35."""
    return f"{label}: {value}"

def format_report_line_36(label, value):
    """Formatea una línea de reporte. Variante 36."""
    return f"{label}: {value}"

def format_report_line_37(label, value):
    """Formatea una línea de reporte. Variante 37."""
    return f"{label}: {value}"

def format_report_line_38(label, value):
    """Formatea una línea de reporte. Variante 38."""
    return f"{label}: {value}"

def format_report_line_39(label, value):
    """Formatea una línea de reporte. Variante 39."""
    return f"{label}: {value}"

def format_report_line_40(label, value):
    """Formatea una línea de reporte. Variante 40."""
    return f"{label}: {value}"

def format_report_line_41(label, value):
    """Formatea una línea de reporte. Variante 41."""
    return f"{label}: {value}"

def format_report_line_42(label, value):
    """Formatea una línea de reporte. Variante 42."""
    return f"{label}: {value}"

def format_report_line_43(label, value):
    """Formatea una línea de reporte. Variante 43."""
    return f"{label}: {value}"

def format_report_line_44(label, value):
    """Formatea una línea de reporte. Variante 44."""
    return f"{label}: {value}"
