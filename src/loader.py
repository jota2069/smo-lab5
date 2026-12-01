import csv

from .models import QueueParameters, ReliabilityParameters


def load_parameters(path):
    fields = {"lam_per_s", "mu_per_s_per_cpu", "n", "mtbf_h", "mttr_h", "deadline_s"}
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        header = reader.fieldnames or []
        if set(header) != fields or len(header) != len(fields):
            raise ValueError("Проверьте названия столбцов CSV и единицы измерения")
        rows = list(reader)
    if len(rows) != 1:
        raise ValueError("CSV должен содержать одну строку параметров")
    row = rows[0]
    if None in row or not all(row.values()):
        raise ValueError("Неверное количество или пустое значение полей CSV")
    queue = QueueParameters(float(row["lam_per_s"]), float(row["mu_per_s_per_cpu"]),
                            int(row["n"]), float(row["deadline_s"]))
    return queue, ReliabilityParameters(float(row["mtbf_h"]), float(row["mttr_h"]))
