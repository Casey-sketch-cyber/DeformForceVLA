# 脉络七：力控 / 柔顺控制与学习结合

> 本脉络梳理“机器人柔顺控制（变阻抗 / 导纳 / 直接力矩-力旋量控制）与策略学习（RL / 模仿学习 / VLA）结合”的演进主线，涵盖从早期动作空间奠基工作（`VICES`、`Bogdanovic VIC`）、工业基准与接触装配系统（`NIST ATB`、`Factory`、`IndustReal`、`SERL`/`HIL-SERL`）到 2026 年爆发的新一代柔顺学习方法（`Compliance for Free`、`LeCo`、`Impedance Cloning`、`Wrench-ACT`、`Residual Compliant Policy`），并与脉络二中的变柔顺 VLA（`ACP`、`CompVLA`、`PaCo-VLA`、`CC-VLA`、`ForceVLA2`）交叉对照。文末专节回答：**这些方法对“弹性 / 弱刚性构件装配”是否有专门处理？**

---

## 一、核心文献梳理（按年份从新到旧）

### Residual Compliant Policy（2026）

- 标题：Residual Compliant Policy: Learning Compliant Policies from Few Demonstrations
- 作者 / 机构：Chunyu Jiang, Yichen Cai, Shuai Li, Wenbin Sun, João Carvalho, Kostas Daniilidis, Oleg Arenz, Cristiana de Farias, Jan Peters；宾夕法尼亚大学 GRASP Lab、达姆施塔特工大（TU Darmstadt）、KIT、DFKI
- 发表处：arXiv:2610.14035（2026-10）
- 链接：https://arxiv.org/abs/2610.14035 ；代码：项目页 residual-compliant-policy.github.io
- 核对深度：全文
- 一句话：用同步数字孪生在遥操作期显式可视化“指令参考位姿与实际位姿之差”以暴露隐藏柔顺度，结合少量 7 条真机示范、拉普拉斯编辑+物理轨迹优化数据增强及仿真残差 RL，微调导纳控制器的参考位姿实现 40/40 分布外零样本泛化。
- 输入模态：物体与机器人状态 + 接触力反馈（底层导纳控制器 + 离散双模式柔顺选择）
- 力信号的用法：遥操作期力反馈+数字孪生显式暴露柔顺意图，执行期由残差 RL 动态调整底层导纳控制器的参考位姿来精细调节交互力
- 是否有显式的形变或物体物理状态表征：无工件形变表征；显式可视化并切换机器人自身柔顺模式（自由空间高刚度 vs 接触低刚度）
- 对象与任务：刚体非抓持接触操作（3 项翻转与推动任务，总计仅用 7 条真机示范）
- 实验平台：Real2Sim2Real（仿真增强与残差 RL + 真机 Franka FR3 评估 40 次 OOD 试验）
- 解决的难点：直击模仿学习的核心盲区——“示范里隐含的柔顺度是视觉不可见的”；同时证明极少示范+物理一致性增强+导纳残差 RL 即可实现极高 OOD 成功率
- 留下的局限：当前仅使用各向同性标量刚度（Sec. 局限自承未扩展至装配所需的各向异性方向刚度），对象为刚体非薄壁弹性件
- 关键数字：3 项任务总计仅用 **7 条**真机示范，40 次分布外真机试验成功率 **40/40（100%）**，显著优于两基线（33/40、24/40）及不加残差 RL 的基础策略（35/40）（Abstract）
- 与本 idea 的关系：可借用的技术（导纳参考位姿残差修正 + 仅需极少真机示范的 Real2Sim2Real 路线）
- 核对人与日期：Gemini，2026-12-06

### Wrench-ACT（2026）

