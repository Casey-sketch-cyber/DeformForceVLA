# 译文校对记录：2026-CompVLA

- **原论文标题**：CompVLA: A Variable Compliance Vision-Language-Action Model for Contact-rich Manipulation
- **官方原文链接**：https://arxiv.org/abs/2609.23614
- **核对版本**：arXiv:2609.23614v2
- **校对脚本**：`scripts/check_translation.py`（随机种子 `770791431`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 82 段 vs 中文 82 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 185 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 18 个，显式编号 18 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 10 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 7 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 阻抗控制 | 5 | 5 | ✅ |
| 导纳控制 | 1 | 1 | ℹ️ 见上下文 |
| 柔顺控制 | 5 | 5 | ✅ |
| 变阻抗 | 2 | 2 | ✅ |
| 流匹配 | 3 | 3 | ✅ |
| 扩散策略 | 2 | 2 | ✅ |
| 力旋量 | 8 | 8 | ✅ |
| 末端执行器 | 6 | 6 | ✅ |
| 遥操作 | 3 | 3 | ✅ |
| 消融 | 3 | 3 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:12`）

> **[EN]** Our experiments include TA-VLA and ForceVLA as contact-aware VLA baselines. We exclude VTLA because our platform lacks tactile sensing. We also do not compare with ForceVLA2 or CompliantVLA-adaptor because their implementations are not publicly available.

**[ZH]** 我们的实验纳入了 TA-VLA 与 ForceVLA 作为接触感知 VLA 基线。由于我们的平台缺乏触觉传感，故未将 VTLA 纳入对比；同时，因 ForceVLA2 与 CompliantVLA-adaptor 的实现尚未公开，本文亦未与二者进行比较。

- **人工逐句核对结论**：逐句核对全部 3 句及 5 个模型原名（TA-VLA、ForceVLA、VTLA、ForceVLA2、CompliantVLA-adaptor）与术语“基线（baselines）”，无漏译或错译。初稿曾将 `our platform lacks tactile sensing` 与 `implementations` 略微具体化译作“我们的硬件平台未配备触觉传感器”“实现代码”，复核后已修订为更贴合原句边界的“我们的平台缺乏触觉传感”“实现尚未公开”，确保零额外增补。

### 抽检段 2（原编号 `PAIR:42`）

> **[EN]** As shown in Figure 4, baseline rollouts typically fail in one of two modes. In the first case, illustrated here by the Pivot task, the end-effector drifts away from the black box and fails to tip it. In the second case, illustrated here by the Erase Whiteboard task, the robot presses too aggressively into the environment, triggering the FR3’s built-in safety stop due to excessive contact force. In contrast, CompVLA’s explicit stiffness prediction lets the policy modulate compliance on the fly, maintaining stable contact while keeping interaction forces within safe limits.

**[ZH]** 如图 4 所示，基线策略的执行轨迹通常表现为两种失败模式之一。第一种情况如图中翻转任务所示：末端执行器漂移偏离黑色箱体，未能将其翻起。第二种情况如图中擦白板任务所示：机器人过于用力地压入环境，因接触力过大而触发 FR3 的内置安全急停。相比之下，CompVLA 的显式刚度预测使策略能够在执行过程中动态调制柔顺性，在维持稳定接触的同时将交互力控制在安全限度内。

- **人工逐句核对结论**：逐句核对图号（图 4）、机械臂型号（FR3）、两个任务名（Pivot/翻转、Erase Whiteboard/擦白板）及核心术语“末端执行器（end-effector）”“柔顺性（compliance）”。复核时修正了 3 处细节：① 将 `baseline rollouts` 由“基线策略在执行时”改为更精准的“基线策略的执行轨迹”；② 将 `drifts away ... fails to tip it` 由“偏离……翻倒”修订为更契合 Pivot 物理动作的“漂移偏离……翻起”；③ 将 `presses too aggressively into the environment` 中多加的“表面”删去，改为“过于用力地压入环境”，严格忠实原文。

### 抽检段 3（原编号 `PAIR:54`）

> **[EN]** The action expert predicts the reference TCP twists and gripper commands over the motion chunk horizon $T=25$. It takes the robot state, flow time, and noisy action as input. It then applies blockwise causal attention to the key-value representations produced by the VLM and outputs a denoising vector. During inference, denoising starts from noise and runs for 10 steps. The final TCP twists are integrated from the current TCP pose to obtain the reference trajectory.

**[ZH]** 动作专家在运动块时域 $T=25$ 内预测参考 TCP 运动旋量与夹爪指令。它以机器人状态、流时间（flow time）以及带噪动作作为输入，随后对 VLM 生成的键值表征执行分块因果注意力，并输出去噪向量。在推理阶段，去噪从随机噪声出发并运行 10 步；最终得到的 TCP 运动旋量从当前 TCP 位姿开始积分，从而得到参考轨迹。

- **人工逐句核对结论**：逐句核对 5 句全部技术要素与关键数值：运动块预测时域 `$T=25$`、推理去噪步数 `10` 步、核心术语“动作专家（action expert）”“TCP 运动旋量（TCP twists）”“分块因果注意力（blockwise causal attention）”“流时间（flow time）”“去噪向量（denoising vector）”均与原文及术语表完全一致，语义连贯无漏译，无需修订。

### 抽检段 4（原编号 `PAIR:73`）

> **[EN]** Our data collection setup is illustrated in Figure 5. The platform consists of two 7-DoF Franka Research 3 (FR3) arms, with the left arm acting as the leader and the right arm as the follower. The operator teleoperates the arm by moving the leader robot. The follower robot mimics the joint positions of the leader robot with slight compliance. To reduce the difficulty of teleoperation, haptic feedback is given to the leader robot so the operator can respond to the contact experienced by the follower robot. Figure 5 shows the operator teleoperating the system to collect data for the Erase Whiteboard task.

**[ZH]** 我们的数据采集平台如图 5 所示。该平台包含两台 7 自由度（7-DoF）Franka Research 3（FR3）机械臂，其中左臂作为主臂（leader），右臂作为从臂（follower）。操作员通过移动主臂遥操作机械臂，从臂则以轻微的柔顺特性复现主臂的关节位置。为降低遥操作难度，系统向主臂提供触觉力反馈（haptic feedback），使操作员能够对从臂所经历的接触做出响应。图 5 展示了操作员遥操作系统采集擦白板（Erase Whiteboard）任务数据的场景。

- **人工逐句核对结论**：逐句核对全部 6 句、图号（两处图 5）、硬件规格（两台 7 自由度 Franka Research 3 / FR3）及术语“遥操作（teleoperation）”“主臂（leader）/从臂（follower）”“触觉力反馈（haptic feedback）”。复核发现初稿第 5 句 `respond to the contact experienced by the follower robot` 中误增了“实时”并将 `contact` 狭义译为“接触力”，已修订为“使操作员能够对从臂所经历的接触做出响应”，完全消除额外增补。

### 抽检段 5（原编号 `PAIR:74`）

> **[EN]** To extract the time-varying diagonal stiffness $k_{t}=[k_{t}^{R};k_{t}^{p}]$ from the human demonstrations, we provide the concrete formulation of the force-dependent heuristic outlined in Section 4.1. While classical variable impedance learning typically estimates stiffness based on electromyography (EMG) signals [4] or demonstration variance [10, 17], our approach, similar to ACP [14], dynamically modulates the stiffness along the axis of the applied force or torque based on its filtered magnitude at each timestep $t$. Specifically, the time-varying stiffness $k_{\text{low}}(|f_{t}|)$ is computed via piecewise linear interpolation according to the following formulation:

**[ZH]** 为从人类示范中提取时变对角刚度 $k_{t}=[k_{t}^{R};k_{t}^{p}]$，本节给出第 4.1 节所述力依赖启发式规则的具体数学形式。经典的变阻抗学习通常依赖肌电信号（EMG） [4] 或示范方差 [10, 17] 来估计刚度，而我们的方法与 ACP [14] 类似，在每个时间步 $t$ 依据滤波后施加力或力矩的幅值，动态调制受力/力矩轴上的刚度。具体而言，时变刚度 $k_{\text{low}}(|f_{t}|)$ 按如下分段线性插值公式计算：

- **人工逐句核对结论**：逐句核对 3 个长句中的全部公式符号（`$k_{t}=[k_{t}^{R};k_{t}^{p}]$`、`$t$`、`$k_{\text{low}}(|f_{t}|)$`）、章节引用（第 4.1 节）、文献引用（`[4]`、`[10, 17]`、`ACP [14]`）与术语“变阻抗（variable impedance）”“肌电信号（EMG）”“分段线性插值（piecewise linear interpolation）”，逻辑关系与物理语义精准对应，无漏译、错译或增补，无需修订。
