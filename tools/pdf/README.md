# 导出《动手学CADD》PDF 分册

这里把 `teachopencadd/教程/` 下的 Jupyter Notebook 排版成可打印的 PDF 分册。
整体思路参考了 [Happy-LLM 的 PDF 导出脚本](https://github.com/datawhalechina/happy-llm/tree/main/tools/pdf)：

```text
Notebook（带已保存输出）
    ↓ Sphinx + nbsphinx + singlehtml
单册 HTML
    ↓ 打印 CSS + 封面 + 目录
Chromium（Playwright）page.pdf
    ↓ PyMuPDF 读取章节页码并补回目录
PDF
```

与 Happy-LLM 的 Markdown 直出不同，本仓库的源内容是 Notebook，因此这里
复用已有的 Sphinx/nbsphinx 渲染，而不是重新用 `markdown-it` 解析 Markdown。
Notebook 的保存输出会被直接使用（`nbsphinx_execute = "never"`），构建 PDF
时不会重新运行教程代码。

## 环境

需要 Python 3.10 或更新版本，以及本仓库的 docs 依赖。PDF 专用依赖在
`pyproject.toml` 的 `pdf` 依赖组中。

```bash
uv sync --group docs --group pdf
uv run --group docs --group pdf playwright install chromium
```

也可以使用本机已安装的 Chrome，跳过 Playwright 的 Chromium 下载：

```bash
export CHROME_PATH="/path/to/Google Chrome"
```

## 生成

```bash
# 建议先用最小的分册验证环境
uv run --group docs --group pdf python tools/pdf/build.py --volume kinase-similarity

# 生成全部四册（每一册在独立进程中构建）
uv run --group docs --group pdf python tools/pdf/build.py --all
```

产物位于 `build/pdf/<volume-id>/`：

- 最终 PDF：`动手学CADD_第N册_*.pdf`
- 中间 HTML：`singlehtml/book.html`
- Sphinx 源：`src/`

可用分册 id：`ligand-based`、`structural-biology`、`kinase-similarity`、
`deep-learning`。目录清单在 `books.yml`。

发布到仓库的 PDF 成品在 [`pdf/`](../../pdf/README.md)（含各册页数与校验值）。
修改版式或 Notebook 后，重新生成并把这些文件同步到 `pdf/`。

## 封面

封面是满版 A4 页（不套正文的页边距和页眉页脚），采用白色底色、单幅
科学图版和大字号书名；每册有独立主色。设计参考了「西瓜书」的留白与
图版感，以及「动手学」系列用一幅主视觉统领封面的做法，但图版均为本
项目自己的教程图片或数据生成图，不复制参考书的设计。

`books.yml` 中每册的 `cover` 字段控制序号、册名、主色、图注和图版文件；
图版放在 `tools/pdf/cover-art/`，其来源与许可见该目录的 `README.md`。
标题使用 `Noto Serif CJK SC` / `Songti SC`，拉丁字母使用 Georgia（Linux
上可用 `fonts-noto-cjk` 提供中文衬线字体）。

## 分册清单

`books.yml` 是所有分册的唯一目录来源。每篇教程必须且只能出现在一个分册中；
构建脚本会检查 34 篇教程是否全部覆盖，避免漏掉或重复。

当前分册：

1. 基于配体的化学信息学（10 篇）
2. 结构生物学（12 篇）
3. 激酶相似性（6 篇）
4. 深度学习（6 篇）

## 排版与校验

- A4、封面、目录、章节自动分页、页眉页脚
- 目录中的章节页码由 PDF 的 Chromium outline 读取，再回填到目录并重新导出
- PDF 书签由 Chromium 从标题生成
- `book.css` 控制打印版式，表格过宽时会在导出前缩放
- 导出前会打印溢出检查结果；出现 `WARNING: overflowing elements` 时需要检查
  对应页面

## 已知限制

- Notebook 中的 **NGLView 等 Jupyter widget** 是交互式运行时输出，静态 PDF 中
  不会显示；TOC 页面已有提示。若需要完整图像，可后续把关键 widget 替换成静态截图。
- Notebook 中的 `<video>` 和 `<iframe>` 不会出现在静态 PDF 中，构建时会用一条
  说明替代；否则其固定像素宽度可能让 Chromium 将整册静默缩小。
- 构建阶段需要网络：MathJax 从 CDN 加载（本脚本会等待 `MathJax.startup.promise`），
  少数 Notebook 还引用了 GitHub 上的外部图片。脚本会检查浏览器中是否有加载失败的
  图片并中止构建；如果离线构建，需要先缓存/vendor 这些资源。

## 手动检查建议

每次改动样式后至少检查：

1. 封面、目录、页码
2. 每册第一章是否另起一页
3. 表格与长代码是否超出版心
4. 数学公式是否正常渲染
5. 目录链接与 PDF 书签是否跳到正确章节
