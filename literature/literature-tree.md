# 整体文献树：DeformForceVLA 领域演进与精准定位

> 本文件将 7 条调研脉络（共核验 150+ 篇论文，详见 `01`–`07` 与 `papers.csv`）整合为一张全景演化文献树，标出 **DeformForceVLA（`docs/IDEA.md`）** 所处的确切四向交叉位置及其最直接竞争近邻，并概括每条脉络的演化主线。

---

## 一、七脉络全景文献树（Mermaid）

```mermaid
flowchart LR
    %% 脉络一：VLA 策略底座
    subgraph T1["脉络一：VLA 与通用策略底座"]
        T1A["RT-1 (2022) / Diffusion Policy (2023)"] --> T1B["RT-2 (2023) / Octo (2024) / OpenVLA (2024)"]
        T1B --> T1C["pi0 / RDT-1B / CogACT / GR00T N1 / OpenVLA-OFT (2024-25)"]
        T1C --> T1D["SmolVLA-450M (2025) / pi0.5 (2025)"]
        T1D --> T1E["2026反思: Small VLA PayOff / Fail Between Contacts / Can VWM See Force"]
    end

    %% 脉络二：力/触觉 VLA（核心竞争区）
    subgraph T2["脉络二：力/触觉增强 VLA 与 IL (核心竞争区)"]
        T2A["ACP (2024) / ForceMimic / DexForce / FACTR / FuSe (2025 H1)"] --> T2B["ForceVLA (NeurIPS 25) / RDP (RSS 25) / TA-VLA (CoRL 25) / Tactile-VLA / VTLA"]
        T2B --> T2C["2026爆发: ForceVLA2 (CVPR 26) / CompVLA (CoRL 26) / FM-VLA / CC-VLA / CoRA-VTLA / RT2C"]
        T2C --> T2D["SmolVLA改造先例: HapticVLA / VT-Bridge / ForceRFT / MIM-VLA"]
        T2C --> T2E["2026因果反思: FiLM-VLA / TacInno / FORTH / DEFT-VLA"]
    end

    %% 脉络三：可变形/弱刚性装配
    subgraph T3["脉络三：可变形与弱刚性构件操作装配"]
        T3A["航空制造主线: Liu-Hu MIC (1997) / Camelio-Hu (2003-06) / Manohar (2018) / Wen (2019)"] --> T3B["薄壁代理与柔顺: Guo (2023) / Zhang C2AE (2024) / Liu Fixture (2025) / Sun CGAN & Li RCIM (2026)"]
        T3C["机器人DOM主线: She Tactile Cable (2021) / DeformerNet (2024)"] --> T3D["柔性装配与薄壳: RL-FFC (2025) / Delicate Snap-Fit (2025) / FORM (2026) / HermiteTwin (2026) / FabricBench (2026)"]
    end

    %% 脉络四：形变状态估计
    subgraph T4["脉络四：形变状态估计与形状感知"]
        T4A["解析与嵌入FEM: Rucker Cosserat (2011) / Multi-tap FEM (2023)"] --> T4B["视触觉隐式场: VIRDO (ICRA 22) / VIRDO++ (CoRL 22) / NDCF (RSS 23) / NeuralFeels (2024) / ViTaSCOPE (RSS 25)"]
        T4B --> T4C["高速与逆物理估计: PhysTwin (2025) / cRVAE / SOFA Tissue GNN / Tactile DLO / PhysReader (2026)"]
    end

    %% 脉络五：可变形仿真与Sim2Real
    subgraph T5["脉络五：可变形仿真与 Sim-to-Real"]
        T5A["经典引擎与代理: SOFA (2012) / SoftGym (2020) / GNS & MeshGraphNets (2020-21) / DiffTaichi & DaXBench (2020-23)"] --> T5B["SOFA学习生态: SofaGym (2023) / LapGym (2023) / Ou-Tavakoli (2023)"]
        T5A --> T5C["2025-26 GPU高并发与审计: Isaac Lab & Newton / Genesis / FLASH / DeformX / ETac / SimuGuard / ManiPhysicsBench"]
    end

    %% 脉络六：显式物理中间表征
    subgraph T6["脉络六：显式物理与状态中间表征"]
        T6A["特权蒸馏: RMA (RSS 21) / Visual Dexterity (2023)"] --> T6B["世界模型VLA: 3D-VLA (2024) / UP-VLA (ICML 25) / WorldVLA / DreamVLA / GeoVLA (2025)"]
        T6B --> T6C["物理接口与护栏: PhysVLA / ZeroTouch / Visual Predicted Force / MetricBridge (2026)"]
    end

    %% 脉络七：学习+柔顺控制
    subgraph T7["脉络七：力控与柔顺控制结合学习"]
        T7A["变阻抗与装配基准: VICES (2019) / Bogdanovic VIC & NIST ATB (2020) / Factory (2022) / IndustReal (2023) / SERL & HIL-SERL (2024)"] --> T7B["2026主动柔顺与力输出: Wrench-ACT / LeCo / Impedance Cloning / Compliance for Free / Residual Compliant Policy"]
    end

    %% DeformForceVLA 精准交叉定位
    TARGET(["DeformForceVLA 目标交叉点: 弱刚性构件 + 力历史 + 显式形变表征 + VLA"])

    T1D --> TARGET
    T2C -. "最核心直接竞争 (缺弱刚性构件与显式形变场)" .-> TARGET
    T2D -. "SmolVLA底座力改造直接先例" .-> TARGET
    T3B --> TARGET
    T3D --> TARGET
    T4B --> TARGET
    T4C --> TARGET
    T5B -. "v0拟选SOFA (面临渲染/并发/审计挑战)" .-> TARGET
    T5C -. "2026推荐替代/对标方向" .-> TARGET
    T6C --> TARGET
    T7B -. "v0缺失项: 动作空间须从裸位姿升级至柔顺/力控" .-> TARGET

    style TARGET fill:#ffebcc,stroke:#d9534f,stroke-width:3px,color:#000
```