- 标题：Wrench-ACT: Enhancing Robot Policies for Contact Rich Behavior Using Direct Wrench Control
- 作者 / 机构：Johannes Hechtl, Yannik Blei, Simon Ball, Reihaneh Mirjalili, Philipp Schmitt, Wolfram Burgard 等；西门子研发部（Siemens）、纽伦堡理工大学（UTN）
- 发表处：arXiv:2609.37552（2026-09）
- 链接：https://arxiv.org/abs/2609.37552 ；代码/数据：摘要称录用后公开超 1,000 条力旋量示教数据集
- 核对深度：全文
- 一句话：系统检验“策略完全不输出位姿、只直接输出 6D 末端力旋量（wrench）驱动纯力控制器”的可行性，并通过 2×2 交叉消融（双边力反馈遥操作 vs VR 位姿遥操作 × 力旋量动作 vs 位姿动作）证明两者对紧公差轴孔装配具有决定性独立贡献。
- 输入模态：多视角 RGB + 机器人本体状态（基于 ACT 架构直接预测 6D 力旋量动作块）
- 力信号的用法：将力放到**输出动作端**（直接预测 6D 期望任务空间 wrench 供纯力控制器执行），而不仅是观测输入端；依赖双边遥操作采集操作员主动规划的施力意图
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：5 项工业接触丰富刚体操作任务（含紧公差轴孔插装 Peg Insertion 等）
- 实验平台：真机双边遥操作平台（每任务 200–300 条示范，每策略评测 50 rollouts）
- 解决的难点：打破“主流接触 VLA 只把力当输入却依然输出位置命令”的惯性思维，揭示在纯位置遥操作数据中接触力只是被动副产物，必须用双边力遥操作+直接力旋量动作才能学出主动施力调控
- 留下的局限：无预训练 VLM 语言泛化，纯力控在自由空间精确定位和弱刚性构件大跨度搬运中不如混合力位/变阻抗灵活
- 关键数字：50 次真机评估中，高难度 Peg Insertion 任务上双边数据+直接力旋量动作（Wrench-ACT）成功率达 **74%**，而双边+位姿动作仅 **2%**、VR 数据+力旋量动作仅 **2%**、VR 数据+位姿动作仅 **6%**（Table II）
- 与本 idea 的关系：重大方法论警示（直接对标 `docs/IDEA.md` 仅输出笛卡尔位置 $a_t \in \mathbb{R}^7$ 的脆弱性：若只把力作输入而不赋予动作空间柔顺/力控能力，紧公差接触任务极易卡死崩盘）
- 核对人与日期：Gemini，2026-12-06

### LeCo（2026）

- 标题：Learning to Leverage Compliance: A Policy–Admittance Learning Framework for Robotic Insertion
- 作者 / 机构：Chongren Wang, Minghe Li, Honghua Dai, Zhicheng Lin, Shiyang Wei, Xiaokui Yue；西北工业大学航天学院 / 航天飞行动力学国家重点实验室
- 发表处：arXiv:2609.31439（2026-09，投 IEEE 期刊）
- 链接：https://arxiv.org/abs/2609.31439 ；代码：项目页 https://rtnow.github.io/leco/
- 核对深度：全文
- 一句话：揭示“学习策略 + 固定导纳控制器”简单串联常引发**策略持续硬顶 vs 导纳被动退让**的对抗冲突，提出多速率区间聚合与冲突积分/高力尾迹惩罚奖励，教会 10 Hz 视觉 RL 策略主动利用 100 Hz 导纳柔顺性，在保持 94% 插装成功率的同时将峰值力矩大降 64%。
- 输入模态：多视角 RGB + 相对末端位姿/速度 + 6D 力/力矩（10 Hz 视觉策略 + 100 Hz 固定导纳控制器）
- 力信号的用法：双层利用——100 Hz 底层导纳实时卸载外力，同时将每个策略步内的 10 帧高频接触力-指令对抗记录聚合为冲突积分代价与方向高力尾迹代价用于 SAC/RLPD 训练
- 是否有显式的形变或物体物理状态表征：无形变场；显式量化“策略加载指令 vs 导纳卸载运动”的持续冲突密度
- 对象与任务：4 项真实工业接插件插装任务（刚性电连接器装配）
- 实验平台：真机机械臂 + 6D F/T 传感器（10 Hz 策略 / 100 Hz 导纳，四项真实插装任务）
- 解决的难点：打破“给位置策略底面垫一个固定导纳控制器就万事大吉”的幻觉，证明缺乏多速率冲突对齐时策略反而会拼命加大推进增量对抗导纳卸载
- 留下的局限：基于单任务真机在线 RL（SAC/RLPD）而非预训练 VLA，对象为刚体连接器而非弹性薄板/梁；但**其揭示的“策略-导纳对抗冲突”在弱刚性薄壁装配中更加致命（会直接压屈薄板）**
- 关键数字：4 项真实接插件装配综合成功率达 **94%**；相比对比基线，成功回合平均峰值合力下降约 **30%**、峰值力矩下降约 **64%**；奖励消融显示加入冲突塑形使接触条件冲突密度中位数降低 **53%**（Abstract）
- 与本 idea 的关系：重要控制洞察（提示如果给 SmolVLA 下挂导纳控制器，必须处理慢策略与快柔顺层的指令冲突）
- 核对人与日期：Gemini，2026-12-06

