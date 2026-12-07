# 脉络一：VLA 与通用机器人策略底座

> 本脉络梳理主流 Vision-Language-Action（VLA）模型与扩散/流匹配机器人策略的演进，重点核实各底座**能否以及如何接入额外传感器模态（本体状态、力/力矩、触觉）**，设立 **SmolVLA-450M 专项深度核查**（含 LeRobot 源码核对及公开力/触觉改造先例），并专门总结 **2025–2026 年关于“小型 VLA 是否够用”及“VLA 在接触丰富任务中为何失败”的受控实证分析工作**。

---

## 一、主流 VLA 与通用策略接入额外模态对比总表

| 模型（年份） | 参数规模 | 动作头类型 | 官方本体状态接法 | 接入额外力/触觉模态是否需改结构 | 备注 |
| --- | --- | --- | --- | --- | --- |
| `RT-1`（2022） | ~35M | 离散 256 桶自回归 Token | 不直接接复杂多模态（FiLM 融合图像+语言） | **需要**（需额外编码器或扩展 token） | 无预训练 VLM |
| `Diffusion Policy`（2023） | ~10M–250M | 条件去噪扩散（CNN / DiT） | 低维本体向量直接与视觉特征拼接（FiLM 或 Cross-Attn） | **极低改动**（直接拼进低维观测条件向量或独立时序编码器） | 从零训练，非预训练 VLA |
| `RT-2`（2023） | 5B / 55B | 离散文本 Token 自回归 | 无显式连续本体输入（纯图像+文本） | **需要**（除非硬编码为文本字符串或新增编码分支） | 闭源，无开源代码 |
| `Octo`（2024） | 27M / 93M | 扩散动作头（Block Transformer） | 模块化 Readout + 任务/观测 Tokenizer（原生支持加减模态） | **支持较好**（只需新增模态 Tokenizer 并局部微调） | 非 VLM 初始化，预训练于 800k OXE |
| `OpenVLA`（2024） | 7B | 离散 256 桶自回归 Token | **官方初版不支持本体状态**（仅单张第三视角 RGB + 语言，Sec. 6） | **需要**（需新增投影层与多视图/状态 token 支持） | 3–5 Hz，需用 OFT 改造 |
| `RDT-1B`（2024） | 1.2B | 扩散 Transformer（DiT） | 统一物理动作空间（128 维零填充）+ MLP 映射为条件 token | **较易**（可在统一低维物理向量或交叉注意力条件中加力通道） | 专攻双臂操作 |
| `CogACT`（2024） | ~7B+DiT | VLM 条件化的独立扩散动作模块 | 依赖 VLM 认知特征条件化 DiT 动作模块 | **较易**（可在 DiT 动作模块侧注入低维物理/力特征） | 认知与动作解耦 |
| `π0`（2024） | 3.3B（3B VLM + 300M 专家） | 独立 Action Expert 流匹配（Flow Matching） | 本体状态经线性映射作为 token 送入 **Action Expert**（与 VLM 共享注意力） | **结构自然**（大量 2025–2026 力觉 VLA 如 `ForceVLA`、`TA-VLA`、`FM-VLA`、`TacInno` 均直接在 VLM 后 / Action Expert 侧注入） | 工业/学术最主流底座 |
| `π0-FAST`（2025） | 3B | DCT 频域离散压缩自回归 Token | 同 $\pi_0$ 底座框架 | **需改/扩模态输入** | 训练提速 5×，高频灵巧动作不丢精度 |
| `OpenVLA-OFT`（2025） | 7B | 并行解码 + Action Chunk + L1/扩散头 | 官方支持可选本体状态 MLP 投影 token + 多视角（第三视角+腕部）+ FiLM | **较易**（可按本体投影方式并入状态 token 或后融合） | LIBERO 97.1%，25–50+ Hz |
| `GR00T N1`（2025） | ~2.2B（Eagle-2 VLM + DiT） | 双系统：VLM（System 2）+ DiT 流匹配（System 1） | 按具身形态配置独立 MLP 将本体状态投影送入 **DiT（System 1）** | **结构自然**（可直接扩展具身状态 MLP 或向 DiT 添加力历史条件 token） | 开源跨具身人形/双臂底座 |
| `π0.5`（2025） | ~3B+ | 混合：离散语义子任务 + Action Expert 流匹配 | 本体状态**离散化为文本 token** 输入 VLM（Sec. III） | **需改结构或离散化**（高维高频力历史不适合转文本，宜改动作专家侧） | 强调开放世界家庭泛化 |
| `FlowPolicy`（2025） | 轻量 3D 策略 | 一致性流匹配（单步推理） | 3D 点云 + 机器人状态向量条件化 | **较易**（同 Diffusion Policy，属单任务/3D 策略而非语言 VLA） | 推理提速 7× |
| `SmolVLA`（2025） | **450M**（~350M VLM + ~100M 专家） | 交错 CA/SA 流匹配 Action Expert | `n_obs_steps=1`，单步 `OBS_STATE` 零填充至 32 维经单层 `Linear` 变为 **1 个 VLM 前缀 token** | **需小改结构**（原生 32 维单步前缀会稀释高频力历史；推荐在 VLM 后注入 Action Expert 或挂轻量残差适配器，详见第三节） | 单消费级 GPU 可微调 |

---

## 二、2025–2026 年受控实证分析：小型 VLA 是否够用？VLA 在接触任务上为何失败？

> 这四篇 2026 年底最新分析性研究直接检验了 `docs/IDEA.md` 的两个根本前提——**“视觉能否看见力”**与**“SmolVLA-450M 底座的真实能力边界”**。

### When Does a Small VLA Pay Off?（2026）

