# 《动手学CADD》PDF 分册

这里存放《动手学CADD》四册印刷版 PDF。全部 34 篇教程分为四册，共 693 页；
每册包含封面、目录、页码、页眉页脚和 PDF 书签，并保留 Notebook 中的公式、
代码、表格与已保存输出。

| 分册 | PDF | 篇数 | 页数 |
| :---: | --- | ---: | ---: |
| 第 1 册 | [基于配体的化学信息学](动手学CADD_第1册_基于配体的化学信息学.pdf) | 10 | 179 |
| 第 2 册 | [结构生物学](动手学CADD_第2册_结构生物学.pdf) | 12 | 291 |
| 第 3 册 | [激酶相似性](动手学CADD_第3册_激酶相似性.pdf) | 6 | 92 |
| 第 4 册 | [深度学习](动手学CADD_第4册_深度学习.pdf) | 6 | 131 |

封面、目录与内页预览见仓库 [README](../README.md#pdf-教材)。
各文件的 SHA-256 校验值在 [`SHA256SUMS`](SHA256SUMS) 中。

## 说明

- 生成流程、依赖和排版说明见 [tools/pdf/README.md](../tools/pdf/README.md)。
- 四册目录取自 [`tools/pdf/books.yml`](../tools/pdf/books.yml)；每篇教程恰好出现一次。
- 静态 PDF 不包含 NGLView 交互式 3D 视图、视频和嵌入网页；这些内容会以提示文字
  出现，完整效果请到[在线文档](https://bytetora.github.io/teachopencadd-zh/)查看。
- PDF 与教程正文同样以 CC BY 4.0 提供；封面图版来源见
  [tools/pdf/cover-art/README.md](../tools/pdf/cover-art/README.md)。

## 重新生成

在仓库根目录运行：

```bash
uv sync --group docs --group pdf
uv run --group docs --group pdf python tools/pdf/build.py --all
```

生成结果在 `build/pdf/`，再把各册 PDF 复制到本目录并更新 `SHA256SUMS` 即可。