### Impedance Cloning（2026）

- 标题：Impedance Cloning: Learning Equilibrium Point Parameters for Contact-Rich Manipulation
- 作者 / 机构：Hayato Takahashi, Ryoga Oishi, Yuki Kasuga, Toshiaki Tsuji；埼玉大学（Saitama University）
- 发表处：arXiv:2609.30842（2026-09，投 IEEE RA-L）
- 链接：https://arxiv.org/abs/2609.30842 ；代码：未公开
- 核对深度：全文
- 一句话：借鉴人类运动控制的平衡点假说，无需外置 F/T 传感器，从双边遥操作示范中用粒子滤波离线反演操作员隐含的“刚度 $K$ + 虚拟平衡点 $x_{eq}$”作为模仿学习动作空间，在表面高度未知偏移与跨 10 种杯子抓取上显著优于轨迹模仿与定阻抗基线。
- 输入模态：RGB + 本体状态（训练标签为粒子滤波提取的潜平衡点与分轴刚度；部署期无外置 F/T）
- 力信号的用法：借助双边主从机器人力耦合推断隐含的刚度与虚拟平衡点意图，使策略通过被动柔顺自动把几何偏差转化为合理接触力
- 是否有显式的形变或物体物理状态表征：无工件形变场；显式建模操作员控制意图的潜在机械阻抗先验（$K, x_{eq}$）
- 对象与任务：高度未知偏移的擦拭任务、10 种不同杯子抓放（100 trials）与力敏抓持
- 实验平台：真机两台 CRANE-X7 机械臂（双边遥操作，仅 10–16 条示教，无外置 F/T）
- 解决的难点：仅凭位置与力观测同时反解平衡点和刚度本身是不适定问题；利用双边主臂提供独立测量打破不适定性，让策略模仿“意图”而非“受限于特定几何的轨迹结果”
- 留下的局限：仅考虑对角各轴独立刚度（忽略非对角耦合刚度项），未涉及大变形弱刚性结构装配或 VLA 底座
- 关键数字：擦拭高度偏移测试下轨迹模仿在高度下降后彻底失去接触，本方法稳定维持 4–5 N 接触力，笛卡尔力-高度斜率极低（对比定阻抗 0.34–0.83 N/cm）；10 种杯子 100 次抓放仅凭 **1 条**示范即达 **84/100**（超定阻抗 74/100，媲美需 10 条示范的 VIC 基线 82/100）（Abstract）
- 与本 idea 的关系：可借用的技术（解释“为什么接触模仿学习应该输出柔顺/平衡点参数而非观测轨迹”）
- 核对人与日期：Gemini，2026-12-06

### Compliance for Free（2026）