- 标题：When Does a Small VLA Pay Off? A Controlled Study of SmolVLA and Diffusion Policy on PushT
- 作者 / 机构：Aniello Raffaele Patrone；独立研究者
- 发表处：arXiv:2612.05650（2026-12）
- 链接：https://arxiv.org/abs/2612.05650 ；代码：https://github.com/nellopai/pusht-vla
- 核对深度：全文
- 一句话：在单消费级 GPU 与窄域任务（PushT，固定 100 初始位姿×3 种子配对检验）下严格对照 SmolVLA-450M 与从零训练的 Diffusion Policy，揭示**默认冻结视觉编码器的 SmolVLA 极度脆弱，而仅解冻视觉编码器即可逆转为最准最鲁棒策略**。
- 输入模态：RGB / 本体状态 / 语言（PushT 单指令基准）
- 力信号的用法：没用（纯视觉-运动控制受控实验）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：刚体平面推动对齐（PushT 接触推动任务，100 固定起点×3 种子，外加高斯像素噪声与缺省指令扰动）
- 实验平台：仿真（PushT）+ 笔记本/消费级 GPU（测算等步数、等算力与 10 步 DDIM 推理延迟）
- 解决的难点：打破“VLA 默认 recipe 一定强于从零训练专用策略”的盲信，以严格配对显著性检验拆解步数、算力与冻结策略的混淆因素
- 留下的局限：仅验证单一 2D 平面推动任务，未涉及 3D 接触装配或力觉输入；但**其对 SmolVLA 默认微调配方的诊断对本 idea 具有立竿见影的工程与审稿价值**
- 关键数字：相同 20k 训练步下 SmolVLA 默认配方（42%）显著胜过 Diffusion Policy（10%）；但**等训练算力下两者持平，且默认冻结视觉的 SmolVLA 在高斯像素噪声或去掉训练指令时直接坍塌**；**仅解冻视觉编码器微调**后 SmolVLA 成功率跃升至 68%（扰动下仍保持 54–61%），成为全研究最准且最鲁棒方案；10 步 DDIM 下 Diffusion Policy 在笔记本 GPU 上块推理仅 212 ms（Abstract、Table 1、Table 2）
- 与本 idea 的关系：关键方法论警示（直接指导 SmolVLA 微调策略与审稿人关于“为何不用 Diffusion Policy”的质疑回应）
- 核对人与日期：Gemini，2026-12-06

### Imitation Policies Fail Between Contacts（2026）

- 标题：Imitation Policies Fail Between Contacts: From Target Capability to Data Requirements
- 作者 / 机构：Jiaqian Zhu, Yang Zhang；独立研究者、北得克萨斯大学（University of North Texas）
- 发表处：arXiv:2612.05635（2026-12）
- 链接：https://arxiv.org/abs/2612.05635 ；代码：未公开
- 核对深度：全文
- 一句话：横向测试 784 个策略（涵盖 3 种模仿学习算法和 5 种 VLA）后发现一个反直觉结论：即便在最大数据量下，74–95% 的失败 rollout 并非死在接触阶段，而是死在“接触前/接触间的自由空间段”，接触建立前的示教覆盖密度比总数据量更能预测成功率。
- 输入模态：视觉 + 本体状态 + 语言（横向评估 5 种 VLA 与 3 种模仿策略）
- 力信号的用法：未直接将力作为策略输入，而是用仿真接触事件切分轨迹以统计失败阶段分布并构建 DEMAND 熟悉度数据预测框架
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：多类仿真操作任务（含动作、观测、延迟和物体位姿 4 种扰动）
- 实验平台：纯仿真大规模评测（784 个策略，含 3 种 IL 与 5 种 VLA）
- 解决的难点：解释“为什么接触约束本身往往能衰减误差，反而是进入接触前的自由空间段缺少物理约束而放大累积误差”，提出训练前预测数据需求与加权接触前帧的方法 DEMAND
- 留下的局限：纯刚体仿真研究，未分析弱刚性弹性构件“接触即变形/屈曲”引发的接触阶段失败；但提醒我们在分析装配失败时必须拆分“接触前对准失败”与“接触中力/形变超限失败”
- 关键数字：最大数据规模下 74–95% 失败发生在接触间自由空间；删去接触前帧使成功率跌至 28.7%（低于删去接触帧的 36.2%）；200 条示教下上采样接触前帧达 41.1%（vs 上采样接触帧 34.3%）；DEMAND 训练前预测与真实能力排名相关性达 Spearman 0.84（vs 仅看数据量的 0.35）（Abstract）
- 与本 idea 的关系：背景 / 实证基准警示（审稿人常质疑失败归因；同时提供 2026 年纯仿真大规模实证研究获认可的写作范例）
- 核对人与日期：Gemini，2026-12-06

### Can Visual World Models See Force?（2026）

- 标题：Can Visual World Models See Force?
- 作者 / 机构：Felix Tristram, Benjamin D. Killeen, Nassir Navab；慕尼黑工业大学（TUM）、慕尼黑机器学习中心（MCML）
- 发表处：arXiv:2611.34422（2026-11）
- 链接：https://arxiv.org/abs/2611.34422 ；代码：未公开
- 核对深度：全文
- 一句话：用统一轻量线性探针系统检测 13 个主流视觉编码器、视频世界模型（最大 14B）和机器人 VLA，定量证明它们大多能看出“何时发生接触”，但**几乎全部无法还原“施加了多大的力”**（多数甚至不如直接猜均值），且**机器人动作后训练并不能自动带来力感知**。
- 输入模态：RGB 视频（冻结特征提取）+ 同步真实力传感器标签（Hoi! 与 RH20T 数据集）
- 力信号的用法：仅作探针回归监督目标（评估冻结视觉/世界模型/VLA 表征能否线性解码接触力幅值及变化趋势）
- 是否有显式的形变或物体物理状态表征：无（专门探查隐式视觉表征中是否存在物理隐变量“交互力”）
- 对象与任务：多类日常与机器人接触交互（Hoi! 数据集与大规模 RH20T 机器人力-视同步数据集）
- 实验平台：离线大规模真实多模态数据集探针评估（13 个模型，含匹配的基础模型与机器人后训练 VLA/世界模型如 DreamZero、Cosmos、Wan 14B、V-JEPA 2.1、DINOv3）
- 解决的难点：首次跨图像/视频/世界模型/VLA 给出严谨的否定证据，击碎“只要把视频世界模型和机器人数据做大，模型就能自然看懂交互力”的假设
- 留下的局限：只探查了接触力幅值而未探查弹性构件内部形变场；但证明了唯有引入**显式力监督或力传感输入**才能让模型真正感知交互力
- 关键数字：正文 Sec. 1 明确共探查 **13 个不同模型**（覆盖图像/几何编码器、自监督视频编码器、生成式世界模型及 VLM/策略模型）；在 Hoi! 上几乎全部压缩实测力幅范围，多数 $R^2<0$（比直接预测平均接触力还差）；即便最强的 1B 参数 V-JEPA 解释方差也有限，而高达 14B 参数的视频世界模型反而低于 V-JEPA；4 组“基座 vs 机器人后训练”对照中仅 DreamZero 在 Hoi! 上追踪略好，在 RH20T 上无优势（Abstract、Sec. 1、Sec. 3）
- 与本 idea 的关系：极强动机支撑（直接从 2026 年最新实证支撑 `docs/IDEA.md`“仅靠视觉难以准确感知受力形变”的核心命题）
- 核对人与日期：Gemini，2026-12-06

