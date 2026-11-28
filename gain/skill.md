# Skill 输出（条件 B：加载 literature-knowledge-graph）

> 运行条件：同一模型、同一份 `inputs.md`、`prompt_skill.txt` 原样输入，一轮输出。
> 段落定位：三篇均为摘要单段，`paragraph_id = "abstract"`；`source_id` 用 arXiv 编号。短引不超过 30 字。

## 1. 实体表

| 编号 | 实体 | 类型 | source_id | paragraph_id | 原文短引 |
|---|---|---|---|---|---|
| E1 | 分词 tokenisation | 任务/问题 | 2611.34938v1 | abstract | "tokenisation is not in the APX complexity class" |
| E2 | APX 复杂度类 | 理论/机制 | 2611.34938v1 | abstract | "not in the APX complexity class" |
| E3 | P=NP 假设 | 理论/机制 | 2611.34938v1 | abstract | "unless P=NP" |
| E4 | 直接分词 direct tokenisation | 方法 | 2611.34938v1 | abstract | "direct and bottom-up tokenisation" |
| E5 | 自底向上分词 bottom-up | 方法 | 2611.34938v1 | abstract | "direct and bottom-up tokenisation" |
| E6 | unigram 对数似然目标 | 评价指标 | 2611.34938v1 | abstract | "compression or unigram log-likelihood objectives" |
| E7 | 视觉语言模型 | 模型 | 2611.34935v1 | abstract | "13 vision-language model and generator pairs" |
| E8 | 生成图像 generated helper | 方法 | 2611.34935v1 | abstract | "whether a generated helper improves the answer" |
| E9 | BAGEL | 模型 | 2611.34935v1 | abstract | "BAGEL and Janus-Pro-7B" |
| E10 | Janus-Pro-7B | 模型 | 2611.34935v1 | abstract | "BAGEL and Janus-Pro-7B" |
| E11 | VSTAR | 数据集/基准 | 2611.34935v1 | abstract | "On VSTAR … lowers accuracy by 10.47 points" |
| E12 | DART | 方法 | 2611.34928v1 | abstract | "we propose Diverse Alternative Reasoning Traces" |
| E13 | 蒙特卡洛采样 MC sampling | 方法（基线） | 2611.34928v1 | abstract | "rare under independent Monte Carlo sampling" |
| E14 | Llama-3.1-8B-Instruct | 模型 | 2611.34928v1 | abstract | "Post-training Llama-3.1-8B-Instruct on traces mined by DART" |
| E15 | 被拒轨迹 rejected trace | 数据 | 2611.34928v1 | abstract | "starts from a rejected trace" |

## 2. 关系表

| 头实体 | 关系 | 尾实体 | 依据（source_id / 原文短引） |
|---|---|---|---|
| E1 分词 | 不属于 | E2 APX | 2611.34938v1 / "tokenisation is not in the APX complexity class" |
| E1 分词 | 以…为前提 | E3 P=NP | 2611.34938v1 / "unless P=NP" |
| E4 直接分词 | 是…子情形 | E1 分词 | 2611.34938v1 / "We prove this for direct and bottom-up tokenisation" |
| E4 直接分词 | 在…上为 APX-hard | 一元字母表 | 2611.34938v1 / "even over unary alphabets, direct tokenisation is APX-hard" |
| E8 生成图像 | 降低…准确率 | E7 视觉语言模型 | 2611.34935v1 / "generation lowers mean accuracy by 3.7 percentage points" |
| E9 BAGEL | 变差于 | 8 个任务 | 2611.34935v1 / "each lose accuracy on eight tasks" |
| E10 Janus-Pro-7B | 变差于 | 8 个任务 | 2611.34935v1 / "each lose accuracy on eight tasks" |
| E8 生成图像 | 降低…准确率 | E11 VSTAR | 2611.34935v1 / "lowers accuracy by 10.47 points" |
| E12 DART | 改进 | E13 MC 采样 | 2611.34928v1 / "recovers 37% more problems than MC sampling" |
| E12 DART | 降低…成本 | 每条被接受轨迹 | 2611.34928v1 / "cost per accepted trace is 30% lower" |
| E12 DART | 生成 | E15 被拒轨迹的替代候选 | 2611.34928v1 / "generates deliberately distinct alternative candidates" |
| E14 Llama-3.1-8B-Instruct | 由…后训练 | E12 DART 挖出的轨迹 | 2611.34928v1 / "Post-training Llama-3.1-8B-Instruct on traces mined by DART" |

## 3. 查询与证据（≥3 个，实际执行）

### Q1 三篇里哪些结论带可核验数值？

- **P2**：3.7 个百分点、10 个任务中 9 个下降、10.47 点、8 个任务、+3 点（evidence: 2611.34935v1 / "lowers mean accuracy by 3.7 percentage points"）。
- **P3**：37%、30%、六项评估中五项（evidence: 2611.34928v1 / "recovers 37% more problems"）。
- **P1**：无数值，只有复杂度断言（evidence: 2611.34938v1 / "no polynomial-time algorithm"）。
- 不确定项：P1 未给常数因子的具体数值。

### Q2 哪些方法被当作对照基线？

- **P3**：独立蒙特卡洛采样（MC sampling）是主要基线，比较条件为"相同生成轨迹数"（2611.34928v1 / "at a matched number of generated traces"）。
- **P2**：无生成图像的基线（no-generation baseline），ChartQAPro 与 MathVista 低于该基线（2611.34935v1 / "stay below their no-generation baselines"）。
- 不确定项：P2 未说明基线的具体模型版本。

### Q3 三篇是否共享同一研究对象或可合并的结论？

- **否**。P1 的对象是分词算法的复杂度（2611.34938v1），P2 是视觉问答中的图像生成（2611.34935v1），P3 是数学推理轨迹挖掘（2611.34928v1）。
- 共享上位词"语言模型"，但实验对象、条件、指标均不同 → **不合并结论**（记录于冲突表 C2）。

## 4. 别名合并记录

| 合并后 | 合并的写法 | 依据 |
|---|---|---|
| LLM | large language models（LLMs）、LLM | 2611.34928v1 原文同一句内定义 |
| MC 采样 | Monte Carlo (MC) sampling、MC sampling | 2611.34928v1 括号定义 |
| 分词过程 | tokenisation、tokeniser | 同一任务的对象与执行者，语义指向一致 |

## 5. 冲突记录

| 编号 | 冲突 | 处置 |
|---|---|---|
| C1 | P2 结论（生成图像平均降低准确率）与"生成图像有助推理"的常见预期相反 | 保留原文结论，标注为"与领域预期相反"，不据此改写为正面结论 |
| C2 | 三篇共用"语言模型"一词但对象不同 | 不合并节点、不跨论文合成结论 |

## 6. 无法确定项

- P1：常数因子取值、近似算法下界未给出。
- P2：未给方差、置信区间与显著性检验。
- P3："highest point estimate"未给显著性，成本估计为"estimated"。