- 标题：Compliance for Free: Learning Identifiable Impedance via Bilateral Teleoperation
- 作者 / 机构：Harsha Guda, Adrià Colomé, Carme Torras；西班牙 CSIC-UPC 机器人与工业信息学研究所（IRI）
- 发表处：arXiv:2609.19976（2026-09，投 ICRA 2027）
- 链接：https://arxiv.org/abs/2609.19976 ；代码：项目页 https://icra2027.github.io/free-compliance/
- 核对深度：全文
- 一句话：从数学上证明常规遥操作（VR / SpaceMouse / 便携夹爪）在原理上无法区分操作员的虚拟平衡点与刚度，转而用四通道双边遥操作零成本获得每步分轴可辨识刚度标签，并在冻结 VLA 后接入 1 个力 token + 6 维刚度输出，辅以力 dropout 与随机偏置注入对抗模态掩蔽。
- 输入模态：多视角 RGB + 语言指令 + 基于机械臂自带关节力矩估算的免外置 F/T 接触力旋量（VLM 后单 token 注入冻结 VLA）
- 力信号的用法：VLM 后注入单帧/短窗免外置传感器估计力 token（训练期实施 **Force dropout + 随机力偏置注入**防止高维视觉淹没低维力信号），并联合输出 6 维姿态 + 6 维分轴刚度
- 是否有显式的形变或物体物理状态表征：无工件形变表征；在输出端显式回归每步、各向异性的物理可解释刚度向量
- 对象与任务：语言条件变力白板擦拭（“正常擦拭 vs 用力擦拭”×“左/右标记”2×2 指令网格，120 rollouts/策略）
- 实验平台：真机 Franka Research 3（双边主从遥操作，无需外置 F/T，5 策略严格同数据同底层控制器对照）
- 解决的难点：解决变刚度 VLA 缺乏真值刚度监督标签的数据瓶颈，同时提供极具启发性的**力模态掩蔽防护训练增强（Force dropout + random wrench-bias）**
- 留下的局限：验证任务停留在刚性斜板擦拭而非紧公差薄壁弹性构件装配，无构件形变估计
- 关键数字：5 种对比策略中唯一能根据语言指令（“正常” vs “用力”）显著改变真实接触力的 VLA，且在全部平移轴上离线刚度预测显著优于常值预测基线（Abstract、Sec. IV；具体 N 数值及百分比因原文公式符号在 HTML 中略去部分数字而标注以 Abstract 结论为准）
- 与本 idea 的关系：高相关可借用技术（VLM 后单力 token + 6 维刚度输出 + **Force dropout / 偏置注入防模态忽略**，同时直接给 D2 对照提供更强的消融思路）
- 核对人与日期：Gemini，2026-12-06

### HIL-SERL（2024）

- 标题：Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning
- 作者 / 机构：Jianlan Luo, Charles Xu, Jeffrey Wu, Sergey Levine；UC Berkeley
- 发表处：arXiv:2410.21845（2024-10，v3 2025-03）
- 链接：https://arxiv.org/abs/2410.21845 ；代码：已开源（rail-berkeley/hil-serl）
- 核对深度：全文
- 一句话：将预训练视觉主干、高效离线 RL（RLPD）、人类示范+在线实时纠正以及精心调校的底层柔顺控制器融为一体，仅需 1–2.5 小时真机训练即可在正时皮带装配、双臂精密装配等极难接触任务上达成近 100% 成功率与超人节拍。
- 输入模态：多视角 RGB（预训练视觉主干）+ 机器人本体状态 + 末端力/力矩（依任务配置）+ 人类在线干预纠正
- 力信号的用法：与底层高响应柔顺控制器协同，由真机在线试错强化学习自动发现接触顺应与纠偏策略（非大语言 VLA）
- 是否有显式的形变或物体物理状态表征：无（依赖像素特征 + 二值完成分类器稀疏奖励）
- 对象与任务：多类精密接触、动态与柔性装配（含**正时皮带柔性安装 timing belt assembly**、主板装配、双臂协同等，100 试验评估）
- 实验平台：真机单臂/双臂 Franka 平台 + 单卡 RTX 4090（每任务 1–2.5 小时在线训练）
- 解决的难点：证明“离线模仿学习难以解决的高精接触微米级失败”可以通过极短时长的真机人在回路 RL + 优良底层柔顺控制彻底拉满至 100% 成功率
- 留下的局限：单任务特化策略、不具备跨任务语言泛化能力，且需真机在线试错和人工看护纠偏（面对昂贵易损航空复材薄壁件风险较高）
- 关键数字：几乎全部高难任务在 **1–2.5 小时**单卡 RTX 4090 真机训练内达到近 **100%** 成功率并超越人类遥操作节拍，远超同等示教量下的模仿学习与 HG-DAgger（Abstract、Sec. V）
- 与本 idea 的关系：强实证对照（展示纯模仿学习在精密接触装配上的天花板，以及底层柔顺控制+残差 RL 的强大威力）
- 核对人与日期：Gemini，2026-12-06

### SERL（2024）