### From 12 to 200 Demonstrations（2026）

- 标题：From 12 to 200 Demonstrations: How ACT, Diffusion Policy, SmolVLA and $\pi_{0.5}$ Scale on a Low-Cost Arm
- 作者 / 机构：Simon Cowling；fysical.ai（丹麦）
- 发表处：arXiv:2610.37170（2026-10）
- 链接：https://arxiv.org/abs/2610.37170 ；代码：未公开
- 核对深度：全文
- 一句话：在低成本真机 SO-101 臂上开展 1,340 次受控物理评测，绘制 ACT、Diffusion Policy、SmolVLA 和 $\pi_{0.5}$ 在 12–200 条示教上的缩放曲线，暴露出 **SmolVLA 在 47% 的真机回合中根本无法启动运动（initiation failure）**，且 10 次评测的抽样噪声高达 ±2/10。
- 输入模态：RGB / 本体状态 / 语言（LeRobot 统一接口）
- 力信号的用法：没用
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：刚体抓取放置（含两个干扰物，12/25/50/100/200 嵌套示教子集，四阶段阶梯评分：启动→到达→搬运→交付）
- 实验平台：真机低成本机械臂 SO-101（LeRobot v0.6.2，1,340 次打分回合，126 组固定位姿测试块）
- 解决的难点：在严格统一硬件和固定位姿下揭示不同策略的小样本优势反转（极少示教下 $\pi_{0.5}$ 领先，100+ 示教后从零训练的 ACT 反超达 37/40）以及遥操作开头静止帧诱发的策略僵死陷阱
- 留下的局限：仅评估单一项非接触丰富的抓取放置任务，固定步数存在过拟合/欠训练耦合；但**对使用 SmolVLA 的工程风险（空闲前导帧裁剪、启动僵死监控、至少 20+ 回合评测统计显著性）敲响直接警钟**
- 关键数字：$\pi_{0.5}$ 动作专家微调在 12/25 示教时达 16/40 与 28/40 并稳定在 ~70%（而 LoRA 微调仅 4/110，远低于动作专家微调 130/200）；ACT 在 100 示教达 37/40；**SmolVLA 与 Diffusion Policy 峰值仅约 50%，且 SmolVLA 在 47% 的回合中完全未启动运动**；同一权重复测 10 回合平均波动达 2/10（Abstract、Sec. 4）
- 与本 idea 的关系：重要工程警示（使用 SmolVLA-450M 做实验时必须排查启动僵死、验证微调方式并确保足够评测回合数）
- 核对人与日期：Gemini，2026-12-06

---

## 三、SmolVLA 专项深度核查

### SmolVLA（2025）

- 标题：SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics
- 作者 / 机构：Mustafa Shukor, Dana Aubakirova, Francesco Capuano, Pepijn Kooijmans, Remi Cadene 等；Hugging Face、索邦大学、valeo.ai、巴黎萨克雷高师
- 发表处：arXiv:2506.01844（2025-06）
- 链接：https://arxiv.org/abs/2506.01844 ；代码：https://github.com/huggingface/lerobot （已开源权重与 LeRobot 集成）
- 核对深度：全文 + 源码核对（`lerobot` 中 `configuration_smolvla.py` 与 `modeling_smolvla.py`）
- 一句话：基于截断至前 16 层的轻量 VLM（SmolVLM2）搭配 0.75 倍宽交错注意力的 Flow Matching 动作专家，打造总计 450M 参数、仅靠不足 3 万条社区开源数据预训练、可在单张消费级 GPU 微调并支持异步块推理的开源小型 VLA。
- 输入模态：多视角 RGB（单帧不切分图块，经 pixel shuffle 压至每帧仅 64 个视觉 token）/ 语言指令 / 单步机器人本体状态（`OBS_STATE`）
- 力信号的用法：官方原生未接入任何力/力矩或触觉信号（本体状态默认仅含关节角/夹爪状态）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：刚体桌面操作（仿真 LIBERO 40 任务、Meta-World MT50；真机 SO-100 抓放/堆叠/分拣、SO-101 乐高抓放）
- 实验平台：仿真（LIBERO、Meta-World）+ 真机低成本臂（SO-100、SO-101，无外置力传感器）
- 解决的难点：将十亿级 VLA 的训练与部署门槛降至单消费级 GPU 乃至 CPU，并提出异步动作块推理栈解耦感知预测与控制执行
- 留下的局限：（1）底模 SmolVLM2 主要在文档阅读与 OCR 数据上预训练，论文 Sec. 6 自承未必最优于物理交互；（2）官方默认微调冻结视觉主干，被 2026 受控研究（`2612.05650`、`2610.37170`）证实易受像素噪声坍塌与真机启动僵死影响；（3）单步 `state_proj`（`max_state_dim=32`）难以直接容纳高频长窗口力历史
- 关键数字：
  - **参数与架构**：总参数 **450M**，其中 VLM 主干取 SmolVLM2（SigLIP + SmolLM2）前 **16 层**（`num_vlm_layers=16`，减半层数），Flow Matching Action Expert 约 **100M** 参数（隐藏宽度为 VLM 的 `0.75` 倍，交错 Cross-Attention 与因果 Self-Attention，动作块长 `chunk_size=50`，默认去噪步数 `num_steps=10`）（Sec. 3.1、Sec. 4.3、`configuration_smolvla.py`）。
  - **训练数据与算力**：仅用公开社区数据集 **<30k episodes（约 10M 帧）** 预训练（比同期 VLA 少一个数量级）；预训练用 4 GPU 完成全项目约 **30k GPUh**，相比 $\pi_0$（3.3B）**训练快约 40%、显存低约 6 倍**；**LeRobot 下游微调可在单张消费级 GPU（如单张 24 GB RTX 3090/4090）完成**（`bfloat16` + `torch.compile()`，仿真 100k 步 / 真机 200k 步，batch=64，论文注明更少步数亦可达到相近性能）（Sec. 3.2、Sec. 4.3、Table 1）。
  - **官方基准成绩**：
    - LIBERO（仅 VLM 初始化，未用机器人预训练）：平均 **87.3%**（Spatial 90 / Object 96 / Goal 92 / Long 71，Table 2）；
    - Meta-World MT50：平均 **57.3%**（Easy 82.5 / Med 41.8 / Hard 45.0 / Very Hard 60.0，优于 Diffusion Policy 10.5% 与 $\pi_0$ 47.9%，Table 2）；
    - 真机 SO-100（多任务 + VLA 预训练）：平均 **78.3%**（Pick-Place 75 / Stacking 90 / Sorting 70，优于 ACT 48.3% 与 $\pi_0$ 61.7%，Table 3 & Table 5）；
    - 真机 SO-101（Pick-Place-Lego 单任务）：分布内 **90%**、分布外 **50%**（vs ACT 70% / 40%，Table 4）。