---

## 二、DeformForceVLA 的精准位置与“真实空白 vs 已饱和区”边界

将 `docs/IDEA.md` 放到 2026 年 12 月的文献全景中，可以看到其精确坐落在四条边界线的交汇处：
1. **已高度拥挤（不能再当核心创新点）的区域**：
   - **“把接触力历史接进 VLA（含 SmolVLA）做接触丰富操作”**——已被脉络二 2025 H2–2026 的近百篇工作填满（`ForceVLA`、`ForceVLA2`、`TA-VLA`、`FM-VLA`、`CoRA-VTLA`、`CC-VLA`、`CompVLA`、`PaCo-VLA`、`HapticVLA`、`VT-Bridge`、`ForceRFT`、`MIM-VLA`）。
   - **“纯视觉看不出力，需要加力传感器”**——已有 `Can Visual World Models See Force?`（2026，Sec. 1 对 13 个模型做线性探针）与整个脉络二给出充分实证。
2. **真实存在但门槛极高的交叉空白区**：
   - **“弱刚性弹性工程构件（薄板/梁/壁板/舱门）在未知刚度或局部遮挡下的接触装配”** × **“接触力-位移历史驱动的实时显式弹性形变状态/模态表征 $z_t$”** × **“面向形变/残余应力安全约束的柔顺 VLA 闭环控制”**。
   - 航空制造（脉络三上半部）懂弱刚性装配的力学痛点与低维模态降阶，却没做学习型 VLA；机器人视触觉形变估计（脉络四 `VIRDO++`/`NDCF`/`FORM`）懂弹性体视触觉形变反演，却因推理慢或架构割裂没接入高频 VLA 装配闭环；力觉 VLA（脉络二）与柔顺控制学习（脉络七）卷到了极致的刚体轴孔与变阻抗输出，却几乎未触及“构件自身结构刚度 $K_p$ 与机械臂柔顺 $K_r$ 耦合、且装配必须满足结构形变安全边界”的弱刚性装配场景。
3. **现方案 v0 在文献树中的两处关键脱节（虚线警示）**：
   - **仿真层脱节（脉络五）**：v0 拟仅靠 `SOFA` 生成数据训练 `SmolVLA`，处于 2026 年 GPU 高并发光追/物理审计趋势之外；
   - **控制层脱节（脉络七）**：v0 动作空间仅设裸笛卡尔位姿 $a_t \in \mathbb{R}^7$，落后于 2026 年全行业向混合力位/变柔顺输出演进的主流范式。

---

## 三、七条脉络“是怎么演化的”精要汇编

