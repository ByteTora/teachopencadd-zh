# 动手学CADD(TeachOpenCADD)


使用开源工具包和数据的计算机辅助药物设计(CADD)教学平台

![TOC](https://img.shields.io/badge/Project-TeachOpenCADD-pink)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.1486226.svg)](https://doi.org/10.5281/zenodo.1486226)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![CI](https://github.com/ByteTora/teachopencadd-zh/actions/workflows/ci.yml/badge.svg)](https://github.com/ByteTora/teachopencadd-zh/actions/workflows/ci.yml)
[![Docs](https://github.com/ByteTora/teachopencadd-zh/actions/workflows/docs.yml/badge.svg)](https://github.com/ByteTora/teachopencadd-zh/actions/workflows/docs.yml)


> 如果您在出版物中使用了 TeachOpenCADD，请[引用](https://bytetora.github.io/teachopencadd-zh/citation.html)我们！
> 如果您在课堂上使用了 TeachOpenCADD，请包含一个链接回到我们的代码库。
<!-- markdown-link-check-disable-next-line -->
>无论哪种情况，请[star](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars)那些您认为对您的学习或教学活动有用的代码库（并告诉您的学生也给它们点赞😄）。



## PDF 教材

四册《动手学CADD》PDF 已整理完成，覆盖全部 34 篇教程，共 693 页。每册带独立封面、目录、页码和 PDF 书签；公式、代码、表格与 Notebook 保存输出均已保留，适合离线阅读、课堂使用或直接打印。

<p align="center">
  <img src="docs/_static/images/pdf-books/covers.png" alt="《动手学CADD》四册 PDF 封面" width="740">
</p>

| 分册 | 主题 | 篇数 | 页数 | PDF |
| :---: | --- | ---: | ---: | :---: |
| 第 1 册 | 基于配体的化学信息学 | 10 | 179 | [查看 / 下载](pdf/动手学CADD_第1册_基于配体的化学信息学.pdf) |
| 第 2 册 | 结构生物学 | 12 | 291 | [查看 / 下载](pdf/动手学CADD_第2册_结构生物学.pdf) |
| 第 3 册 | 激酶相似性 | 6 | 92 | [查看 / 下载](pdf/动手学CADD_第3册_激酶相似性.pdf) |
| 第 4 册 | 深度学习 | 6 | 131 | [查看 / 下载](pdf/动手学CADD_第4册_深度学习.pdf) |

<p align="center">
  <img src="docs/_static/images/pdf-books/interior.png" alt="PDF 内页示例：目录与页码、公式与图注、结构生物学图版、图神经网络图版" width="700">
  <br>
  <sub>内页示例：目录与页码 · 公式与图注 · 结构生物学图版 · 图神经网络图版</sub>
</p>

- 四册共 34 篇教程、693 页、897 条 PDF 书签，章节顺序与在线教程一致
- A4 竖版印刷版式：封面、目录、章节自动分页、页眉页脚与页码
- 目录页码与章节实际起始页一致；PDF 阅读器中的书签可逐级跳转
- 静态 PDF 不包含 NGLView 交互式 3D 视图、视频和嵌入网页，这些内容请到[在线文档](https://bytetora.github.io/teachopencadd-zh/)查看
- 完整 PDF 在 [`pdf/`](pdf/) 目录，生成流程与依赖见 [tools/pdf/README.md](tools/pdf/README.md)

重新生成四册 PDF：

```bash
uv sync --group docs --group pdf
uv run --group docs --group pdf python tools/pdf/build.py --all
```

## 概览

<p align="center">
  <img src="docs/_static/images/TeachOpenCADD_topics.png" alt="TeachOpenCADD topics" width="800"/>
  <br>
  <font size="1">
  图改编自《TeachOpenCADD》出版物中的Figure 1
  <a href="https://jcheminf.biomedcentral.com/articles/10.1186/s13321-019-0351-x">
  (D. Sydow <i>et al.</i>, J. Cheminformatics, 2019)</a>.
  </font>
</p>

开源可编程工具包在化学信息学和结构生物信息学中是强大的工具，它们可以构建模块化、可复现和可重用的计算机辅助药物设计（CADD）流程。尽管这些工具的文档是可用的，但只有少数免费可访问的例子教授以CADD应用为重点的基本概念，特别是针对该领域的新用户。

动手学CADD是一个由学生为学生开发的教育平台，提供以计算机辅助药物设计（CADD）为核心主题的教学材料。由于我们涵盖了这些主题的理论和实践方面，平台面向具有生物学/化学背景以及计算背景的学生和研究人员。


每个主题都通过交互式的 Jupyter Notebook 进行讲解，使用开源包，如 Python包 `rdkit`, `pypdb`, `biopandas`, `nglview`以及 `mdanalysis`等(在 [这里](https://bytetora.github.io/teachopencadd-zh/external_dependencies.html)找到完整列表)。主题正在不断扩展，并对社区的贡献开放。除了教学目的外，动手学CADD材料可以作为用户项目导向修改和扩展的起点。


**版本更新**: 我们已经扩展了动手学CADD平台，新增了6个Notebook，介绍了深度学习及其在与CADD相关主题的应用。

## 让我们开始吧！

如果您迫不及待地想要阅读项目内容，可以浏览 [teachopencadd/教程](teachopencadd/) 目录下的中文 Notebook，或访问[在线中文文档](https://bytetora.github.io/teachopencadd-zh/)。

您可以选择在云端快速开始，或在本地进行完整开发。

### 在 Google Colab 中在线运行

最快的方式是通过 **Google Colab**，无需安装。点击下方表格中的标题链接，即可在浏览器中打开并运行对应的中文 Notebook。

| 教程 | 标题 |
|     :-:    | :--- |
|    T001    | [化合物数据获取 (ChEMBL)](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T001_%E6%9F%A5%E8%AF%A2ChEMBL/talktorial_zh.ipynb) |
|    T002    | [分子筛选：ADME 和类先导化合物标准](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T002_%E5%8C%96%E5%90%88%E7%89%A9ADME/talktorial_zh.ipynb) |
|    T003    | [分子筛选：不想要的子结构](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T003_%E5%8C%96%E5%90%88%E7%89%A9_%E4%B8%8D%E6%83%B3%E8%A6%81%E7%9A%84%E5%AD%90%E7%BB%93%E6%9E%84/talktorial_zh.ipynb) |
|    T004    | [基于配体的筛选：化合物相似性](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T004_%E5%8C%96%E5%90%88%E7%89%A9_%E7%9B%B8%E4%BC%BC%E6%80%A7/talktorial_zh.ipynb) |
|    T005    | [化合物聚类](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T005_%E5%8C%96%E5%90%88%E7%89%A9_%E8%81%9A%E7%B1%BB/talktorial_zh.ipynb) |
|    T006    | [最大公共子结构](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T006_%E5%8C%96%E5%90%88%E7%89%A9_%E6%9C%80%E5%A4%A7%E5%85%AC%E5%85%B1%E5%AD%90%E7%BB%93%E6%9E%84/talktorial_zh.ipynb) |
|    T007    | [基于配体的筛选：机器学习](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T007_%E5%8C%96%E5%90%88%E7%89%A9%E6%B4%BB%E6%80%A7%E6%9C%BA%E5%99%A8%E5%AD%A6%E4%B9%A0/talktorial_zh.ipynb) |
|    T008    | [蛋白质数据获取：蛋白质数据库 (PDB)](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T008_%E6%9F%A5%E8%AF%A2pdb/talktorial_zh.ipynb) |
|    T009    | [基于配体的药效团](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T009_%E5%8C%96%E5%90%88%E7%89%A9%E8%8D%AF%E6%95%88%E5%9B%A2%E8%81%9A%E7%B1%BB/talktorial_zh.ipynb) |
|    T010    | [结合位点相似性与脱靶预测](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T010_%E7%BB%93%E5%90%88%E4%BD%8D%E7%82%B9%E6%AF%94%E8%BE%83/talktorial_zh.ipynb) |
|    T011    | [在线 API 网络服务查询](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T011_%E5%9C%A8%E7%BA%BFAPI%E7%BD%91%E7%BB%9C%E6%9C%8D%E5%8A%A1%E6%9F%A5%E8%AF%A2/talktorial_zh.ipynb) |
|    T012    | [从KLIFS获取数据](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T012_KLIFS%E6%9F%A5%E8%AF%A2/talktorial_zh.ipynb) |
|    T013    | [从 PubChem 获取数据](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T013_PubChem%E6%9F%A5%E8%AF%A2/talktorial_zh.ipynb) |
|    T014    | [结合位点检测](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T014_%E7%BB%93%E5%90%88%E4%BD%8D%E7%82%B9%E6%A3%80%E6%B5%8B/talktorial_zh.ipynb) |
|    T015    | [蛋白质-配体对接](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T015_%E8%9B%8B%E7%99%BD%E8%B4%A8-%E9%85%8D%E4%BD%93%E5%AF%B9%E6%8E%A5/talktorial_zh.ipynb) |
|    T016    | [蛋白质-配体相互作用](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T016_%E8%9B%8B%E7%99%BD%E8%B4%A8-%E9%85%8D%E4%BD%93%E7%9B%B8%E4%BA%92%E4%BD%9C%E7%94%A8/talktorial_zh.ipynb) |
|    T017    | [高级NGLView使用](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T017_%E9%AB%98%E7%BA%A7NGLView%E4%BD%BF%E7%94%A8/talktorial_zh.ipynb) |
|    T018    | [用于先导优化的自动化流程](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T018_%E8%87%AA%E5%8A%A8%E5%8C%96CADD%E6%B5%81%E7%A8%8B/talktorial_zh.ipynb) |
|    T019    | [分子动力学模拟](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T019_%E5%88%86%E5%AD%90%E5%8A%A8%E5%8A%9B%E5%AD%A6%E6%A8%A1%E6%8B%9F/talktorial_zh.ipynb) |
|    T020    | [分子动力学模拟分析](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T020_%E5%88%86%E5%AD%90%E5%8A%A8%E5%8A%9B%E5%AD%A6%E5%88%86%E6%9E%90/talktorial_zh.ipynb) |
|    T021    | [独热编码（One-Hot Encoding）](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T021_%E7%8B%AC%E7%83%AD%E7%BC%96%E7%A0%81/talktorial_zh.ipynb) |
|    T022    | [基于配体的筛选：神经网络](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T022_%E5%9F%BA%E4%BA%8E%E9%85%8D%E4%BD%93%E7%9A%84%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C%E7%AD%9B%E9%80%89/talktorial_zh.ipynb) |
|    T023    | [什么是激酶？](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T023_%E4%BB%80%E4%B9%88%E6%98%AF%E6%BF%80%E9%85%B6/talktorial_zh.ipynb) |
|    T024    | [激酶相似性：序列](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T024_%E6%BF%80%E9%85%B6%E5%BA%8F%E5%88%97%E7%9B%B8%E4%BC%BC%E6%80%A7/talktorial_zh.ipynb) |
|    T025    | [激酶相似性：激酶口袋（KiSSim 指纹）](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T025_%E6%BF%80%E9%85%B6Kissim%E7%9B%B8%E4%BC%BC%E6%80%A7/talktorial_zh.ipynb) |
|    T026    | [激酶相似性：相互作用指纹](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T026_%E6%BF%80%E9%85%B6%E7%9B%B8%E4%BA%92%E4%BD%9C%E7%94%A8%E6%8C%87%E7%BA%B9%E7%9B%B8%E4%BC%BC%E6%80%A7/talktorial_zh.ipynb) |
|    T027    | [激酶相似性：配体谱](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T027_%E6%BF%80%E9%85%B6%E9%85%8D%E4%BD%93%E8%B0%B1%E7%9B%B8%E4%BC%BC%E6%80%A7/talktorial_zh.ipynb) |
|    T028    | [激酶相似性：不同视角比较](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T028_%E6%BF%80%E9%85%B6%E7%9B%B8%E4%BC%BC%E6%80%A7%E6%AF%94%E8%BE%83%E8%A7%86%E8%A7%92/talktorial_zh.ipynb) |
|    T033    | [分子表示](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T033_%E5%88%86%E5%AD%90%E8%A1%A8%E7%A4%BA/talktorial_zh.ipynb) |
|    T034    | [基于 RNN 的分子性质预测](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T034_%E5%BE%AA%E7%8E%AF%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C/talktorial_zh.ipynb) |
|    T035    | [基于 GNN 的分子性质预测](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T035_%E5%9B%BE%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C/talktorial_zh.ipynb) |
|    T036    | [E(3)-不变图神经网络入门](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T036_E3%E7%AD%89%E5%8F%98%E5%9B%BE%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C/talktorial_zh.ipynb) |
|    T037    | [不确定性估计](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T037_%E4%B8%8D%E7%A1%AE%E5%AE%9A%E6%80%A7%E4%BC%B0%E8%AE%A1/talktorial_zh.ipynb) |
|    T038    | [蛋白质-配体相互作用预测](https://colab.research.google.com/github/ByteTora/teachopencadd-zh/blob/main/teachopencadd/%E6%95%99%E7%A8%8B/T038_%E8%9B%8B%E7%99%BD%E8%B4%A8-%E9%85%8D%E4%BD%93%E7%9B%B8%E4%BA%92%E4%BD%9C%E7%94%A8%E9%A2%84%E6%B5%8B/talktorial_zh.ipynb) |


### 在本地运行

本地运行方式及环境要求见[安装文档](docs/installing.rst)。简要步骤如下：

```bash
git clone https://github.com/ByteTora/teachopencadd-zh.git
cd teachopencadd-zh
python -m pip install -e .
teachopencadd -l
teachopencadd T001
```

`teachopencadd T001` 会为该教程创建独立环境、安装对应的 `requirements.txt` 中的依赖，并启动 Jupyter Notebook。您也可以进入 `teachopencadd/教程/` 目录，用 JupyterLab 打开任意一篇 Notebook（需按该教程的 `requirements.txt` 自行安装依赖）。

上游项目还提供 [Binder](https://mybinder.org/v2/gh/volkamerlab/TeachOpenCADD/master) 在线环境（英文内容）。


## 动手学CADD KNIME 工作流

<!-- markdown-link-check-disable-next-line -->
[![DOI](https://doi.org/10.1021%2Facs.jcim.9b00662-blue.svg)](https://pubs.acs.org/doi/10.1021/acs.jcim.9b00662)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.3626897.svg)](https://zenodo.org/badge/DOI/10.5281/zenodo.3626897)
[![KNIME Hub](https://img.shields.io/badge/KNIME%20Hub-TeachOpenCADD--KNIME-yellow.svg)](https://hub.knime.com/volkamerlab/spaces/Public/latest/TeachOpenCADD/TeachOpenCADD)

如果你更倾向于在图形界面中工作，talktorials T001-T008 也以 [KNIME 工作流](https://hub.knime.com/volkamerlab/space/TeachOpenCADD/TeachOpenCADD)的形式提供。关于这个版本的任何问题，应该在[这篇](https://forum.knime.com/t/teachopencadd-knime/17174)文章的“讨论区”中提出。你需要创建一个 KNIME 账户才能使用论坛。


## 关于动手学CADD

- [联系](https://bytetora.github.io/teachopencadd-zh/contact.html)
- [声明](https://bytetora.github.io/teachopencadd-zh/acknowledgments.html)
- [引用](https://bytetora.github.io/teachopencadd-zh/citation.html)
- [证书](https://bytetora.github.io/teachopencadd-zh/license.html)
- [基金赞助](https://bytetora.github.io/teachopencadd-zh/funding.html)


## 更多资源

请访问我们的动手学CADD官网以获取更多资源:
- [额外的包和网站资源](https://bytetora.github.io/teachopencadd-zh/external_dependencies.html)可以在动手学CADD材料中找到。
- 有关Python编程、化学信息学和结构生物学等的[其他阅读材料](https://bytetora.github.io/teachopencadd-zh/external_tutorials_collections.html)。

## 关于
翻译校对：ByteTora

联系：1224897184@qq.com