- 与本 idea 的关系：拟采用底座模型（`docs/IDEA.md` 选定底座）
- 核对人与日期：Gemini，2026-12-06

#### SmolVLA 源码状态输入核查与公开“加力/触觉”改造先例

1. **官方源码状态输入机制**（核对自 `huggingface/lerobot` 中 `configuration_smolvla.py` 与 `modeling_smolvla.py`）：
   - `configuration_smolvla.py`：`n_obs_steps=1`（L28），`max_state_dim=32`（L41），默认微调冻结视觉与 VLM 主干（`freeze_vision_encoder=True`, `train_expert_only=True`, `train_state_proj=True`，L69–71）。
   - `modeling_smolvla.py`：在 `prepare_state` 中强制截取最后一帧 `batch[OBS_STATE][:, -1, :]`（L464）并零填充至 32 维（L465）；在 `embed_prefix` 中通过单层线性层 `self.state_proj = nn.Linear(32, text_hidden_size)`（L561, L671）将全部本体状态压成 **1 个前缀 token** 拼在视觉和语言 token 之后（且注意力掩码不允许前面图像/文本反向注意状态 token），然后所有 VLM 16 层前缀特征通过交错 Cross-Attention 喂给 Flow Matching Action Expert 的动作后缀（`chunk_size=50` 个动作 token）。
2. **公开的“在 SmolVLA 上加力/触觉”先例（已核实 4 篇直接改造 + 1 篇直接评测基线，均详见脉络二）**：
   - `HapticVLA`（2603.15257）：直接以 SmolVLA 为底座，训练期接入 128 维触觉隐表示作为辅助监督/对齐，推理时无需触觉传感器，脆弱抓取任务明显超越原生 SmolVLA；
   - `VT-Bridge`（2609.22606）：保持预训练 SmolVLA（及 $\pi_0$）完全冻结，在外部挂接轻量级流匹配残差视触觉适配器修正动作块，在紧公差插装等任务大幅提升；
   - `ForceRFT`（2609.22840）：以 SmolVLA 作为冻结基础 VLA，外接力觉引导的残差 RL 精细修正力敏接触装配动作；
   - `MIM-VLA`（2610.08425）：以 SmolVLA 为主要验证底座之一，将夹爪电机电流/力矩历史编码为隐式物理交互表征注入策略；
   - `ZeroTouch`（2609.21726）：在物理力敏抓取基准上直接评测原生视觉 SmolVLA，在未见物体/未见抓位/负载变化三工况下成功率仅为 **10% / 25% / 35%**（暴露纯视觉 SmolVLA 在力敏任务上的严重短板）。

---

## 四、其余主流 VLA 与通用策略底座（按年份从新到旧）

### $\pi_{0.5}$（2025）

- 标题：$\pi_{0.5}$: a Vision-Language-Action Model with Open-World Generalization
- 作者 / 机构：Physical Intelligence（Kevin Black, Noah Brown, Chelsea Finn, Karol Hausman, Sergey Levine 等）
- 发表处：arXiv:2504.16054（2025-04）
- 链接：https://arxiv.org/abs/2504.16054 ；代码：已开源部分推理/微调支持（openpi 生态）
- 核对深度：全文
- 一句话：在 $\pi_0$ 基础上引入异构协同训练（多具身机器人、高层语义子任务预测、目标检测与网页多模态数据）和先离散预训练、后流匹配动作专家后训练的两阶段架构，首次实现在完全未见真实家庭中的端到端长时程移动操作泛化。
- 输入模态：多视角 RGB / 语言指令 / 机器人本体状态（离散化为文本 token 输入）
- 力信号的用法：没用（Sec. VI 明确将“需要施力拉开难拉的抽屉/柜门”列为现存局限）
- 是否有显式的形变或物体物理状态表征：无形变表征；有显式高层语义子任务规划与物体检测框辅助预测
- 对象与任务：开放世界家庭整理（在全新真实家庭中清理厨房与卧室、叠被子、擦拭污渍、收盘入水槽）
- 实验平台：真机移动双臂操作平台（约 100 个真实家庭 400 小时数据 + 跨具身/网页协同数据）
- 解决的难点：证明跨源异构协同训练与“语义子任务预测 → 低层流匹配动作”分层推理是 VLA 走出实验室实现开放世界泛化的关键
- 留下的局限：无力/触觉闭环（在物理阻力大的真实柜门/拉手上仍失败，Sec. VI）；本体状态转文本的设计不适合高频连续力历史信号
- 关键数字：预训练结合 400 小时移动操作数据（约 100 家庭）与网页/子任务数据，后训练 80k 步；在全新未见真实住宅完成 10–15 分钟级长时程家务任务（Abstract、Sec. IV）
- 与本 idea 的关系：背景 / 主流 VLA 范式标杆（同时在 `FabricBench` 2026 与 `From 12 to 200` 2026 中作为核心对比底座）
- 核对人与日期：Gemini，2026-12-06

### GR00T N1（2025）