- 标题：SERL: A Software Suite for Sample-Efficient Robotic Reinforcement Learning
- 作者 / 机构：Jianlan Luo, Zheyuan Hu, Charles Xu, Chelsea Finn, Abhishek Gupta, Sergey Levine 等；UC Berkeley、Stanford、UW
- 发表处：IEEE International Conference on Robotics and Automation (ICRA) 2024（arXiv:2401.16013）
- 链接：https://arxiv.org/abs/2401.16013 ；代码：已开源（rail-berkeley/serl）
- 核对深度：仅摘要
- 一句话：系统工程化真机样本高效强化学习套件，特别强调底层高精度阻抗/柔顺控制器实现细节与算法同等重要，在 25–50 分钟真机训练内以近乎完美成功率解决 PCB 装配与柔性布线任务。
- 输入模态：RGB 图像 + 机器人状态/力反馈（配合高质量 Franka 底层阻抗控制器）
- 力信号的用法：底层高精度阻抗控制保障真机安全交互，支持在线接触探索与自发恢复纠偏行为
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：PCB 电路板精密装配、**柔性线缆布线（cable routing）**与物体搬运
- 实验平台：真机 Franka 机械臂（25–50 分钟在线训练）
- 解决的难点：将真机接触丰富 RL 的工程门槛与训练时长压缩至半小时级，并开源标准化柔顺控制与奖励/重置工具链
- 留下的局限：单任务真机在线 RL，无跨任务语言泛化与显式构件形变约束
- 关键数字：PCB 装配与线缆布线平均仅需 **25–50 分钟**真机训练即可达完美或近完美成功率并涌现抗扰自纠偏行为（Abstract）
- 与本 idea 的关系：背景 / 底层真机柔顺控制软件栈参考（`ForceRFT`、`LeCo` 等 2026 工作均受其架构启发）
- 核对人与日期：Gemini，2026-12-06

### IndustReal（2023）

- 标题：IndustReal: Transferring Contact-Rich Assembly Tasks from Simulation to Reality
- 作者 / 机构：Bingjie Tang, Michael A. Lin, Iretiayo Akinola, Ankur Handa, Gaurav S. Sukhatme, Fabio Ramos, Dieter Fox, Yashraj Narang；南加州大学、斯坦福大学、NVIDIA、华盛顿大学
- 发表处：Robotics: Science and Systems (RSS) 2023（arXiv:2305.17110）
- 链接：https://arxiv.org/abs/2305.17110 ；代码：已开源（集成入 Isaac Gym / Isaac Lab）
- 核对深度：全文
- 一句话：在 `Factory` 仿真基础上提出仿真感知策略更新（SAPU）、SDF 密集奖励、采样课程学习以及部署期策略级动作积分器（PLAI），首次实现多种紧公差工业装配（轴孔、齿轮、插头）从纯仿真 RL 到真实 Franka 的高重复性零样本迁移。
- 输入模态：Actor 仅输入关节角与物体/目标位姿（显式舍弃真机噪声过大的关节速度与关节力矩）；Critic 在仿真中采用非对称特权速度信息
- 力信号的用法：策略输入端**刻意不用关节力矩**（Sec. IV 指真机 Franka 关节力矩噪声显著），转而依赖输出端向底层任务空间阻抗（TSI）控制器发送增量位姿目标，配合部署期动作积分器消除稳态摩擦误差
- 是否有显式的形变或物体物理状态表征：无形变表征；使用物体几何 SDF 构造密集插入奖励
- 对象与任务：刚体紧公差工业装配（NIST 轴孔插装、齿轮啮合、连接器装配）
- 实验平台：仿真（Factory / Isaac Gym）+ 真机 Franka Emika Panda（任务空间阻抗控制 TSI）
- 解决的难点：攻克工业紧公差装配的纯仿真到真机零样本迁移，揭示非对称特权 Critic + 任务空间阻抗增量动作 + 部署动作积分器的高效组合
- 留下的局限：完全针对刚体装配，需已知物体/目标相对位姿（无视觉 VLA），且规避了力传感闭环——在无法只靠刚体几何定位、必须监控构件弯曲形变与内力的弱刚性薄壁装配中无法直接套用
- 关键数字：提出四项核心算法并实现多类紧公差工业装配的纯仿真 RL 零样本真机迁移与开源复现工具链（Abstract、Sec. IV）
- 与本 idea 的关系：经典标杆（展示顶会工业装配 sim-to-real 如何把仿真接触引擎、底层 TSI 阻抗控制器和真机验证紧密咬合）
- 核对人与日期：Gemini，2026-12-06

### Factory（2022）