1. **脉络一（VLA 与通用机器人策略底座）**：从任务无关 Transformer（`RT-1`）与多模态扩散策略（`Diffusion Policy`），经离散自回归 VLM-to-Action（`RT-2`、`OpenVLA`），演进至“VLM 语义前缀 + 连续扩散/流匹配动作专家”的统一范式（`π0`、`RDT-1B`、`GR00T N1`、`OpenVLA-OFT`、`SmolVLA-450M`）。2026 年底进入冷静实证反思期，研究揭示视觉世界模型看不出力幅值、默认冻结视觉的 SmolVLA 极易在噪声下坍塌且易真机启动僵死，推动社区重视视觉解冻与物理模态落地。
2. **脉络二（力觉 / 触觉增强的 VLA 与模仿学习）**：2024–2025 上半年先由 `ACP`、`RDP`、`FACTR`、`FuSe`、`ForceVLA` 跑通“慢-快融合、课程防视觉过拟合、VLM 后力 MoE”三大支柱；2025 下半年至 2026 年全面爆发，从单帧被动拼力迅速升级为**时序力记忆（`TA-VLA`、`FM-VLA`、`CoRA-VTLA`）**、**输出端变柔顺/混合力位（`ForceVLA2`、`CompVLA`、`PaCo-VLA`、`CC-VLA`）**与**SmolVLA 冻结轻量适配（`VT-Bridge`、`ForceRFT`、`HapticVLA`、`MIM-VLA`）**，并涌现 `FiLM-VLA`、`TacInno`、`FORTH` 等严苛的因果探针与模态坍缩审计。
3. **脉络三（可变形 / 弱刚性构件操作与装配）**：长期分化为两条平行线——机器人学习界从布料/绳索经典控制（`She et al.`、`DeformerNet`）演化到接触驱动大规模织物基准（`FabricBench`、`ClothDojo`）和薄壳孪生/物理辨识（`HermiteTwin`、`FORM`），仅零星触及柔性排线（`RL-FFC`）与局部卡扣（`Delicate Snap-Fit`）；航空与制造顶刊界则沿 `Liu & Hu` 影响系数法 → `Camelio/Hu` 偏差流 → `Manohar` 稀疏 RPCA → `Wen` 复材残余应力 → `Zhang`/`Sun` 深度学习 FEM 代理模型与薄壁柔顺加工演进，但几乎未涉足端到端 VLA。
4. **脉络四（形变状态估计与形状感知）**：从经典连续体微分方程（`Rucker & Webster` Cosserat 杆）与嵌入式应变 FEM，跃迁至密歇根大学 MMintLab 领衔的视触觉神经隐式场（`VIRDO` → `VIRDO++` → `NDCF` → `ViTaSCOPE`）与 *Science Robotics* 的 `NeuralFeels`；2025–2026 年进一步走向高速前馈全形预测（`cRVAE`、`SOFA Tissue GNN`）、纯触觉 DLO 重建、模态可观性理论（`Flexibility-Aware`）与视频逆物理数字孪生（`PhysTwin`、`PhysReader`），但始终停留在独立感知模块而未闭环接入 VLA。
5. **脉络五（可变形体仿真、数据集与 Sim-to-Real）**：由第一代“准但慢的 CPU FEM（`SOFA`）vs 快但不准力的 PBD（`SoftGym`）”，经第二代可微物理与学习型网格代理（`DiffTaichi`、`PlasticineLab`、`DiSECt`、`DaXBench`、`MeshGraphNets`），在 2024–2026 年迈向第三代全 GPU 并发光追与高保真接触求解（`Isaac Lab` + `Newton`/`Warp`、`Genesis`、`FLASH`、`DeformX`、`ETac`），并同步兴起物理接触伪影与损伤安全审计（`SimuGuard`、`ManiPhysicsBench`、`Benchmarking MuJoCo`）。
6. **脉络六（策略中的显式物理 / 状态中间表征）**：由经典 Sim-to-Real 特权蒸馏（`RMA`、`Visual Dexterity`）起步，经 2024–2025 年世界模型预测型 VLA 浪潮（`3D-VLA` → `UP-VLA` → `WorldVLA` → `DreamVLA` → `GeoVLA`），在 2026 年深化为可解释物理量纲接口（`MetricBridge`）与推理期物理筛选/护栏（`Visual Predicted Force`、`PhysVLA`、`ZeroTouch`）；同时 `FORTH`、`TacInno` 与 `PhysReader` 的反面证据确立了新共识——显式表征不可仅作辅助损失，必须编码视觉无法直读的物理新息并因果参与推理控制。
7. **脉络七（力控 / 柔顺控制与学习结合）**：从奠基变阻抗动作空间（`VICES`、`Bogdanovic VIC`）出发，发展出工业装配仿真迁移（`NIST ATB` → `Factory` → `IndustReal`）与真机高速在线 RL（`SERL` → `HIL-SERL`）两条工程支柱；2025–2026 年与 VLA 深度合流，聚焦直接力旋量输出（`Wrench-ACT`）、双边遥操作解耦可辨识刚度（`Compliance for Free`、`Impedance Cloning`）与多速率策略-导纳冲突消除（`LeCo`、`Residual Compliant Policy`），但几乎仍全部假设刚体工件，尚未系统耦合弱刚性结构自身的弹性变形力学。