- 标题：GR00T N1: An Open Foundation Model for Generalist Humanoid Robots
- 作者 / 机构：NVIDIA（Johan Bjorck, Linxi "Jim" Fan, Yuke Zhu 等）
- 发表处：arXiv:2503.14734（2025-03）
- 链接：https://arxiv.org/abs/2503.14734 ；代码：已开源（NVIDIA Isaac-GR00T）
- 核对深度：全文
- 一句话：提出面向通用人形与多具身机器人的开源双系统 VLA——System 2 用 NVIDIA Eagle-2 VLM 中间层做视觉-语言理解，System 1 用跨具身 MLP 状态投影+DiT 流匹配生成实时动作块，并用“真机+仿真+人类视频潜动作”数据金字塔协同训练。
- 输入模态：多视角 RGB（pixel shuffle 压至 64 token/帧）/ 语言指令 / 具身特定本体状态（经独立 MLP 送入 DiT）
- 力信号的用法：官方初版未原生接入 6D F/T 力历史，但其独立具身状态投影进 System 1 DiT 的双系统结构极易扩展接入高频力编码（已被 `PaCo-VLA` 等 2026 力觉工作采用或借鉴）
- 是否有显式的形变或物体物理状态表征：无（面向无动作人类视频引入了潜动作码本与逆动力学模型）
- 对象与任务：单臂、双臂与人形桌面抓取搬运、容器放置与双臂协同操作
- 实验平台：多套仿真基准（含 DexMimicGen 合成轨迹）+ 真机 Fourier GR-1 人形双臂机器人
- 解决的难点：用“VLM 中间层特征 + 独立 DiT 流匹配”兼顾语义泛化与高频连续控制，并用潜动作统一利用人类视频、仿真和真机三层数据金字塔
- 留下的局限：论文自承聚焦短时程桌面视觉操作，不含接触力闭环与弹性结构件变形建模
- 关键数字：使用 Eagle-2 中间层（非末层）特征同时提速推理并提高成功率；每帧压至 64 视觉 token；在多具身仿真基准与 GR-1 真机双臂任务上显著优于模仿学习基线（Abstract、Sec. 2）
- 与本 idea 的关系：背景 / 备选开源双系统 VLA 底座（若未来升级至双臂大薄板装配，是比 SmolVLA 更强的双系统架构参考）
- 核对人与日期：Gemini，2026-12-06

### OpenVLA-OFT（2025）

- 标题：Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success
- 作者 / 机构：Moo Jin Kim, Chelsea Finn, Percy Liang；斯坦福大学（Stanford University）
- 发表处：Robotics: Science and Systems (RSS) 2025（arXiv:2502.19645）
- 链接：https://arxiv.org/abs/2502.19645 ；代码：项目页 https://openvla-oft.github.io
- 核对深度：全文
- 一句话：针对原生 OpenVLA 自回归推理过慢（3–5 Hz）及微调效果差的问题，提出并行解码 + 动作块 + 连续 L1 回归头 + 多视角/本体状态支持 + FiLM 语言调制的优化微调配方，把 LIBERO 成功率推至 97.1% 并将吞吐提至 25–50+ Hz。
- 输入模态：第三视角 RGB + 腕部 RGB + 可选本体状态 + 语言指令（经 FiLM 注入视觉特征防忽略指令）
- 力信号的用法：官方初版未接力传感器，但开放连续动作头与状态投影接口，已被 `ForceVLA` 之外的多篇 2025–2026 论文（如 `Tactile-VLA`、`PhysVLA`）用作改造底座
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：刚体桌面与双臂 ALOHA 操作（LIBERO 四套件与真实双臂任务）
- 实验平台：仿真（LIBERO，500 trials/套件）+ 真机 ALOHA 双臂平台（A100 推理测速）
- 解决的难点：打破“大参数自回归 VLA 无法高速控制”的瓶颈，同时发现腕部相机易诱发策略忽略语言指令的伪相关并用 FiLM 有效修复
- 留下的局限：L1 回归在高度多模态示范分布下弱于扩散/流匹配头（Sec. VI 自承）；无力觉闭环，7B 参数在单卡资源下远重于 SmolVLA
- 关键数字：并行解码+动作块较原自回归 OpenVLA 在 LIBERO 绝对提升 14%，完整 OpenVLA-OFT 达 **97.1%** 平均成功率，实现 25–50+ Hz 控制频率（Abstract、Table I、Table II）
- 与本 idea 的关系：背景 / 可借用的技术（FiLM 调制防模态忽略、并行动作块微调范式）
- 核对人与日期：Gemini，2026-12-06

### $\pi_0$-FAST（2025）

- 标题：FAST: Efficient Action Tokenization for Vision-Language-Action Models
- 作者 / 机构：Karl Pertsch, Kyle Stachowicz, Brian Ichter, Danny Driess, Suraj Nair, Quan Vuong, Oier Mees, Chelsea Finn, Sergey Levine；Physical Intelligence、UC Berkeley、Stanford
- 发表处：arXiv:2501.09747（2025-01）
- 链接：https://arxiv.org/abs/2501.09747 ；代码：已开源 FAST+ 通用动作分词器
- 核对深度：仅摘要
- 一句话：基于离散余弦变换（DCT）+ BPE 提出频域动作序列分词器 FAST，解决传统逐维逐帧分桶在高频灵巧动作上信息压缩差与失效问题，接入 $\pi_0$ 后匹配扩散/流匹配 VLA 性能而将训练提速最高 5 倍。
- 输入模态：RGB / 语言 / 本体状态（适配自回归 VLA 架构）
- 力信号的用法：没用（聚焦动作输出端的频域压缩分词）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：高频灵巧操作（10k 小时跨具身多机器人数据）
- 实验平台：多机器人真机与通用评估（1M 条真实轨迹训练通用分词器 FAST+）
- 解决的难点：突破自回归 VLA 在高控制频率下动作 token 序列过长、相邻帧高度冗余导致学不到精细动态动作的瓶颈
- 留下的局限：无力觉输入与形变感知；流匹配（Flow Matching）在连续实时精细接触调控上仍是 2025–2026 力觉 VLA 更常见选择
- 关键数字：在 10k 小时机器人数据上匹配扩散 VLA 性能并将训练时间缩短最高 **5×**；FAST+ 训练于 1M 条真实轨迹（Abstract）
- 与本 idea 的关系：背景（解释为何 `docs/IDEA.md` 选择 Flow Matching 而非传统离散分桶自回归）
- 核对人与日期：Gemini，2026-12-06

