from dataclasses import dataclass
from math import isfinite


def check_number(value, name, *, positive=False):
    if not isinstance(value, (int, float)) or isinstance(value, bool) or not isfinite(value):
        raise ValueError(f"{name}: требуется конечное число")
    if value < 0 or (positive and value == 0):
        raise ValueError(f"{name}: значение вне допустимого диапазона")


@dataclass(frozen=True)
class QueueParameters:
    lam: float
    mu: float
    n: int
    deadline: float

    def __post_init__(self):
        check_number(self.lam, "λ")
        check_number(self.mu, "μ", positive=True)
        if type(self.n) is not int or self.n < 1:
            raise ValueError("n должно быть положительным целым числом")
        check_number(self.deadline, "D")


@dataclass(frozen=True)
class ReliabilityParameters:
    mtbf: float
    mttr: float

    def __post_init__(self):
        check_number(self.mtbf, "MTBF", positive=True)
        check_number(self.mttr, "MTTR")
