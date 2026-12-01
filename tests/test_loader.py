from pathlib import Path

import pytest

from src.loader import load_parameters
from src.models import QueueParameters, ReliabilityParameters


DATA = Path(__file__).resolve().parents[1] / "data" / "parameters.csv"
HEADER = "lam_per_s,mu_per_s_per_cpu,n,mtbf_h,mttr_h,deadline_s"
ROW = "8,5,2,1488,7,0.5"


def test_variant_file():
    assert load_parameters(DATA) == (
        QueueParameters(8, 5, 2, 0.5), ReliabilityParameters(1488, 7))


@pytest.mark.parametrize("header,rows", [
    (HEADER.replace("deadline_s", "deadline_ms"), [ROW]),
    (HEADER + ",n", [ROW + ",2"]),
    (HEADER, []), (HEADER, [ROW, ROW]), (HEADER, [ROW + ",2"]),
    (HEADER, ["8,5,2,1488,7"]), (HEADER, ["8,5,2,1488,7,"]),
    (HEADER, ["8,5,2.5,1488,7,0.5"]), (HEADER, ["8,5,2,1488,-7,0.5"]),
    (HEADER, ["abc,5,2,1488,7,0.5"]),
])
def test_invalid_csv(tmp_path, header, rows):
    path = tmp_path / "parameters.csv"
    path.write_text("\n".join([header, *rows]), encoding="utf-8")
    with pytest.raises(ValueError):
        load_parameters(path)
