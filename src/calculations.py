from math import exp

from .models import QueueParameters, ReliabilityParameters, check_number


def rho(lam, mu, n):
    QueueParameters(lam, mu, n, 0)
    return lam / (n * mu)


def mm1_metrics(lam, mu):
    load = rho(lam, mu, 1)
    if load >= 1:
        raise ValueError("M/M/1 неустойчива")
    w = 1 / (mu - lam)
    wq = w - 1 / mu
    return {"W": w, "Wq": wq, "L": lam * w, "Lq": lam * wq,
            "P0": 1 - load, "P_wait": load}


def erlang_c(lam, mu, n):
    load = rho(lam, mu, n)
    if load >= 1:
        raise ValueError(f"M/M/{n} неустойчива")
    if lam == 0:
        return 0.0
    a = lam / mu
    # Делим сумму на её последний член a^k/k!, чтобы не вычислять факториалы.
    scaled_sum = 1.0
    for k in range(1, n):
        scaled_sum = 1 + scaled_sum * (k / a)
    return 1 / (1 + scaled_sum * (n / a) * (1 - load))


def mmn_metrics(lam, mu, n):
    p_wait = erlang_c(lam, mu, n)
    wq = p_wait / (n * mu - lam)
    w = wq + 1 / mu
    return {"W": w, "Wq": wq, "L": lam * w, "Lq": lam * wq, "P_wait": p_wait}


def wait_exceedance(lam, mu, n, deadline):
    check_number(deadline, "D")
    p_wait = erlang_c(lam, mu, n)
    return p_wait * exp(-(n * mu - lam) * deadline)


def availability(mtbf, mttr):
    ReliabilityParameters(mtbf, mttr)
    return mtbf / (mtbf + mttr)
