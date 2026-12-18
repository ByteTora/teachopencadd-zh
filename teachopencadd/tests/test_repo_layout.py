"""Consistency checks for the localized tutorial tree and docs links."""

import json
import re
from pathlib import Path
from urllib.parse import unquote

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
TUTORIALS_DIR = REPO_ROOT / "teachopencadd" / "教程"
NBLINK_DIR = REPO_ROOT / "docs" / "talktorials"

_IMAGE_MD_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
_IMAGE_HTML_RE = re.compile(r"<img[^>]+src=[\"']([^\"']+)")
_DATA_REF_RE = re.compile(r"DATA\s*/\s*f?[\"']([^\"']+)[\"']")

# 这些文件由 notebook 本身在运行时生成，因此仓库中一开始并不存在。
_GENERATED_DATA = {
    "T011_在线API网络服务查询": {"_tmp", "kinhub.csv", "video.mp4"},
    "T014_结合位点检测": {"_tmp"},
    "T015_蛋白质-配体对接": {
        "docking_poses.sdf",
        "ligand.pdbqt",
        "protein.pdb",
        "protein.pdbqt",
    },
    "T018_自动化CADD流程": {"Outputs", "PipelineInputData_Project2.csv"},
    "T019_分子动力学模拟": {"topology.pdb", "trajectory.xtc"},
    "T022_基于配体的神经网络筛选": {"best_weights.weights.h5"},
    "T038_蛋白质-配体相互作用预测": {"resources"},
}


def _tutorial_dirs():
    return [
        path
        for path in sorted(TUTORIALS_DIR.iterdir())
        if path.is_dir() and re.match(r"T\d{3}_", path.name)
    ]


def test_all_tutorials_have_requirements_and_notebook():
    dirs = _tutorial_dirs()

    assert len(dirs) == 35
    for directory in dirs:
        assert (directory / "requirements.txt").is_file(), (
            f"{directory.name} 缺少 requirements.txt"
        )
        # T000 是模板目录，没有 notebook。
        if not directory.name.startswith("T000_"):
            assert (directory / "talktorial_zh.ipynb").is_file(), (
                f"{directory.name} 缺少 talktorial_zh.ipynb"
            )


@pytest.mark.parametrize("talktorial_dir", _tutorial_dirs(), ids=lambda p: p.name[:4])
def test_markdown_image_references_exist(talktorial_dir):
    notebook = talktorial_dir / "talktorial_zh.ipynb"
    if not notebook.exists():
        pytest.skip("模板目录没有 notebook")

    data = json.loads(notebook.read_text(encoding="utf-8"))
    missing = []
    for cell in data["cells"]:
        if cell["cell_type"] != "markdown":
            continue
        source = "".join(cell["source"])
        targets = _IMAGE_MD_RE.findall(source) + _IMAGE_HTML_RE.findall(source)
        for target in targets:
            if target.startswith(("http://", "https://", "data:", "attachment:")):
                continue
            local = talktorial_dir / unquote(target.split("#")[0])
            if not local.exists():
                missing.append(target)

    assert missing == [], f"{talktorial_dir.name} 引用了不存在的图片: {missing}"


def test_all_nblink_targets_exist():
    nblinks = sorted(NBLINK_DIR.glob("*.nblink"))

    assert len(nblinks) == 34
    for nblink in nblinks:
        data = json.loads(nblink.read_text(encoding="utf-8"))
        target = (nblink.parent / data["path"]).resolve()
        assert target.is_file(), f"{nblink.name} 指向不存在的文件: {target}"
        for media in data.get("extra-media", []):
            assert (nblink.parent / media).resolve().exists(), (
                f"{nblink.name} 指向不存在的 media: {media}"
            )


@pytest.mark.parametrize("talktorial_dir", _tutorial_dirs(), ids=lambda p: p.name[:4])
def test_data_file_references_exist(talktorial_dir):
    notebook = talktorial_dir / "talktorial_zh.ipynb"
    if not notebook.exists():
        pytest.skip("模板目录没有 notebook")

    data = json.loads(notebook.read_text(encoding="utf-8"))
    refs = set()
    for cell in data["cells"]:
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell["source"])
        refs.update(_DATA_REF_RE.findall(source))
        refs.update(re.findall(r"[\"'](?:data|images)/([^\"']+)[\"']", source))

    allowed = _GENERATED_DATA.get(talktorial_dir.name, set())
    missing = []
    for ref in sorted(refs):
        if "{" in ref or ref.endswith("/"):
            continue
        candidate = talktorial_dir / (ref if "/" in ref else f"data/{ref}")
        if not candidate.exists() and ref not in allowed:
            missing.append(ref)

    assert missing == [], f"{talktorial_dir.name} 引用了缺失的数据文件: {missing}"
