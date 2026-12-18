用户指南
==========


本地运行
-----------

.. note::

    要在本机搭建项目，请按以下步骤操作：

1. **安装 TeachOpenCADD：**
   打开终端并克隆本仓库：

   .. code-block:: bash

      git clone https://github.com/ByteTora/teachopencadd-zh.git
      cd teachopencadd-zh
      python -m pip install -e .

2. **运行 Notebook：**
   运行以下命令：

   .. code-block:: bash

       teachopencadd 1

   这里 ``1`` 是待运行教程的 ID。首次运行某个 Notebook 时可能需要几分钟：
   系统会为教程创建独立环境并安装所有必要的 Python 包，你可以在终端中查看进度日志；
   随后 Notebook 会在浏览器中启动。
