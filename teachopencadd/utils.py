"""
TeachOpenCADD 教程使用的辅助函数与常量。
"""

from pathlib import Path
import sys

try:
    from importlib.metadata import version as _get_version

    __version__ = _get_version("teachopencadd")
except Exception:
    __version__ = "0.0.0"


def seed_everything(seed=22):
    """设置 Python 与 NumPy 的随机数种子。"""
    import random
    import os
    import numpy as np

    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    np.random.seed(seed)


def show_pdf(pdf_url):
    """在 Notebook 中显示 PDF 查看器。

    Parameters
    ----------
    pdf_url : str
        PDF 文件的 URL。
    Notes
    -----
    可能需要点击 “File > Trust this notebook” 才能使用实时 PDF 预览。
    """
    from IPython.display import display, HTML

    display(
        HTML(
            f"""
    <iframe src="https://docs.google.com/viewer?url={pdf_url}&embedded=true"
        frameborder="0" webkitallowfullscreen mozallowfullscreen
        allowfullscreen width="900" height="600">
    </iframe>
    """
        )
    )


def pdbqt_to_pdbblock(pdbqt):
    """文件转换器。

    Parameters
    ----------
    pdbqt :
        pdbqt 文件。

    """
    lines = []
    with open(pdbqt) as f:
        for line in f:
            if line[:6] in ("ATOM  ", "HETATM"):
                lines.append(line[:67].strip())
    return "\n".join(lines)


def _greeting_string():
    """
    输出 TeachOpenCADD 问候语。

    Notes
    -----
    使用 https://manytools.org/hacker-tools/ascii-banner/（字体：Mini）生成。
    """

    message = f"""
 ___                _               _       _   _  
  |  _   _.  _ |_  / \ ._   _  ._  /   /\  | \ | \ 
  | (/_ (_| (_ | | \_/ |_) (/_ | | \_ /--\ |_/ |_/ 
                       |                           

    version {__version__}
    by @volkamerlab
    """

    return message


def _run_jlab_string(talktorials_dst_dir):
    """
    输出从工作区目录启动 JupyterLab 的命令。

    Parameters
    ----------
    talktorials_dst_dir : str or pathlib.Path
        包含各教程文件夹的目录路径。
    """

    talktorials_dst_dir = Path(talktorials_dst_dir)

    message = f"""
To start working with the talktorials in JupyterLab run:

    jupyter lab {talktorials_dst_dir}

Enjoy!
"""

    return message


def _talktorial_list_string(talktorials_dst_dir):
    """
    输出所有教程的列表。

    Parameters
    ----------
    talktorials_dst_dir : str or pathlib.Path
        包含各教程文件夹的目录路径。
    """

    talktorials_dst_dir = Path(talktorials_dst_dir)

    message = []

    if talktorials_dst_dir.is_dir():
        message.append("\nTalktorials available in your workspace:\n")
        for d in sorted(talktorials_dst_dir.glob("**/*")):
            if (d / "talktorial_zh.ipynb").exists() or (d / "talktorial.ipynb").exists():
                message.append(f"  - {d.name}")
        message = "\n".join(message)
        return message
    else:
        print(f"Could not find talktorials at expected location `{talktorials_dst_dir}`")
        sys.exit()
