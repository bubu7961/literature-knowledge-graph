# outputs — 示例产物（不是正式案例答案）

本目录放的是**演示运行**的产物，用于说明本 Skill 交付物的形状：

| 文件 | 说明 |
|---|---|
| `result-example.json` | 用三篇公开 arXiv 摘要跑出的 `result.json` 示例，覆盖 `case_id`、`status`、`evidence[]`、`queries[]`、`alias_merges[]`、`conflicts[]`、`uncertainty[]` 全部字段 |

**重要**：这不是平台三个固定案例的答案，也不是正式评测结果。正式案例由评测平台在运行时提供（`/input/case.json` + `task.md`），参赛者不预置答案。

生成方式：见 `gain/GAIN.md` 的对照实验；`result-example.json` 是条件 B（加载 Skill）输出的结构化版本。