- 标题：Factory: Fast Contact for Robotic Assembly
- 作者 / 机构：Yashraj Narang, Kier Storey, Iretiayo Akinola, Miles Macklin, Ankur Handa, Dieter Fox 等；NVIDIA、华盛顿大学
- 发表处：Robotics: Science and Systems (RSS) 2022（arXiv:2205.03532）
- 链接：https://arxiv.org/abs/2205.03532 ；代码：已开源（Isaac Gym / Isaac Lab）
- 核对深度：全文
- 一句话：将 SDF 碰撞检测、接触点聚类约简与 Gauss-Seidel 求解器集成入 PhysX/Isaac Gym，实现紧公差螺纹螺母-螺栓等高难工业装配的 GPU 实时并发仿真，并全套复刻 NIST 装配板刚体资产与经典力/阻抗控制器。
- 输入模态：仿真关节状态与关键点距离密集奖励（用于验证 RL 训练）
- 力信号的用法：仿真内集成多种经典阻抗/PD/操作空间控制器并输出可信刚体接触反力
- 是否有显式的形变或物体物理状态表征：无（论文明确指出 3D FEM 仿真单颗螺栓螺母在 CPU 上耗时过长，故专注刚体接触，并在 Sec. 局限中点明“薄壳网格碰撞稳健性”留待未来工作）
- 对象与任务：NIST ATB 全套刚体工业装配件（M16 螺母-螺栓拧紧、紧公差轴孔、齿轮啮合）
- 实验平台：纯仿真（PhysX / Isaac Gym GPU 并发，数小时内单卡并行训练螺母拧紧 RL 策略）
- 解决的难点：破解高几何复杂度紧公差接触的并发仿真瓶颈（把接触对大幅约简以释放 Gauss-Seidel 效率）
- 留下的局限：纯刚体且无真机迁移（真机由翌年 `IndustReal` 补齐）；论文明确指明当前 SDF 碰撞在**薄壳网格（thin-shell meshes）**与低细分网格上仍存在穿透短板（Sec. Limitations）
- 关键数字：单卡 GPU 实时并行仿真 M16 螺母螺栓装配，数小时内完成 RL 策略训练（Sec. Limitations、Table I–II）
- 与本 idea 的关系：背景 / 基准参考（提供“纯仿真+核心引擎算法贡献”获 RSS 接收的典范，同时也提前警示了薄壳网格接触仿真之难）
- 核对人与日期：Gemini，2026-12-06

### Bogdanovic VIC（2020）

- 标题：Learning Variable Impedance Control for Contact Sensitive Tasks
- 作者 / 机构：Miroslav Bogdanovic, Majid Khadiv, Ludovic Righetti；马普智能系统研究所（MPI-IS）、纽约大学（NYU）
- 发表处：IEEE Robotics and Automation Letters (RA-L), Vol. 5, No. 4, pp. 6129–6136（2020）
- 链接：https://doi.org/10.1109/lra.2020.3011379 ；代码：未公开
- 核对深度：仅摘要
- 一句话：系统比较关节力矩、纯位置和关节空间变阻抗（输出期望位置+刚度增益）三种 RL 动作空间在接触不确定性下的表现，证明加入阻抗正则化奖励的变阻抗动作空间最鲁棒且易迁移至真机。
- 输入模态：机器人本体状态（RL 策略输出关节空间期望位置 + 变阻抗刚度）
- 力信号的用法：通过关节空间变阻抗控制被动安全响应未知接触冲击与位置误差
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：存在接触位置不确定性的固定基座与浮动基座接触敏感操作任务
- 实验平台：仿真 + 真机接触敏感任务迁移验证
- 解决的难点：证明无结构化的纯力矩输出 RL 难以收敛、纯位置输出在接触不确定下撞击危险，而带正则化的变阻抗动作空间兼具学习效率、可解释性与真机迁移性
- 留下的局限：早期单任务低维状态 RL，无视觉感知与可变形工件建模
- 关键数字：在多种接触不确定性下变阻抗动作空间全面优于纯位置和纯力矩动作空间并成功迁移真机；OpenAlex 统计被引 151 次（Abstract）
- 与本 idea 的关系：奠基证据（支撑接触装配策略输出端应采用变阻抗/柔顺参数化而非裸位置指令）
- 核对人与日期：Gemini，2026-12-06

### NIST ATB（2020）

