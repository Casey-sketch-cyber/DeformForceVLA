# 译文校对记录：2023-LapGym

- **原论文标题**：LapGym -- An Open Source Framework for Reinforcement Learning in Robot-Assisted Laparoscopic Surgery
- **官方原文链接**：https://arxiv.org/abs/2302.09606
- **核对版本**：arXiv:2302.09606v1
- **校对脚本**：`scripts/check_translation.py`（随机种子 `1293716334`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 102 段 vs 中文 102 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 250 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 1 个，显式编号 1 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 5 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 8 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 本体状态 | 1 | 1 | ✅ |
| 末端执行器 | 4 | 4 | ✅ |
| 模仿学习 | 5 | 5 | ✅ |
| 有限元方法 | 7 | 7 | ✅ |
| 遥操作 | 1 | 1 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:7`）

> **[EN]** `sofa_env` includes a set of $12$ learning environments grouped into $4$ surgical training tracks that cover a broad spectrum of skills required for RALS.

**[ZH]** `sofa_env` 包含一组共 $12$ 个学习环境，按 $4$ 条外科训练赛道进行组织，涵盖 RALS 所需的广泛技能谱系。

- **人工逐句核对结论**：逐句核对核心数值 `$12$`（12 个学习环境）与 `$4$`（4 条外科训练赛道）、代码标识 `` `sofa_env` `` 以及术语 `RALS` 均精确保留。人工复核发现初译中将 `cover a broad spectrum of skills` 译作“全面覆盖……广泛技能谱系”略带程度拔高（原文无“全面/exhaustively”限定），已回修 `papers/translations_json/2023-LapGym.json`（block 10）改为“涵盖 RALS 所需的广泛技能谱系”，并重跑确定性装配与自动校对 0 告警通过。

### 抽检段 2（原编号 `PAIR:55`）

> **[EN]** This section first presents the individual experiment configurations and their results for each environment grouped by their respective surgical tracks, and then investigates the influence of adding a depth channel or increasing image resolution.
The frame skip parameter $N$ is set such that the simulated time between observations $\Delta T_{o}$ is $0.1\text{\,}\mathrm{s}$.
If not stated otherwise, image observations are RGB images with a resolution of $64\times 64$.
A frame stack of $4$ is utilized in both image- and state-based observations.
Environment-specific hyperparameters, such as time limit for task execution and simulation time step $\Delta T_{s}$, are reported in Appendix C, Table C.
Size and content of the hand-crafted state observations are shown in Appendix D, Table D.

**[ZH]** 本节首先按所属外科训练赛道分组展示每个环境的各项实验配置与结果，随后探究引入深度通道或提升图像分辨率的影响。跳帧参数 $N$ 经设定后，使相邻两次观测之间的仿真时间间隔 $\Delta T_{o}$ 保持为 $0.1\text{\,}\mathrm{s}$。除非另有说明，图像观测均为分辨率 $64\times 64$ 的 RGB 图像。图像观测与状态观测均采用长度为 $4$ 的帧堆叠（frame stack）。各环境专属超参数（例如任务执行的时限与仿真时间步长 $\Delta T_{s}$）汇报于附录 C 中的表 C；手工设计状态观测的维度与具体内容列于附录 D 中的表 D。

- **人工逐句核对结论**：逐句核对全部 6 句中的核心符号与数值：跳帧参数 `$N$`、观测时间间隔 `$\Delta T_{o}$` 与 `$0.1\text{\,}\mathrm{s}$`、默认分辨率 `$64\times 64$`、帧堆叠 `$4$`、仿真步长 `$\Delta T_{s}$` 及 `附录 C 中的表 C`/`附录 D 中的表 D` 均 100% 准确对应。复核发现初译第 1 句将 `adding a depth channel or increasing image resolution` 译作“以及”略偏离原文并列析取逻辑（6.5 与 6.6 节分别消融），且第 4 句“采用帧堆叠数 $4$”语序偏生硬，已回修 `papers/translations_json/2023-LapGym.json`（block 78）分别改为“或”及“采用长度为 $4$ 的帧堆叠（frame stack）”，重编译与复检全部通过。

### 抽检段 3（原编号 `PAIR:80`）

> **[EN]** **LigatingLoop**
The environment is tested in configurations $C\in\{\text{{soft}},\ \text{{stiff}}\}$ that control the mechanical parameters of the loop.
The mechanical behavior of the loop heavily influences the difficulty of the task.
A stiff loop maintains its overall round shape, so navigating the loop over the cavity is easier compared to the soft case.
In the soft case, the agent has to learn a strategy that uses the cavity to control the shape of the loop through physical interaction, in order to make navigating the loop over the cavity possible as illustrated in Figure 10 (d).

**[ZH]** **LigatingLoop** 
该环境在 $C\in\{\text{{soft}},\ \text{{stiff}}\}$ 两种配置下进行测试，用以控制结扎套圈的力学参数。套圈的力学行为极大影响了任务难度：较硬（stiff）的套圈能保持整体圆形轮廓，因此将其套过腔体（cavity）比柔软（soft）情形容易得多；而在柔软情形下，智能体必须学会利用腔体并通过物理交互来控制套圈形状，从而使将套圈套过腔体成为可能，如图 10 (d) 所示。

- **人工逐句核对结论**：逐句核对配置集合 `$C\in\{\text{{soft}},\ \text{{stiff}}\}$`、图号引用 `图 10 (d)` 及软/硬套圈力学行为对比语义，无漏译或增补。人工复核发现初译尾句将 `uses the cavity to control the shape of the loop through physical interaction` 意译为“借助与腔体的物理接触交互来塑形套圈”，其中“塑形”在力学语境下易被误解为塑性变形，已回修 `papers/translations_json/2023-LapGym.json`（block 116）改为“利用腔体并通过物理交互来控制套圈形状，从而使将套圈套过腔体成为可能”，精准忠实于原文弹性交互机制，重编译与自动复检通过。

### 抽检段 4（原编号 `PAIR:86`）

> **[EN]** In this section, we show how our results reflect several well-known open problems in RL research.
We present overall trends in the environment parameters with the largest effect on task complexity, which include using high-dimensional image observations instead of compact state observations, cooperation between multiple agents, and multi-phase tasks.
We also discuss reward design and learning policies with safety constraints, two prominent topics in the community that are particularly relevant to surgical robotics.
By showing that these open problems are represented throughout the environment suite, we substantiate that LapGym is an appropriate proving ground for further research into these problems.

**[ZH]** 本节将阐述我们的实验结果如何映射强化学习研究中若干广为人知的开放性难题。我们将归纳对任务复杂度影响最为显著的环境参数总体趋势，包括以高维图像观测取代紧凑状态观测、多智能体协同配合以及多阶段任务。同时，我们还将讨论奖励设计与带安全约束的策略学习——这是学界备受关注且与手术机器人高度相关的两大议题。通过证明这些开放性难题贯穿整套环境套件，我们进一步佐证了 LapGym 是深入研究上述问题的理想试验台。

- **人工逐句核对结论**：逐句核对全部 4 句讨论导语：三类主要复杂度趋势（高维图像观测取代紧凑状态观测、多智能体协同、多阶段任务）、两大手术机器人关键议题（奖励设计、带安全约束的策略学习）以及 `proving ground`（试验台）均精准对应原文语义，逻辑连贯且学术中文表达自然，无需修订。

### 抽检段 5（原编号 `PAIR:102`）

> **[EN]** The goal of this software is to spur further development of RL algorithms tailored specifically for the challenges of RALS, which include low-level control as well as a difficult exploration problem.
The issue of exploration may be aided by the use of imitation learning with expert demonstrations, or with the help of model-based RL methods.
Many environments additionally require multi-agent coordination, which is a relatively little-explored topic in the field of RALS.
Finally, `sofa_env` offers an exciting benchmark for transfer learning and meta-learning approaches, since each environment can be parametrized to increase its complexity, and some environments can be modified in even more fundamental ways.
We are convinced that improving on our baseline results through solving the challenges relating to RALS and open RL problems will lead to a considerable leap towards cognitive surgical robotics.

**[ZH]** 本软件套件的目标在于激励学界研发专门应对 RALS 挑战（包括底层控制与高难度探索问题）的强化学习算法。探索难题有望借助结合专家示教的模仿学习或基于模型的强化学习方法加以缓解。此外，众多环境还涉及多智能体协同——这在 RALS 领域仍是探索相对较少的研究方向。最后，由于每个环境均可通过参数调节提升复杂度，部分环境甚至支持更根本性的改造，`sofa_env` 也为迁移学习与元学习方法提供了极具价值的基准平台。我们坚信，通过攻克与 RALS 及强化学习开放性难题相关的各项挑战来超越本文基线结果，将推动认知手术机器人迈出跨越性的一大步。

- **人工逐句核对结论**：逐句核对 5 句结论段落及术语 `模仿学习`、`基于模型的强化学习`、`多智能体协同`、`迁移学习`、`元学习`、`sofa_env`。人工复核发现初译存在三处细微过度限定：将 `low-level control` 扩写为“底层精细控制”、将 `expert demonstrations` 狭化为“人类专家示教”（前文 4.5 节指出专家轨迹也可由 RRT 自动规划生成），以及将 `more fundamental ways` 狭化为“结构改动”。已回修 `papers/translations_json/2023-LapGym.json`（block 154）逐一还原为“底层控制”“专家示教”与“更根本性的改造”，重编译与自动复检均 0 告警通过。
