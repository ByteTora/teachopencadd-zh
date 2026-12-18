安装
==========

本仓库是 TeachOpenCADD 的中文翻译版，包含 34 个可运行的中文 Jupyter
Notebook。推荐的本地运行方式是从 GitHub 克隆本仓库，使用仓库自带的
``teachopencadd`` 命令：它会为每个教程创建独立环境，安装该教程
``requirements.txt`` 中的依赖，并启动 Jupyter Notebook。

环境要求
------------------------------

- Python 3.10 或更高版本
- Git
- 能访问互联网（首次运行需要安装依赖，部分教程还会访问在线 API）
- ``uv``：用于纯 pip 依赖的教程创建虚拟环境（已包含在 ``pyproject.toml`` 的依赖中）
- ``micromamba``、``mamba`` 或 ``conda``：带 conda 依赖的教程（如 T015、T016、T018、T019）需要其中之一

从源码安装
------------------------------

1. 克隆仓库::

    git clone https://github.com/ByteTora/teachopencadd-zh.git
    cd teachopencadd-zh

2. 以可编辑模式安装::

    python -m pip install -e .

3. 查看可用教程::

    teachopencadd -l

4. 启动某一课（例如 T001）::

    teachopencadd T001

   首次运行会在 ``~/.teachopencadd_envs`` 下创建该教程的独立环境并安装依赖，随后启动 Jupyter Notebook。
   可用 ``-e`` 指定环境目录、``-t`` 在教程环境中运行 nbval 测试、``-h`` 查看全部选项。

直接使用 JupyterLab
------------------------------

如果你更希望自己管理环境，也可以在克隆仓库后直接打开教程目录::

    cd teachopencadd/教程
    jupyter lab

此时请根据各教程目录下的 ``requirements.txt`` 自行安装依赖。

在线运行
------------------------------

上游项目提供了在线文档和 Binder 环境（内容为英文）：

- `TeachOpenCADD 文档 <https://projects.volkamerlab.org/teachopencadd/>`_
- `Binder <https://mybinder.org/v2/gh/volkamerlab/TeachOpenCADD/master>`_

如果你需要 Jupyter Notebook 的入门介绍，请查看 :ref:`此处推荐的资源 <jupyter_tutorial>`。