### FlowPolicy（2025）

- 标题：FlowPolicy: Enabling Fast and Robust 3D Flow-Based Policy via Consistency Flow Matching for Robot Manipulation
- 作者 / 机构：Qinglun Zhang, Zhen Liu, Haoqiang Fan, Guanghui Liu, Bing Zeng, Shuaicheng Liu；电子科技大学、旷视科技（Megvii）
- 发表处：Proceedings of the AAAI Conference on Artificial Intelligence (AAAI) 2025, Vol. 39, No. 14, pp. 14754–14762
- 链接：https://doi.org/10.1609/aaai.v39i14.33617 ；代码：未核实
- 核对深度：仅摘要
- 一句话：将一致性流匹配（Consistency Flow Matching）引入 3D 点云条件化的机器人策略，通过对速度场施加自一致性正则实现**单步推理生成动作**，在保持成功率的同时提速 7 倍。
- 输入模态：3D 点云 + 机器人状态（非大语言 VLA）
- 力信号的用法：没用
- 是否有显式的形变或物体物理状态表征：无（仅使用输入点云几何编码）
- 对象与任务：刚体与灵巧手操作（Adroit、Meta-World 仿真基准）
- 实验平台：仿真（Adroit、Meta-World）
- 解决的难点：缓解传统多步扩散/流匹配策略反复去噪带来的推理延迟问题
- 留下的局限：不含语言指令理解与 VLM 预训练先验，未接入接触力觉与弹性体形变约束
- 关键数字：在 Adroit 与 Meta-World 上实现 **7×** 推理加速并保持极具竞争力的平均成功率（Abstract）
- 与本 idea 的关系：背景 / 可借用的技术（一致性流匹配可将 SmolVLA 的 10 步去噪进一步压低以满足高频接触闭环）
- 核对人与日期：Gemini，2026-12-06

### $\pi_0$（2024）

- 标题：$\pi_0$: A Vision-Language-Action Flow Model for General Robot Control
- 作者 / 机构：Physical Intelligence（Kevin Black, Noah Brown, Danny Driess, Chelsea Finn, Karol Hausman, Sergey Levine 等）
- 发表处：Robotics: Science and Systems (RSS) 2025（arXiv:2410.24164，2024-10）
- 链接：https://arxiv.org/abs/2410.24164 ；代码：已开源官方代码与权重（Physical-Intelligence/openpi）
- 核对深度：全文
- 一句话：开创“3B PaliGemma VLM 主干 + 300M 独立 Flow Matching Action Expert”的混合架构，在大规模跨具身数据（7 种构型 68 任务 + OXE）上预训练，实现高达 50 Hz 的流畅连续动作块生成（如叠衣服、装纸盒）。
- 输入模态：多视角 RGB（2–3 路）/ 语言指令 / 机器人本体状态（经投影直接送入 Action Expert）
- 力信号的用法：官方初版未接入接触力传感器；但其“VLM 语义前缀 + 独立 Action Expert 流匹配后缀”结构已成为 2025–2026 年力觉/触觉 VLA（`ForceVLA`、`ForceVLA2`、`TA-VLA`、`FM-VLA`、`TacInno`、`VT-Bridge` 等）的事实标准底座
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：刚体与柔性日常物（叠衣服、桌面清理、组装纸盒等十余分钟长时程灵巧任务）
- 实验平台：真机 7 种不同机器人平台（单臂、双臂、移动操作臂，10,000 小时跨具身数据）
- 解决的难点：彻底克服离散动作自回归在高频灵巧连续操作中的量化误差与延迟瓶颈，同时保留 VLM 互联网语义知识
- 留下的局限：未显式利用力/触觉闭环，3.3B 参数对小实验室微调显存与算力门槛仍显著高于 SmolVLA-450M
- 关键数字：总参数 3.3B（PaliGemma 3B + Action Expert 300M），预训练于 10,000 小时跨具身数据（7 构型 68 任务 + 全量 OXE），默认动作块长 $H=50$、控制频率达 50 Hz（Sec. IV、Sec. V）
- 与本 idea 的关系：核心范式源头（SmolVLA 是其轻量开源化平替，且大量竞争者直接在 $\pi_0$ 上加力觉）
- 核对人与日期：Gemini，2026-12-06

### CogACT（2024）

- 标题：CogACT: A Foundational Vision-Language-Action Model for Synergizing Cognition and Action in Robotic Manipulation
- 作者 / 机构：Qixiu Li, Yaobo Liang, Zeyu Wang, Jiaolong Yang, Baining Guo 等；微软亚洲研究院（MSRA）等
- 发表处：arXiv:2411.19650（2024-11）
- 链接：https://arxiv.org/abs/2411.19650 ；代码：摘要称已在项目页开源
- 核对深度：仅摘要
- 一句话：将 VLA 解耦为“VLM 认知模块 + 独立扩散 Transformer（DiT）动作模块”，证明组件化扩散动作头在性能与缩放规律上远胜直接把动作量化为 VLM 文本词元。
- 输入模态：RGB / 语言（VLM 认知输出条件化扩散动作模块）
- 力信号的用法：没用
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：多具身刚体桌面操作（仿真与真机共 5 种机器人具身）
- 实验平台：仿真 + 5 种真实机器人平台
- 解决的难点：阐明 VLM 认知表示与高频连续动作生成需要不同建模容量，解耦设计显著提升动作精度与跨具身适应性
- 留下的局限：无力/触觉与弹性形变建模，7B 级体量较重
- 关键数字：在同等 7B 参数量下平均成功率在仿真中超越 OpenVLA 超过 **35%**、在真机中超越 **55%**，并在仿真中以小得多的体量超越 RT-2-X（55B）**18%** 绝对成功率（Abstract）
- 与本 idea 的关系：背景（确立“VLM 认知 + 扩散/流匹配动作专家”解耦范式的代表作之一）
- 核对人与日期：Gemini，2026-12-06

### RDT-1B（2024）

