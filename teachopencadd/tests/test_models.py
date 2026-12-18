"""Unit tests for the talktorial path helpers."""

from pathlib import Path

from teachopencadd.cli import _find_or_fetch_talktorial
from teachopencadd.config import Settings
from teachopencadd.models import Talktorial

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_nb_file_prefers_localized_notebook(tmp_path):
    (tmp_path / "talktorial_zh.ipynb").write_text("{}", encoding="utf-8")
    (tmp_path / "talktorial.ipynb").write_text("{}", encoding="utf-8")

    talk = Talktorial(t_id="T001", directory=tmp_path)

    assert talk.nb_file.name == "talktorial_zh.ipynb"


def test_nb_file_falls_back_to_upstream_notebook(tmp_path):
    (tmp_path / "talktorial.ipynb").write_text("{}", encoding="utf-8")

    talk = Talktorial(t_id="T001", directory=tmp_path)

    assert talk.nb_file.name == "talktorial.ipynb"


def test_nb_file_defaults_to_localized_name(tmp_path):
    talk = Talktorial(t_id="T001", directory=tmp_path)

    assert talk.nb_file.name == "talktorial_zh.ipynb"


def test_req_file_points_to_requirements(tmp_path):
    talk = Talktorial(t_id="T001", directory=tmp_path)

    assert talk.req_file == tmp_path / "requirements.txt"


def test_find_local_talktorial_resolves_localized_notebook(monkeypatch):
    monkeypatch.chdir(REPO_ROOT)

    talk = _find_or_fetch_talktorial("T001", Settings())

    assert talk.nb_file.name == "talktorial_zh.ipynb"
    assert talk.nb_file.is_file()
    assert talk.req_file.is_file()