- 标题：Benchmarking Protocols for Evaluating Small Parts Robotic Assembly Systems
- 作者 / 机构：Kenneth Kimble, Karl Van Wyk, Joe Falco, Elena Messina, Yu Sun, Yasuyoshi Yokokohji 等；美国国家标准与技术研究院（NIST）、NVIDIA、南佛罗里达大学、神户大学等
- 发表处：IEEE Robotics and Automation Letters (RA-L), Vol. 5, No. 2, pp. 883–889（2020）
- 链接：https://doi.org/10.1109/lra.2020.2965869 ；代码/CAD：官方开源全套任务板 CAD 与评测协议
- 核对深度：仅摘要
- 一句话：正式发布三块标准化小型零件机器人装配任务板（NIST Assembly Task Boards）与评测协议，覆盖螺纹拧紧、**弹性卡扣（snap fitting）**、齿轮啮合、电连接器、**皮带传动与柔性布线（wiring）**等工业装配基本操作。
- 输入模态：通用硬件基准协议（不限具体算法输入）
- 力信号的用法：标准化装配/拆卸评测基准（催生了 `Factory`、`IndustReal`、`Funnel Peg-in-Hole`、`TA-VLA` 等大量力控装配研究）
- 是否有显式的形变或物体物理状态表征：不适用（物理基准板）
- 对象与任务：小型工业标准件装配与拆卸（含刚体紧固件及柔性皮带、卡扣、线束）
- 实验平台：标准化实体金属/工业零件任务板（可低成本采购复刻）
- 解决的难点：为长期各自为战的机器人装配研究建立全球公认的可复现真机硬件基准与评分标准
- 留下的局限：虽含少量皮带、卡扣和布线，但缺乏薄板、悬臂梁、薄壁舱门等大挠度结构件的形变公差与内力约束评测任务
- 关键数字：定义 3 套标准化工业装配任务板及完整装/拆评分指标，OpenAlex 统计被引 134 次（Abstract）
- 与本 idea 的关系：工业基准标杆（若未来构建弱刚性装配实体测试台，应参考 NIST ATB 的模块化开源 CAD + 标准化评分设计）
- 核对人与日期：Gemini，2026-12-06

### VICES（2019）

- 标题：Variable Impedance Control in End-Effector Space: An Action Space for Reinforcement Learning in Contact-Rich Tasks
- 作者 / 机构：Roberto Martín-Martín, Michelle A. Lee, Rachel Gardner, Silvio Savarese, Jeannette Bohg, Animesh Garg；斯坦福大学、NVIDIA、多伦多大学
- 发表处：IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS) 2019（arXiv:1906.08880）
- 链接：https://arxiv.org/abs/1906.08880 ；代码：已开源
- 核对深度：仅摘要
- 一句话：里程碑式地系统对比末端/关节的位置、速度、力矩与末端变阻抗（VICES）等多种 RL 动作空间，证明在带运动学约束（开门）和持续接触（擦拭）任务中，末端空间变阻抗控制同时提升样本效率、安全性、能耗与跨机器人/sim-to-real 迁移能力。
- 输入模态：任务状态（RL 策略输出末端空间目标位姿 + 刚度/阻尼参数）
- 力信号的用法：末端空间变阻抗控制实现安全顺应物理约束
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：无接触路径跟踪、带运动学约束的**开门（Door Opening）**与持续接触表面擦拭
- 实验平台：多机械臂仿真跨构型迁移 + 同构型真机 sim-to-real
- 解决的难点：确立“接触丰富学习的动作空间应匹配物理交互阻抗结构”这一核心共识
- 留下的局限：无视觉大模型与弹性结构件变形建模
- 关键数字：在全部三类原型任务上验证 VICES 在样本效率、低能耗、安全性以及跨机器人/sim-to-real 迁移上的全面优势（Abstract）
- 与本 idea 的关系：奠基文献（也是脉络二中 `ACP`、`CompVLA`、`PaCo-VLA`、`CC-VLA` 共同的动作空间思想源头）
- 核对人与日期：Gemini，2026-12-06

---

## 二、重点专题：现有“学习 + 柔顺控制”方法对弹性 / 弱刚性构件装配是否有专门处理？

综合脉络七上述 12 篇文献与脉络二中最新的变柔顺 VLA（`ACP`、`ForceVLA2` CVPR 2026、`CompVLA` CoRL 2026、`PaCo-VLA` 2026、`CC-VLA` RA-L 2026）和脉络三的相关工作，得出清晰结论：