- 标题：RDT-1B: a Diffusion Foundation Model for Bimanual Manipulation
- 作者 / 机构：Songming Liu, Lingxuan Wu, Bangguo Li, Hengkai Tan, Hang Su, Jun Zhu 等；清华大学
- 发表处：ICLR 2025（arXiv:2410.07864，2024-10）
- 链接：https://arxiv.org/abs/2410.07864 ；代码：已开源（thu-ml/RoboticsDiffusionTransformer）
- 核对深度：全文
- 一句话：提出 12 亿参数双臂操作扩散基础模型（DiT），通过“物理可解释统一动作空间”与 QKNorm/RMSNorm 稳定大规模异构多机器人预训练，并用 6k+ 自建双臂数据微调实现少样本灵巧双臂泛化。
- 输入模态：多视角 RGB / 语言指令 / 机器人本体状态（映射至统一 128 维物理空间）+ 控制频率
- 力信号的用法：官方初版未接入腕部 6D 力历史，但统一物理状态向量设计支持扩展物理量通道（已被 `TA-VLA` 等后续工作对比或改造）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：双臂灵巧操作（含倒水、拧瓶盖、操控机器狗等高度多模态双臂任务）
- 实验平台：真机 ALOHA 双臂平台（6k+ 自建双臂轨迹微调）+ 大规模多机器人预训练池
- 解决的难点：用扩散模型解决双臂动作空间高维强多模态问题，用物理统一向量打破跨具身数据孤岛，用 QKNorm/RMSNorm 抑制物理数值剧烈波动引发的训练发散
- 留下的局限：未接入实时力/触觉反馈，缺乏弱刚性结构件形变约束意识
- 关键数字：1.2B 参数 DiT 架构，6k+ 双臂轨迹微调后可凭 1–5 条示教快速学会新技能，实现未见物体/场景零样本泛化（Abstract、Sec. 3）
- 与本 idea 的关系：背景 / 技术参考（针对物理量数值尺度不稳导致的梯度爆炸，其 QKNorm/RMSNorm 对接入宽动态范围接触力很有参考价值）
- 核对人与日期：Gemini，2026-12-06

### OpenVLA（2024）

- 标题：OpenVLA: An Open-Source Vision-Language-Action Model
- 作者 / 机构：Moo Jin Kim, Karl Pertsch, Siddharth Karamcheti, Sergey Levine, Percy Liang, Chelsea Finn 等；斯坦福大学、UC Berkeley、TRI、Google DeepMind 等
- 发表处：Conference on Robot Learning (CoRL) 2024（arXiv:2406.09246）
- 链接：https://arxiv.org/abs/2406.09246 ；代码：https://openvla.github.io （全开源）
- 核对深度：全文
- 一句话：首个广泛采用的 7B 全开源 VLA，融合 DINOv2+SigLIP 双视觉编码器与 Llama 2 主干，在 970k OXE 真机轨迹上预训练并将 7 维动作离散为词元自回归输出，以 1/7 参数量超越闭源 RT-2-X（55B）16.5%。
- 输入模态：单张第三视角 RGB + 语言指令（Sec. 6 明确指出初版不支持本体状态、多视角或历史帧）
- 力信号的用法：没用
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：单臂多任务桌面操作（29 项跨具身真实任务，BridgeData V2 与 Franka 微调）
- 实验平台：真机多臂平台（WidowX、Franka 等，支持消费级 GPU LoRA 微调与量化部署）
- 解决的难点：建立开源 VLA 生态与 LoRA 高效微调范式，验证 DINOv2（空间）+ SigLIP（语义）双视觉特征融合对操作的关键价值
- 留下的局限：仅支持单帧单视角 RGB、无本体状态、离散自回归仅 3–5 Hz，在力敏任务上极易压坏物体或失败（如 `ZeroTouch` 评测中仅 25%/40%/55%）
- 关键数字：7B 参数、970k 真机轨迹预训练；跨 29 任务绝对成功率超越 RT-2-X（55B）**16.5%**，微调多任务场景超越从零训练 Diffusion Policy **20.4%**（Abstract）
- 与本 idea 的关系：背景 / 开源 VLA 里程碑
- 核对人与日期：Gemini，2026-12-06

### Octo（2024）

- 标题：Octo: An Open-Source Generalist Robot Policy
- 作者 / 机构：Octo Model Team（Dibya Ghosh, Homer Walke, Karl Pertsch, Kevin Black, Oier Mees, Chelsea Finn, Sergey Levine 等）；UC Berkeley、Stanford 等
- 发表处：Robotics: Science and Systems (RSS) 2024（arXiv:2405.12213）
- 链接：https://arxiv.org/abs/2405.12213 ；代码：已开源（octo-models/octo）
- 核对深度：仅摘要
- 一句话：在 800k OXE 轨迹上预训练的轻量开源通用 Transformer 扩散策略，采用模块化块注意力结构，原生支持在消费级 GPU 上数小时内通过新增观测/动作 Tokenizer 快速适配新传感器模态与新机器人平台。
- 输入模态：RGB / 语言指令或目标图像 / 可插拔扩展观测模态（如本体状态、腕部相机等）
- 力信号的用法：原生未预训练力模态，但块注意力设计允许微调时直接插入新传感器 token（如 `FuSe` 基于类似通用策略扩展异构触觉/力模态）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：多机器人跨具身桌面操作（9 个真实机器人平台）
- 实验平台：9 种真实机器人平台（消费级 GPU 数小时微调）
- 解决的难点：早期解决通用策略跨观测空间与跨动作空间灵活微调的架构问题
- 留下的局限：无互联网预训练 VLM 语义主干，零样本语义推理与复杂指令泛化明显弱于后续 OpenVLA / $\pi_0$
- 关键数字：800k OXE 轨迹预训练，在 9 个真实机器人平台上验证可快速适配新观测与动作空间（Abstract）
- 与本 idea 的关系：背景 / 架构参考（模块化石英块注意力易于插拔异构传感模态）
- 核对人与日期：Gemini，2026-12-06

### RT-2（2023）

