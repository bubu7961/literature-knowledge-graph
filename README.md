# literature-knowledge-graph · 文献知识图谱与导师级点评

把一个文献包（摘要、段落、章节，或 `.docx` / `.pdf` / `.txt` / `.md` / `.csv` 文件）转成**可回查的实体—关系图谱**，并给出能直接用于开题、综述和投稿判断的点评。

- **作品类型**：纯提示词 Skill（单文件 `SKILL.md`），零第三方依赖、零 API Key
- **适用 Agent**：官方 DeepSeek Harness，或任何支持 `SKILL.md` 技能加载的 Agent
- **参赛题目**：阅读15｜文献知识图谱构建

## 它做什么

| 能力 | 产物 |
|---|---|
| 实体抽取 | 实体表：编号、实体、类型、原文依据 |
| 关系抽取 | 关系表：头实体、关系、尾实体、依据；推断边单独标注且 ≤3 条 |
| 别名归一 | 全称/缩写/中英名/型号合并并留痕；同名不同义不合并 |
| 可视化 | Mermaid 拓扑图（严格语法约束），或直接渲染 PNG |
| 证据绑定 | 每个节点/边可回到 `source_id` + `paragraph_id` + 原文短引 |
| 深度点评 | 画像、证据分级、枢纽/桥梁、冲突归因、选题切口、10 分钟版 |
| 汇总交付 | Word/PDF 报告，图谱内嵌 |

## 快速开始

1. **安装**：把 `SKILL.md` 复制到技能目录

   ```
   <skills-dir>/literature-knowledge-graph/SKILL.md
   ```

   DeepSeek Harness 用户目录为 `~/.dsh/skills/`（Windows：`C:\Users\<你>\.dsh\skills\`）。

2. **使用**：在对话里直接给材料

   ```
   用文献知识图谱技能分析这几篇摘要：<粘贴文本，或给出文件>
   ```

3. **评测模式**：当输入目录存在 `/input/case.json` 时，Skill 自动进入运行契约——读 `/input` 实际文件，
   产出 `/app/output/result.json`（字段见下）。

## 目录结构

```
SKILL.md                 技能本体（安装即复制这一个文件）
README.md                本文件
arm_manifest.json        ARM v1.1 manifest（入口、技能、执行证据）
characterization.json    与论文复现型提交的差异说明
Dockerfile               证明安装与自检可在干净环境复现
requirements.txt         无第三方依赖
src/reproduce.py         包自检：frontmatter / 安装 / 契约字段 / 体积
results/                 自检的真实运行日志与报告
traces/trace.jsonl       构建过程的真实轨迹
gain/                    使用增益对照实验（同输入 A/B）
outputs/result-example.json  示例产物（非正式案例答案）
tools/gain_metrics.py    重算 gain/compare.json 的脚本
```

## 使用增益（同输入对照）

材料为三篇公开 arXiv 摘要，条件 A 不加载 Skill、条件 B 加载 Skill，各一轮：

| 指标 | A 基础 | B Skill |
|---|---|---|
| 带 `source_id` 的断言 | 0 | 12 |
| 证据覆盖率 | 0% | **100%** |
| 可执行查询 | 0 | 3 |
| 别名合并 / 冲突记录 | 0 / 0 | 3 / 2 |
| `result.json` 契约字段 | 0/8 | **8/8** |

结论与局限见 [`gain/GAIN.md`](gain/GAIN.md)：**增益不在"知道得更多"，而在"每条结论都能回到原文、并能被追问"**。
本对照是同模型单次运行、非盲评，不等同于平台固定案例的权威评测。

## 评测契约（result.json）

| 字段 | 说明 |
|---|---|
| `case_id` | 原样回填输入标识 |
| `status` | `success` / `partial` / `cannot_answer` / `refused` |
| `evidence[]` | `source_id`、`paragraph_id`、`quote`、`locator` |
| `queries[]` | ≥3 个真实查询：问题、子图、证据、无法确定项 |
| `alias_merges[]` | 合并了什么、依据是什么 |
| `conflicts[]` | 源内冲突与不得合并的不同对象 |
| `uncertainty[]` | 未报告、无法判断的项 |

## 自检与复现

```bash
python src/reproduce.py     # 7 项包检查，输出 results/report.json，退出码 0
python tools/gain_metrics.py  # 重算 gain/compare.json
```

## 限制

- 不检索、不下载文献，只处理给定材料。
- 扫描版 PDF 无文本层时需要 OCR 或补充文字。
- 输入少于约 80 字或多篇少于 3 篇时，结论稳定性下降。
- 证据定位到段落级（组织方 JATS `paragraph_id`），不提供像素或页面坐标。

## 材料与许可

- 代码与文档：MIT，见 [LICENSE](LICENSE)。
- `gain/inputs.md` 中的三篇摘要引自公开 arXiv 预印本（`2611.34938v1`、`2611.34935v1`、`2611.34928v1`），版权归原作者，此处仅用于可复现的对照实验并保留出处。