1. **绝大多数主流方法没有针对弱刚性构件的专门处理，默认“刚体工件 + 刚性环境”假设**：
   - `VICES`、`Bogdanovic VIC`、`Factory`、`IndustReal`、`LeCo`、`Wrench-ACT`、`Residual Compliant Policy`、`Compliance for Free`、`CompVLA`、`PaCo-VLA`、`CC-VLA` 与 `ForceVLA2` 的绝大部分实验对象均为刚性轴孔、电连接器、刚性擦拭板、刚性插头或刚性开关门。
   - 在这些场景中，所有柔顺性都来自**机械臂自身的主动阻抗/导纳参数 $K_r$**，环境或工件被视为高刚度刚体；定位误差只要靠降低机器人刚度即可安全吸收。
2. **仅有极少数碎片化探索触及柔性件柔顺控制，且均未与 VLA 及显式构件形变场结合**：
   - `Delicate Snap-Fit Dual-Arm`（2025，脉络三）针对**局部弹性卡扣**的“储能→临界释放过冲”现象，在检测到扣合瞬变时沿插入轴骤降刚度而保留侧向高刚度，将眼镜片入框成功率从定阻抗 73% 拉至 100%；
   - `Li et al.`（RCIM 2026）与 `Xu et al.`（RCIM 2024，均见脉络三）在工业薄壁件加工中显式考虑了**机器人刚度 $K_r$ 与薄壁工件局部刚度 $K_p$ 的串联耦合与法向变形自适应**，但属于轨迹已知的经典控制而非学习型 VLA 装配策略；
   - `HIL-SERL`（2024）与 `SERL`（2024）通过真机在线试错 RL + 底层柔顺控制解决了正时皮带安装与线缆布线，但完全黑盒、无形变状态监控，且难以在易损薄壁结构件上直接真机暴力试错。
3. **对 `docs/IDEA.md`（v0）的重大架构诊断**：
   - 弱刚性薄板/梁/舱门接触装配本质上是**双柔顺耦合系统**（机械臂阻抗 $K_r$ 与弹性构件结构刚度矩阵 $K_p$ 耦合）。如果像 `docs/IDEA.md` v0 那样让 `SmolVLA-450M` 仅输出裸笛卡尔位姿动作 $a_t \in \mathbb{R}^7$（既不输出目标力/混合力位选择，也不输出变刚度/虚拟平衡点），将会面临 `Wrench-ACT`（纯位姿在紧公差插装仅 2–6% vs 力旋量 74%）、`CompVLA` / `PaCo-VLA` / `CC-VLA` 与 `Delicate Snap-Fit`（纯位控仅 40% vs 事件变阻抗 100%）已经反复实证的硬碰硬碰撞与屈曲失稳风险；即便机械臂底面挂固定导纳，`LeCo`（2026）也已证明若策略不感知导纳退让会产生严重的“策略硬顶-控制器退让”对抗冲突。

---

## 三、这条线是怎么演化的

“学习 + 柔顺控制”从 2019–2020 年确立**变阻抗动作空间范式**（`VICES`、`Bogdanovic VIC`）起步，随后在 2020–2024 年走向**工业基准化与系统落地**——一方面形成 `NIST ATB` → `Factory` → `IndustReal` 的纯仿真接触装配 sim-to-real 路线，另一方面形成 `SERL` → `HIL-SERL` 的真机人在回路高速 RL 路线。2025–2026 年，该脉络与大模型 VLA 深度合流并发生根本性范式转移：**社区不再满足于仅在输入端给 VLA 加力觉，而是全面把“柔顺/力控”推进到了动作输出端与底层安全层**——包括直接预测力旋量（`Wrench-ACT`）、利用双边遥操作解决刚度标签不可辨识性（`Compliance for Free`、`Impedance Cloning`）、协调慢 VLA 与快导纳/阻抗的冲突与无源稳定性（`LeCo`、`PaCo-VLA`、`CompVLA` CoRL 2026、`CC-VLA` RA-L 2026、`ForceVLA2` CVPR 2026、`Residual Compliant Policy`）。然而，整个柔顺学习社区仍几乎完全停留在刚体接触装配，**尚未将“机器人变柔顺输出”与“弱刚性构件自身结构弹性形变约束”耦合起来统一求解**——这既暴露了 `docs/IDEA.md` v0 纯位置输出的明显短板，也指明了将其升级为顶会级工作的关键突破口。
