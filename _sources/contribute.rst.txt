面向贡献者
================

欢迎通过请求新主题、提出想法或参与开发来为本项目做贡献！

- 在本仓库的 `GitHub Issues <https://github.com/ByteTora/teachopencadd-zh/issues>`_ 中提问、报告问题或提出建议
- 提交新 talktorials（参见 `提交新 talktorials`_）
- 通过修复 bug 或扩展内容来更新现有 talktorials（参见 `更新 talktorials`_）
- 帮助我们维护中文版教程（参见 `维护 talktorials`_）

本指南基于上游 TeachOpenCADD 的贡献流程改写，路径与命令均针对本中文仓库。


提交新 talktorials
--------------------------

这是一份如何提交新 talktorials 的分步指南。

1. Fork 仓库：https://github.com/ByteTora/teachopencadd-zh

2. 在本仓库的 issue 中告知我们你计划编写的 talktorial 索引（我们的 notebook 以 T001、T002、… 编号，当前新编号可从 T039 起）。

3. Clone 你的 fork::

    git clone git@github.com:your-github-name/teachopencadd-zh.git

4. 进入 clone/下载后的 ``teachopencadd-zh`` 文件夹::

    cd teachopencadd-zh

5. 检出一个新分支，用你的姓名缩写、talktorial 索引和简短标题命名（例如 ``ab-t099-molecular-fingerprints``）::

    git checkout -b ab-t099-molecular-fingerprints

6. 安装依赖并验证环境::

    # 创建开发环境（可选）
    mamba env create -f devtools/test_env.yml -n toc-dev
    conda activate toc-dev

    # 以可编辑模式安装仓库
    python -m pip install -e .

    # 可选：启动 JupyterLab 查看教程
    jupyter lab

7. 使用你的 talktorial 索引和短名复制模板文件夹（此处以 ``T099_分子指纹`` 为例）::

    cp -r teachopencadd/教程/T000_template/ teachopencadd/教程/T099_分子指纹

8. 将所有 ``T000_template`` 或 "T000 · 教程主题标题" 实例替换为你的 talktorial 索引和标题。

   a. ``T099_分子指纹/talktorial_zh.ipynb`` 是中文 talktorial 模板（`参见此处 <https://github.com/ByteTora/teachopencadd-zh/blob/main/teachopencadd/教程/T000_template/talktorial_zh.ipynb>`_），你在其中开发你的新 talktorial。开始前请通读该模板，因为它包含大量关于内容和风格要求的信息。

   b. 请同步更新 ``T099_分子指纹/README.md``，说明教程目标、内容列表和参考文献。可参考其他教程 README 的写法。

   c. 顾名思义，文件夹 ``T099_分子指纹/data/`` 和 ``T099_分子指纹/images/`` 可用于存储输入/输出数据和图片。只要可能，请避免添加文件，改为通过 URL 获取数据/图片。有疑问时请询问我们。

   d. 请在 ``T099_分子指纹/requirements.txt`` 中列出该教程的 Python 依赖（用 ``#python=3.12`` 指定 Python 版本；含 conda 依赖时在行尾加 ``# conda``）。CLI 会据此为教程创建独立环境。

9. 将你的新 talktorial 文件夹骨架推送（push）到你的 GitHub 仓库（将 ``T099_分子指纹`` 和 ``ab-t099-molecular-fingerprints`` 替换为你自己的）::

    # Add folder
    git add teachopencadd/教程/T099_分子指纹/
    # Commit changes
    git commit -m "T099: Add talktorial folder skeleton"
    # Push changes
    git push origin ab-t099-molecular-fingerprints

10. 创建拉取请求（PR）：

    a. 前往你的 fork ``https://github.com/your-github-name/teachopencadd-zh/pulls`` 并点击 "New pull request"。

    b. 选择以下内容：

       - ``base repository: ByteTora/teachopencadd-zh`` 且 ``base: main``

       - ``head repository: your-github-name/teachopencadd-zh`` 且 ``compare: ab-t099-molecular-fingerprints``

    c. 点击 "Create pull request"。

    d. 当 PR 描述窗口打开时，请参考 `.github/PULL_REQUEST_TEMPLATE 下的模板 <https://github.com/ByteTora/teachopencadd-zh/blob/main/.github/PULL_REQUEST_TEMPLATE.md>`_。

11. 通读 PR 描述中的待办事项，如有疑问请与我们沟通。注意：许多条目与我们的维护工作有关（更多细节见 `维护 talktorials`_）。

12. 开始开发你的 talktorials。按照**第 9 步**的流程将你的改动添加到 PR 中。

13. 如需帮助或准备好进行 PR 评审时，请在 PR 中 @ 我们。谢谢！


更新 talktorials
--------------------

这是一份如何更新现有 talktorials 的分步指南。

如果你在某个 talktorial 中发现错误，或希望扩展其中某个 talktorial 的内容，请遵循以下步骤（示例：更新 talktorial ``T002_化合物ADME``）：

1. 按照 `提交新 talktorials`_ 中的**第 1-5 步**，fork 并 clone ``teachopencadd-zh`` 仓库，并检出一个新分支。其中**第 2 步**指的是你希望更新的 talktorial 的索引（例如 ``T002_化合物ADME``），而你的新分支应取一个描述性名称（例如 ``ab-t002-extend-adme-theory``）。

2. 按照 `提交新 talktorials`_ 中的**第 6 步**设置环境。

3. 将你的新分支推送到你的 GitHub 仓库（将 ``T002_化合物ADME`` 和 ``ab-t002-extend-adme-theory`` 替换为你自己的）::

    # Add folder
    git add teachopencadd/教程/T002_化合物ADME/
    # Commit changes
    git commit -m "T002: Extend ADME theory"
    # Push changes
    git push origin ab-t002-extend-adme-theory

4. 按照 `提交新 talktorials`_ 中的**第 10 和第 11 步**创建 PR。某些 PR 条目可能不适用于你的情况，请使用 ``~``（例如 ``~some bullet point~``）将其删除线标出。

5. 如需帮助或准备好进行 PR 评审时，请在 PR 中 @ 我们。谢谢！


维护 talktorials
-----------------------

这是关于本中文仓库维护工作的一份概览。

- 每个教程的依赖都写在各自目录的 ``requirements.txt`` 中；``teachopencadd`` 命令会按需为教程创建独立环境。

- 我们的 CI 配置位于 `.github/workflows/ci.yml <https://github.com/ByteTora/teachopencadd-zh/blob/main/.github/workflows/ci.yml>`_：

  - 运行 ``python -m pytest teachopencadd/tests/ -v``，检查 CLI、教程布局、Markdown 图片、数据引用以及 docs 的 nblink 目标；
  - 检查 ``teachopencadd -h`` 与 ``teachopencadd -l`` 是否可用。

- 文档工作流位于 `.github/workflows/docs.yml <https://github.com/ByteTora/teachopencadd-zh/blob/main/.github/workflows/docs.yml>`_：

  - 安装 Sphinx 依赖并执行 ``make html``；
  - 构建成功后把文档部署到 ``gh-pages`` 分支（需要仓库启用 GitHub Pages 才能对外访问）。

- 翻译时请保留原有的 Markdown 结构（标题层级、列表、公式、图片、链接）。修改 notebook 后请运行测试并检查链接。

- 如果翻译内容基于上游英文版本的更新，请注明对应的上游提交或版本，便于后续同步。

- 上游邮件列表、讨论和 conda 发布流程仍可参考 `上游 TeachOpenCADD 仓库 <https://github.com/volkamerlab/teachopencadd>`_ 的说明；本中文仓库不作为上游 conda 包的发布源。