- 标题：RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control
- 作者 / 机构：Anthony Brohan, Noah Brown, Danny Driess, Chelsea Finn, Karol Hausman, Sergey Levine 等；Google DeepMind
- 发表处：Conference on Robot Learning (CoRL) 2023（arXiv:2307.15818）
- 链接：https://arxiv.org/abs/2307.15818 ；代码：未公开
- 核对深度：仅摘要
- 一句话：正式提出“Vision-Language-Action（VLA）”概念，将机器人离散动作直接编码为自然语言词元，与互联网规模 VQA 图文数据联合微调超大 VLM（最高 55B），涌现出未见物体泛化与思维链推理能力。
- 输入模态：RGB / 自然语言指令
- 力信号的用法：没用
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：桌面移动抓取、语义推理与符号指令跟随（6,000 次真机评估回合）
- 实验平台：Google 真实移动操作机器人车队
- 解决的难点：首次证明可将互联网多模态大模型直接端到端转化为具备涌现语义泛化的机器人控制器
- 留下的局限：完全闭源、推理极慢、仅离散动作且无本体与力觉闭环，无法完成精细接触装配
- 关键数字：完成 **6k** 次真机评估试验，展现出未见物体泛化、符号理解和多阶段思维链语义推理涌现能力（Abstract）
- 与本 idea 的关系：背景（VLA 领域定义性奠基论文）
- 核对人与日期：Gemini，2026-12-06

### Diffusion Policy（2023）

- 标题：Diffusion Policy: Visuomotor Policy Learning via Action Diffusion
- 作者 / 机构：Cheng Chi, Zhenjia Xu, Siyuan Feng, Eric Cousineau, Yilun Du, Benjamin Burchfiel, Russ Tedrake, Shuran Song；哥伦比亚大学、丰田研究院（TRI）、MIT、斯坦福大学
- 发表处：Robotics: Science and Systems (RSS) 2023 / IJRR 扩展版（arXiv:2303.04137）
- 链接：https://arxiv.org/abs/2303.04137 ；代码：已开源（diffusion-policy.cs.columbia.edu）
- 核对深度：全文
- 一句话：将机器人视觉运动策略表述为动作空间的条件去噪扩散过程，结合滚动时域动作块控制与时间序列扩散 Transformer，彻底解决了模仿学习中的动作多模态平均坍塌与训练不稳定难题。
- 输入模态：多视角 RGB（历史观测窗口）+ 低维本体状态（直接拼入条件向量，极易扩展力觉通道）
- 力信号的用法：原论文仅用位置控制与视觉+本体；但因架构轻巧且易于条件化任意低维历史信号，成为大量力觉模仿学习（`RDP`、`ACP`、`ForceMimic`、`Feel the Force` 等）的直接底座
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：15 项仿真与真机操作任务（含 PushT、推块、翻杯、打蛋、涂酱等，含少量柔性接触）
- 实验平台：4 套仿真基准（15 任务）+ 真机 UR5 / Franka
- 解决的难点：解决行为克隆回归在多模态示范下输出无意义平均动作的顽疾，并发现位置控制动作空间在扩散策略中显著优于速度控制
- 留下的局限：单任务从零训练、无预训练 VLM 语言理解与跨场景语义泛化；但**正如 2026 年 `When Does a Small VLA Pay Off?` 所示，在单任务窄域场景中等算力下仍是小型 VLA 不可回避的强基线**
- 关键数字：横跨 4 套基准 15 项任务平均超越既有模仿学习 SOTA **46.9%**（Abstract）
- 与本 idea 的关系：必比强基线（单任务加力历史 Diffusion Policy 是检验“为什么必须用 SmolVLA 而非轻量化扩散策略”的关键试金石）
- 核对人与日期：Gemini，2026-12-06

### RT-1（2022）

- 标题：RT-1: Robotics Transformer for Real-World Control at Scale
- 作者 / 机构：Anthony Brohan, Noah Brown, Chelsea Finn, Karol Hausman, Sergey Levine 等；Google Robotics
- 发表处：Robotics: Science and Systems (RSS) 2023（arXiv:2212.06817，2022-12）
- 链接：https://arxiv.org/abs/2212.06817 ；代码：已开源（google-research/robotics_transformer）
- 核对深度：仅摘要
- 一句话：率先展示在大规模多样真实机器人多任务数据上使用高容量 Transformer（FiLM 融合图像与语言+离散动作 token）即可获得随数据规模、模型容量与多样性增长的强泛化能力。
- 输入模态：RGB 图像序列 + 自然语言指令
- 力信号的用法：没用
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：大规模开放式真实厨房日常抓放与开关抽屉任务
- 实验平台：Google 真实移动操作机器人车队
- 解决的难点：在真实机器人上首次大规模验证通用 Transformer 策略的缩放特性
- 留下的局限：未利用互联网预训练 VLM，纯视觉离散动作，无力觉/接触反馈
- 关键数字：在真实机器人上系统验证了数据量、模型规模与数据多样性对零样本/少样本泛化的正向缩放规律（Abstract）
- 与本 idea 的关系：背景（通用机器人 Transformer 策略起点）
- 核对人与日期：Gemini，2026-12-06

---

## 五、这条线是怎么演化的

通用机器人策略底座经历了清晰的四代跃迁：第一代从大规模任务无关 Transformer（`RT-1`）与多模态动作生成革命（`Diffusion Policy`）起步；第二代由 `RT-2` 与 `OpenVLA` 把互联网预训练 VLM 直接端到端改造为离散动作自回归 VLA，打通了开放语义理解却卡死在 3–5 Hz 控制频率与量化误差上；第三代以 `π0`、`CogACT`、`RDT-1B`、`GR00T N1`、`OpenVLA-OFT` 与 `π0-FAST` 为标志，形成**“VLM 慢语义前缀 + 连续扩散/流匹配 Action Expert 高频动作块”**的统一主流范式，随后 `SmolVLA-450M` 将该范式压缩至单消费级 GPU 可微调的社区普及尺度；到了 2025–2026 年的第四代冷静反思期，实证研究先后揭示三大硬伤——**视觉世界模型与 VLA 根本看不出力幅值（`Can Visual World Models See Force?`）**、**默认冻结视觉的小型 VLA 既极易被噪声击穿又常在真机僵死（`When Does a Small VLA Pay Off?`、`From 12 to 200 Demonstrations`）**、以及**接触前自由空间覆盖决定成败（`Imitation Policies Fail Between Contacts`）**。这为“在轻量 VLA 中正确解冻视觉并引入显式力觉与物理状态通路”提供了清晰的技术路线图，但也意味着**仅换用 SmolVLA 而不做针对性视觉解冻与物理底座改造，在顶会审稿中将面临极强质疑**。
