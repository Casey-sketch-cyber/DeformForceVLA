# 04 脉络一：VLA 与通用机器人策略底座

**一句话结论：VLA 已经从笨重缓慢的离散自回归进化到“VLM 语义前缀 + 连续 Flow Matching 动作专家”的统一范式，但 2026 年最新受控实证浇了三盆冷水——纯视觉大模型看不出力大小、默认冻结视觉的 SmolVLA 极易在噪声下坍塌且易真机僵死、窄域任务下它未必打得过轻量化 Diffusion Policy。**

### 1. 这条脉络在解决什么问题？
传统机器人程序换一个零件或换一条指令就要重新写代码。这条脉络（共核验 **18 篇**文献，详见 `literature/01-vla-foundations.md`）试图回答：**如何用一套统一的神经网络策略，听懂自然语言（如“把 1 mm 铝板轻轻插进左槽”）、看懂摄像头画面，并流畅输出高频率的连续机械臂动作？** 以及更务实的问题：**预算有限的实验室能不能用轻量级小 VLA（如 450M 参数的 SmolVLA）替代几十亿参数的大模型，并接入外部传感器（比如我们的力历史）？**

### 2. 里程碑时间线（四代演进）
1. **第一代（2022–2023）：大规模策略与多模态生成破局** — [RT-1](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2212.06817) 验证了多任务 Transformer 随数据增长的缩放潜力；[Diffusion Policy](18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2303.04137) 用条件去噪扩散 + 动作块彻底解决了模仿学习遇到“左右都能绕”时输出无意义平均动作的顽疾。
2. **第二代（2023–2024 上半）：大模型直接吐动作词元** — [RT-2](18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2307.15818) 正式提出 VLA 概念，[OpenVLA](18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2406.09246) [代码](https://openvla.github.io)（7B）实现全开源，[Octo](18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2405.12213) 探索模块化跨传感器插拔；但离散 256 桶自回归推理极慢（3–5 Hz），且原生 OpenVLA 不支持本体状态。
3. **第三代（2024 下半–2025）：VLM + 连续流匹配/扩散动作专家成为主流** — [π0](18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2410.24164)（3.3B）、[RDT-1B](18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2410.07864)、[CogACT](18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2411.19650)、[GR00T N1](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2503.14734)、[OpenVLA-OFT](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2502.19645) [代码](https://openvla-oft.github.io)（将 OpenVLA 提速至 25–50+ Hz）、[π0.5](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2504.16054) 确立了“VLM 管语义理解 + 独立动作专家管高频连续轨迹”的双系统范式；[SmolVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2506.01844) [代码](https://github.com/huggingface/lerobot) 把总参数压缩到 **450M**，首次让单张消费级 GPU（如 RTX 3090/4090）就能微调流匹配 VLA。
4. **第四代（2026）：冷静实证与能力边界审计** — 四篇受控研究直接拆穿了对小 VLA 与纯视觉世界模型的盲目乐观（见下文）。

![图 4：SmolVLA-450M 数据流与本体状态输入机制（核对自 lerobot 源码 configuration_smolvla.py 与 modeling_smolvla.py）。](../figures/fig04-vla-dataflow.svg)

*图 4：SmolVLA-450M 数据流与本体状态输入机制（核对自 lerobot 源码 configuration_smolvla.py 与 modeling_smolvla.py）。*

### 3. 核心代表工作与关键发现（事实）

> 📌 **【已核实的事实】** 对本方案最关键的 5 篇脉络一实证文献（均全文核对，含 SmolVLA 官方源码核查）：
> - **[SmolVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2506.01844) [代码](https://github.com/huggingface/lerobot)**（arXiv 2025，450M = ~350M 前 16 层 SmolVLM2 + ~100M Flow Matching 动作专家，动作块 $H=50$）：源码核实其 `n_obs_steps=1`、`max_state_dim=32`，`prepare_state` 仅截最后一帧并经单层线性层 `state_proj` 压成 **1 个前缀 token** 送入默认冻结的 VLM（`freeze_vision_encoder=True`）。这说明**把多步 6D 力历史直接展平拼进 `OBS_STATE` 会被 32 维单步槽位卡死并被冻结 VLM 稀释**。
> - **[Can Visual World Models See Force?](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.34422)**（arXiv 2026，Sec. 1 探查 13 个图像/几何/视频/世界模型至 14B 及机器人策略）：统一线性探针显示，纯视觉模型大多能看出“何时接触”，却难以线性还原“施加了多大的力”（Hoi! 上多数 $R^2 < 0$），且机器人动作后训练不自动带来力感知能力。
> - **[When Does a Small VLA Pay Off?](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2612.05650) [代码](https://github.com/nellopai/pusht-vla)**（arXiv 2026）：在 PushT 上严格配对检验发现，等训练算力下默认冻结视觉的 SmolVLA 未能拉开与从零训练 [Diffusion Policy](18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2303.04137) 的差距，且在像素噪声或缺失指令下直接坍塌（42%）；**仅解冻视觉编码器**即可把成功率推升至 **68%**（扰动下保持 54–61%）。
> - **[From 12 to 200 Demonstrations](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.37170)**（arXiv 2026）：在低成本真机 SO-101 上做 1,340 次受控试验发现，SmolVLA 在 **47%** 的回合中根本未启动运动（initiation failure，与示教开头静止帧有关），且 10 次评测的抽样波动高达 ±2/10。
> - **[Imitation Policies Fail Between Contacts](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2612.05635)**（arXiv 2026）：横测 784 个策略（3 种 IL + 5 种 VLA）发现，74%–95% 的模仿学习失败死在**接触前的自由空间段**而非接触阶段。

### 4. 留下的空白与和我们的关系
你可以把只靠图像微调的默认 SmolVLA 想成“一位背过海量百科全书、但戴着厚棉手套且拒绝摘下墨镜的新手”。**准确地说**，SmolVLA 底层 SmolVLM2 主要在文档阅读和 OCR 数据上预训练，本身缺乏连续力学先验，再加上默认冻结视觉、单步 32 维状态接口、且没有任何外力闭环，导致它在力敏任务上极度吃亏（脉络六的 [ZeroTouch](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.21726) 实测原生 SmolVLA 在力敏抓取三 OOD 工况仅 10% / 25% / 35%）。上述比方在“是否可改造”上不成立——只要解冻视觉并绕开冻结 VLM 在动作专家侧注入物理特征，小 VLA 依然可成为轻巧可控的实验平台。

> 🤝 **【Gemini 与 Claude 双方共识】** Gemini 与 Claude 共识：SmolVLA-450M 只能作为“轻量、可复现的验证载体”，绝不能包装成主要架构创新点；且如果最终实验只有单一装配任务、没有多任务/语言指令泛化需求，审稿人一定会追问“为什么不用加力历史的 Diffusion Policy / RDP，非要用 450M VLA？”

> ❓ **【未知 / 需实验或待补充回答】** 如果最终选定的工业装配场景需要双臂协同操作大尺寸薄壁舱门，单臂导向的 SmolVLA 是否够用，还是应评估双系统底座 [GR00T N1](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2503.14734) 或 [π0](18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2410.24164)？需等场景定稿后结合硬件算力决定。

---

## 三句话小结
1. 主流 VLA 已统一为“VLM 语义前缀 + 连续流匹配/扩散动作专家”，SmolVLA-450M 把微调门槛降到了单张消费级 GPU。
2. 2026 年四篇实证研究证明纯视觉模型难以还原接触力幅值，且默认配方的 SmolVLA 存在冻结视觉脆弱、真机 47% 启动僵死和单步 32 维状态瓶颈三大坑。
3. 使用 SmolVLA 时必须解冻视觉、清理静止前导帧、在 VLM 之后注入物理特征，并在实验里设置多任务/语言条件且对比加力 Diffusion Policy。

## 读完应该能回答的两个问题
1. 为什么从 `lerobot` 源码来看，直接把 20 步六维接触力历史展平拼进 SmolVLA 的 `OBS_STATE` 不是好接法？
2. 审稿人为什么会因为“只做单一装配任务”而质疑我们选用 SmolVLA-450M，我们必须用什么实验设计来回应？
