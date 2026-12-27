# 封面图版

四册封面共用一套「纸感 + 单幅科学图版 + 大字号」的版式，每册有自己的
主色和主题图。图版与封面文字所需的颜色、标题和说明都配置在
[`books.yml`](../books.yml) 的 `cover` 字段中。

| 文件 | 用于 | 来源 |
| --- | --- | --- |
| `vol1-gefitinib.png` | 第 1 册，配体化学结构 | 用 RDKit 从 Gefitinib 的 SMILES 重新绘制；白底已裁去多余留白 |
| `vol2-pharmacophore.jpg` | 第 2 册，药效团与结合模式 | 教程 T009 的 `target+ligand+pharma_3x_feather.png`，转为 2400px JPEG |
| `vol3-kinase-similarity.png` | 第 3 册，激酶序列相似性 | 用 T024 / T028 的 `kinase_distance_matrix.csv` 重新绘制的 9×9 相似性矩阵 |
| `vol4-gnn.png` | 第 4 册，图神经网络消息传递 | 教程 T035 的 `simple-graph.png`，仅转为标准 RGBA PNG |

教程内的图片均来自本仓库，随全书以 CC BY 4.0 提供；封面图注同时标出
对应教程编号（T009 / T035）。第 2 册 T009 的原始图片也标注了原图来源。

封面使用 `Noto Serif CJK SC` / `Songti SC`（中文标题）、`Georgia`
（拉丁标题与序号）；在 Linux 上建议安装 `fonts-noto-cjk`，以保持与 macOS
一致的衬线效果。
