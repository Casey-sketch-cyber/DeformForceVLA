# 译文校对记录：2026-FORTH

- **原论文标题**：FORTH: Grounding Tactile VLA Execution via Forward-Only Proxy-Control Pairing
- **官方原文链接**：https://arxiv.org/abs/2611.26744
- **核对版本**：arXiv:2611.26744v1
- **校对脚本**：`scripts/check_translation.py`（随机种子 `3358743574`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 87 段 vs 中文 87 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 179 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 15 个，显式编号 15 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 3 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 5 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 本体状态 | 1 | 1 | ✅ |
| 遥操作 | 1 | 1 | ✅ |
| 仿真到真机 | 1 | 1 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:13`）

> **[EN]** Adaptation and evaluation practice supply the rest: low-rank and quantized
adapters [26, 13, 25], one-bit backbones [76],
benchmarks and simulators [42, 50, 30, 79, 45, 57, 53],
and replication practice [56, 75, 43].

**[ZH]** 其余支撑来自适配与评测实践：低秩与量化适配器 [26, 13, 25]、单比特（one-bit）主干网络 [76]、基准测试与仿真器 [42, 50, 30, 79, 45, 57, 53]，以及可复现性实践 [56, 75, 43]。

- **人工逐句核对结论**：通过（无需修订）。逐项核对了 4 组并列文献类别及全部 14 个引文编号（`[26, 13, 25]`、`[76]`、`[42, 50, 30, 79, 45, 57, 53]`、`[56, 75, 43]`），顺序与编号 100% 保留；首次出现的 `one-bit` 已标注“单比特（one-bit）”，`replication practice` 译为“可复现性实践”语义贴切无遗漏。

### 抽检段 2（原编号 `PAIR:25`）

> **[EN]** Figure 2 draws the three levels and names the stage each acts on (backbone, adapter, $30$ Hz loop), The four checks run in cost order, so a task that fails a cheap check never reaches an expensive one.

**[ZH]** 图 2 绘制了这三个层级并标明了各层级所作用的阶段（主干网络、适配器、$30$ Hz 回路）。四项检验按开销顺序依次执行，因此未能通过低开销检验的任务不会进入高开销检验阶段。

- **人工逐句核对结论**：通过（无需修订）。核对了图号“图 2”、三层级对应阶段（`backbone / adapter / $30$ Hz loop` → “主干网络、适配器、$30$ Hz 回路”）及因果逻辑（原文逗号拼接处 `, The` 已自然断句为句号），行内公式 `$30$` 与物理单位 Hz 准确无误。

### 抽检段 3（原编号 `PAIR:26`）

> **[EN]** where $M$ is the mismatch metric, $\theta_{1}$ and $\theta_{2}$ are two distinct sets of policy parameters, $\mathbb{I}$ is the indicator function, $J$ is the scored objective function, $\epsilon$ is a small scalar threshold, $q$ is the controlled physical quantity, and $\lVert\cdot\rVert_{2}$ denotes the Euclidean norm.

**[ZH]** 其中，$M$ 为失配度量，$\theta_{1}$ 与 $\theta_{2}$ 为两组不同的策略参数，$\mathbb{I}$ 为指示函数，$J$ 为用于打分的目标函数，$\epsilon$ 为一个较小的标量阈值，$q$ 为被控物理量，$\lVert\cdot\rVert_{2}$ 表示欧几里得范数。

- **人工逐句核对结论**：通过（无需修订）。逐一核对了式 (2) 后的全部 8 处行内数学符号（`$M$`、`$\theta_{1}$`、`$\theta_{2}$`、`$\mathbb{I}$`、`$J$`、`$\epsilon$`、`$q$`、`$\lVert\cdot\rVert_{2}$`），每个变量的中文释义与原文限定词（如 `two distinct sets` → “两组不同的”、`small scalar threshold` → “较小的标量阈值”）一一精确对应。

### 抽检段 4（原编号 `PAIR:78`）

> **[EN]** Table 5: Paired force and deformation. Panel A: rigid grasp, 60 seeds per arm, 0/60 drops each. Panel B: Physical Integrity Audit, one paired episode per arm on a deterministic substrate, zero plastic state.

**[ZH]** 表 5：配对力与形变结果。面板 A：刚性抓取，每组 60 个随机种子，各组掉落均为 0/60。面板 B：物理完整性审计，在确定性基底上每组运行 1 个配对回合，初始塑性状态为零。

- **人工逐句核对结论**：通过（无需修订）。核对了表号“表 5”及全部实验统计数值（`60` 个随机种子、`0/60` 掉落、`1` 个配对回合）；将 `zero plastic state` 结合面板 B 对比实验语境明确译为“初始塑性状态为零”，避免读者误解为两实验组终止状态均无塑性变形（反射斜坡组实测残余变形达 `10.62 mm`）。

### 抽检段 5（原编号 `PAIR:81`）

> **[EN]** This advantage survives sensor replacement: on a paired twin substituting a measured statistic for the
simulated one, *SlipGuard* recovers $12/12$ episodes against $1/12$ for the discrete gate and $0/12$
for the passive arm (Holm $p=0.0024$, $0.0039$). On the carton it holds $0.250$ N where the reflex ramp
holds $22.00$ N, an $88\times$ force separation.

**[ZH]** 这一优势在传感器替换测试中依然成立：在以实测统计量替换仿真统计量的配对孪生实验中，*SlipGuard* 恢复了 $12/12$ 个回合，而离散门控组为 $1/12$，被动组为 $0/12$（Holm 校正后 $p=0.0024$、$0.0039$）。在纸盒物体上，*SlipGuard* 将夹持力维持在 $0.250$ N，而反射斜坡则维持在 $22.00$ N，两者形成 $88\times$ 的力幅分离。

- **人工逐句核对结论**：**已复核并回修通过**。初稿将 `survives sensor replacement` 译为“替换真实传感器后”、将两处 `holds` 译为“仅施加……则达到”；复核发现该实验是在配对孪生中以实测统计量替代仿真统计量，且“仅”字带有主观修饰，遂回修 `papers/translations_json/2026-FORTH.json`（block 117）改为“在传感器替换测试中”及忠实对应动词“将夹持力维持在……而反射斜坡则维持在……”。同时复核全篇 87 对行内公式计数，顺带修正了 `PAIR:56`（block 85）多出的 1 处 `$T$`，重跑装配与自动检查全部 0 告警通过。核对本段全部数值 `$12/12$`、`$1/12$`、`$0/12$`、`$p=0.0024$`、`$0.0039$`、`$0.250$` N、`$22.00$` N、`$88\times$` 均 100% 准确。
