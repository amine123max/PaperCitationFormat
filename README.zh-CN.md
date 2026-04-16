# Paper Citation Format

[English](README.md) | [中文](README.zh-CN.md)

![openai](https://img.shields.io/badge/openai-0A0A0A?style=flat-square&logo=openai&logoColor=white) ![citations](https://img.shields.io/badge/citation-format-0F766E?style=flat-square) ![multi-ai](https://img.shields.io/badge/multi--ai-routing-1D4ED8?style=flat-square) ![latex](https://img.shields.io/badge/latex-preview-166534?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-7C3AED?style=flat-square)

## 说明

Paper Citation Format 是一套用于主动检索文献、证据映射、参考文献清洗，以及期刊感知引用格式化的 Codex skill 包。

它适合这样的使用场景：

- 用户只提供一段论文文字、一个 claim 列表或一份不完整参考文献
- skill 需要先搜索论文，再核对证据范围
- 正文中的引用和参考文献表需要同步改写
- 最终输出需要与指定风格或目标期刊 profile 保持一致

仓库同时包含：

- 用于提高格式保真度的本地 CSL 资产
- family 与 journal citation profile
- 使用 LaTeX 生成的 `official_preview.tex`、`official_preview.pdf`、`official_preview.png` 预览产物

## 快速开始

常见提示词：

- `Use $paper-citation-format to search papers for this paragraph and add IEEE citations.`
- `Use $paper-citation-format to convert these references to APA 7.`
- `Use $paper-citation-format for journal=automatica and keep the bibliography consistent with the journal profile.`
- `Use $paper-citation-format to clean this reference list and remove duplicate entries.`

## 使用方法

推荐使用流程：

1. 先明确任务类型：
   - 搜论文
   - 补引用
   - 转换引用风格
   - 清洗参考文献
   - 生成 BibTeX 或其他结构化格式
2. 再锁定目标格式：
   - `journal=ieee-tro`
   - `journal=automatica`
   - `journal=elsevier`
   - `style=APA 7`
   - `style=GB/T 7714-2015`
3. 提供工作材料：
   - 论文段落
   - 现有参考文献
   - DOI、URL 或 PDF
   - claim 列表或备注
4. 明确希望返回的输出形式：
   - 改写后的段落
   - 仅参考文献表
   - evidence table
   - BibTeX

## 官方预览示例

仓库内置了一组基于 LaTeX 的官方预览图，用于展示搜索论文总览和不同引用格式的渲染效果。

下面所有引用格式预览都来自同一份 20 篇样本文献集，并且每种格式都同时导出了 `single-column` 与 `double-column` 两个版本。

<table>
  <tr>
    <td align="center" valign="top">
      <strong>搜索论文总览</strong><br/>
      <img src="assets/citation-previews/search-showcase/official_preview.png" alt="Search showcase preview" width="420"/><br/>
      基于 20 篇样本文献生成的 LaTeX 总览页。
    </td>
    <td></td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>IEEE 单栏</strong><br/>
      <img src="assets/citation-previews/ieee/single-column/official_preview.png" alt="IEEE single-column citation preview" width="420"/><br/>
      使用 20 篇样本文献集生成的 IEEE 单栏预览图。
    </td>
    <td align="center" valign="top">
      <strong>IEEE 双栏</strong><br/>
      <img src="assets/citation-previews/ieee/double-column/official_preview.png" alt="IEEE double-column citation preview" width="420"/><br/>
      使用 20 篇样本文献集生成的 IEEE 双栏预览图。
    </td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>APA 7 单栏</strong><br/>
      <img src="assets/citation-previews/apa/single-column/official_preview.png" alt="APA single-column citation preview" width="420"/><br/>
      使用同一份文献集渲染的 APA 7 单栏预览图。
    </td>
    <td align="center" valign="top">
      <strong>APA 7 双栏</strong><br/>
      <img src="assets/citation-previews/apa/double-column/official_preview.png" alt="APA double-column citation preview" width="420"/><br/>
      使用同一份文献集渲染的 APA 7 双栏预览图。
    </td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>Chicago Author-Date 单栏</strong><br/>
      <img src="assets/citation-previews/chicago-author-date/single-column/official_preview.png" alt="Chicago single-column citation preview" width="420"/><br/>
      Chicago Author-Date 单栏预览图。
    </td>
    <td align="center" valign="top">
      <strong>Chicago Author-Date 双栏</strong><br/>
      <img src="assets/citation-previews/chicago-author-date/double-column/official_preview.png" alt="Chicago double-column citation preview" width="420"/><br/>
      Chicago Author-Date 双栏预览图。
    </td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>MLA 9 单栏</strong><br/>
      <img src="assets/citation-previews/mla/single-column/official_preview.png" alt="MLA single-column citation preview" width="420"/><br/>
      MLA 9 单栏预览图。
    </td>
    <td align="center" valign="top">
      <strong>MLA 9 双栏</strong><br/>
      <img src="assets/citation-previews/mla/double-column/official_preview.png" alt="MLA double-column citation preview" width="420"/><br/>
      MLA 9 双栏预览图。
    </td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>GB/T 7714-2015 Numeric 单栏</strong><br/>
      <img src="assets/citation-previews/gbt-7714-numeric/single-column/official_preview.png" alt="GB/T numeric single-column citation preview" width="420"/><br/>
      GB/T 7714-2015 numeric 单栏预览图。
    </td>
    <td align="center" valign="top">
      <strong>GB/T 7714-2015 Numeric 双栏</strong><br/>
      <img src="assets/citation-previews/gbt-7714-numeric/double-column/official_preview.png" alt="GB/T numeric double-column citation preview" width="420"/><br/>
      GB/T 7714-2015 numeric 双栏预览图。
    </td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <strong>GB/T 7714-2015 Author-Date 单栏</strong><br/>
      <img src="assets/citation-previews/gbt-7714-author-date/single-column/official_preview.png" alt="GB/T author-date single-column citation preview" width="420"/><br/>
      GB/T 7714-2015 author-date 单栏预览图。
    </td>
    <td align="center" valign="top">
      <strong>GB/T 7714-2015 Author-Date 双栏</strong><br/>
      <img src="assets/citation-previews/gbt-7714-author-date/double-column/official_preview.png" alt="GB/T author-date double-column citation preview" width="420"/><br/>
      GB/T 7714-2015 author-date 双栏预览图。
    </td>
  </tr>
</table>

## 安装方式

统一使用 `paper-citation-format` 作为目录名。

### Codex / OpenAI 原生 Skill 路径

1. 将仓库复制到 Codex skills 目录。
2. 如果没有立即显示，重启 Codex。

- Windows：`C:\Users\<用户名>\.codex\skills\paper-citation-format`
- macOS/Linux：`~/.codex/skills/paper-citation-format`

### 其他 AI 的 Skill 库或 Wrapper 运行时

1. 将同一份仓库放入你自己的本地 skill / prompt library。
2. 让对应的 wrapper 或 gateway 指向仓库根目录。
3. 读取 `agents/` 下匹配的 provider 配置。

如果你自己维护一套本地多 AI skill 库，可使用类似下面的共享路径：

- Windows：`C:\Users\<用户名>\AI-Skills\paper-citation-format`
- macOS/Linux：`~/ai-skills/paper-citation-format`

各 provider 的 portability 入口文件：

- Claude wrapper：`agents/anthropic.yaml`
- Gemini wrapper：`agents/gemini.yaml`
- OpenRouter adapter：`agents/openrouter.yaml`
- 本地 LLM gateway：`agents/local-llm.yaml`
- 共享加载规则：`agents/shared-citation-loading.yaml`

可选维护命令：

```powershell
python scripts/download_citation_assets.py
python scripts/download_citation_assets.py --allow-insecure-fallback
python scripts/render_citation_previews.py
```

## License

本仓库采用 MIT License 发布。完整文本见 [LICENSE](LICENSE)。
