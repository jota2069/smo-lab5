from math import e

import pytest

from src.calculations import availability, erlang_c, mm1_metrics, mmn_metrics, rho, wait_exceedance


def test_processor_pool():
    assert rho(8, 5, 2) == pytest.approx(0.8)
    assert erlang_c(8, 5, 2) == pytest.approx(32 / 45)
    assert mmn_metrics(8, 5, 2) == pytest.approx(
        {"Wq": 16 / 45, "W": 5 / 9, "Lq": 128 / 45, "L": 40 / 9, "P_wait": 32 / 45})
    assert wait_exceedance(8, 5, 2, 0.5) == pytest.approx(32 / (45 * e))


def test_stable_single_processor():
    values = mm1_metrics(3, 5)
    assert values == pytest.approx(
        {"Wq": 0.3, "W": 0.5, "Lq": 0.9, "L": 1.5, "P0": 0.4, "P_wait": 0.6})
    assert wait_exceedance(3, 5, 1, 0.5) == pytest.approx(0.6 / e)


@pytest.mark.parametrize("lam,n", [(8, 1), (5, 1), (10, 2), (11, 2)])
def test_unstable(lam, n):
    assert rho(lam, 5, n) >= 1
    with pytest.raises(ValueError):
        mmn_metrics(lam, 5, n)
    with pytest.raises(ValueError):
        wait_exceedance(lam, 5, n, 0.5)
    if n == 1:
        with pytest.raises(ValueError):
            mm1_metrics(lam, 5)


def test_empty_queue_and_zero_deadline():
    assert mmn_metrics(0, 5, 2) == {"W": 0.2, "Wq": 0, "L": 0, "Lq": 0, "P_wait": 0}
    assert wait_exceedance(8, 5, 2, 0) == pytest.approx(32 / 45)


def test_availability():
    assert availability(1488, 7) == pytest.approx(1488 / 1495)
    assert availability(1488, 0) == 1


@pytest.mark.parametrize("args", [(-1, 5, 2), (8, 0, 2), (8, 5, 0), (8, 5, 1.5),
                                  (float("nan"), 5, 2), (8, float("inf"), 2)])
def test_invalid_queue(args):
    with pytest.raises(ValueError):
        rho(*args)


@pytest.mark.parametrize("args", [(0, 7), (1488, -1)])
def test_invalid_reliability(args):
    with pytest.raises(ValueError):
        availability(*args)


def test_negative_deadline():
    with pytest.raises(ValueError):
        wait_exceedance(8, 5, 2, -1)
