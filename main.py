import csv
from pathlib import Path

from src.calculations import availability, mm1_metrics, mmn_metrics, rho, wait_exceedance
from src.loader import load_parameters


def main():
    path = Path(__file__).parent / "data" / "parameters.csv"
    queue, reliability = load_parameters(path)
    lam, mu = queue.lam, queue.mu
    print(f"λ = {lam:g} заявок/с, μ = {mu:g} заявок/с на процессор, "
          f"n = {queue.n}, D = {queue.deadline:g} с")
    print(f"MTBF = {reliability.mtbf:g} ч, MTTR = {reliability.mttr:g} ч")
    conclusions = []
    for n in dict.fromkeys((1, queue.n)):
        load = rho(lam, mu, n)
        stable = load < 1
        state = "устойчива" if stable else "неустойчива"
        print(f"\nM/M/{n}: ρ = {load:.4f}, система {state}.")
        conclusions.append(f"При числе процессоров {n} система {state}.")
        if not stable:
            print("Стационарные характеристики не определены.")
            continue
        values = mm1_metrics(lam, mu) if n == 1 else mmn_metrics(lam, mu, n)
        for key, unit in (("Wq", "с"), ("W", "с"), ("Lq", "заявки"), ("L", "заявки")):
            print(f"{key} = {values[key]:.6f} {unit}")
        if n == 1:
            print(f"Вероятность простоя P0 = {values['P0']:.6f}")
        print(f"Вероятность ожидания = {values['P_wait']:.6f}")
        tail = wait_exceedance(lam, mu, n, queue.deadline)
        print(f"P(Wq > {queue.deadline:g} с) = {tail:.6f}")
    ready = availability(reliability.mtbf, reliability.mttr)
    print(f"\nКоэффициент готовности A = {ready:.6f}")
    print("Выводы.", *conclusions, f"Система работоспособна {ready:.2%} времени.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error) as error:
        raise SystemExit(f"Ошибка входных данных: {error}") from None
