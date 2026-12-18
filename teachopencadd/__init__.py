"""
TeachOpenCADD 是一个 Jupyter Notebook 合集，
用于帮助学习或教授计算机辅助药物设计（CADD）概念。

Notebook 本身位于 ``教程/`` 目录下。
"""

from .config import Settings, settings
from .exceptions import TeachOpenCADDError

try:
    from importlib.metadata import version as _get_version

    __version__ = _get_version("teachopencadd")
except Exception:
    __version__ = "0.0.0"

__all__ = ["Settings", "settings", "TeachOpenCADDError"]
