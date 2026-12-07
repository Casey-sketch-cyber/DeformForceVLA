# 脉络三：可变形 / 弱刚性构件的操作与装配

> 本脉络覆盖从通用可变形物体（布料、绳索、软组织）到**弹性 / 弱刚性结构构件装配**（薄壁件、薄板、梁、卡扣、柔性线缆/排线插装、航空壁板/蒙皮装配）的完整演进。按照调研要求，对布料/DLO 仅概括代表作主线，将重点放在**弹性构件机器人操作装配**以及**工业与航空制造顶刊（IEEE T-ASE、RCIM、JMS、CIRP Annals 等）中的弱刚性装配变形预测与控制**，最后汇总常用评价指标与公开基准/数据集。

---

## 一、布料、绳索与通用可变形体操作主线（代表性概览）

### DLO-Anything（2026）

- 标题：DLO-Anything: Towards a Foundation Model for Deformable Linear Objects
- 作者 / 机构：Ludwig Streloke, Matthias Lang, Christopher Straub, Lukas Zeh, Alexander Weilacher, Annalena Hartmann, Jörg Franke；FAPS（埃尔朗根-纽伦堡大学，未核实详细院系）
- 发表处：arXiv:2611.40763（2026-11）
- 链接：https://arxiv.org/abs/2611.40763 ；代码：未核实（摘要称公开代码与评估结果）
- 核对深度：仅摘要
- 一句话：用物理条件化的 Transformer 统一编码一维可变形体（DLO）状态、材料参数、机器人动作与刚/柔接触，迈向可跨物理属性泛化的 DLO 动力学基础模型并给出运动多样性缩放律。
- 输入模态：本体状态（机器人动作）/ DLO 几何状态与材料属性 / 接触信息（统一 token 表示）
- 力信号的用法：未核实（摘要提及建模刚/柔接触与逆向参数辨识，未明确是否输入腕部 F/T 历史）
- 是否有显式的形变或物体物理状态表征：有（显式 DLO 状态与材料物理属性 token，支持动力学前向预测与逆向参数辨识）
- 对象与任务：绳 / 线缆（DLO）跨运动类别的动力学预测与逆参数辨识
- 实验平台：可扩展仿真训练管线（具体仿真器未核实）
- 解决的难点：现有物理或学习型 DLO 模型多需按特定对象校准，难以泛化到不同物理属性和未见机器人运动
- 留下的局限：仅针对一维线缆/绳索动力学预测，未面向二维薄板/梁等弱刚性结构装配，也未形成端到端 VLA 控制策略
- 关键数字：将训练运动类别从 1 类增至 8 类时，6 秒自回归推演的预测误差下降 30%，呈现由多样性主导的误差下界（Abstract）
- 与本 idea 的关系：背景 / 可借用的技术（物理条件化 token 表征与多样性缩放规律）
- 核对人与日期：Gemini，2026-12-06

### FabricBench（2026）

- 标题：FabricBench: A Standardized Policy Benchmark for Bimanual Fabric Manipulation with a Contact-Driven Deformable Simulator
- 作者 / 机构：Wenkang Hu, Haoran Wang, Liu Liu, Wenchao Huang, Yiji Chen 等；上海交通大学、地平线（Horizon Robotics）、Style3D Research
- 发表处：arXiv:2611.31577（2026-11）
- 链接：https://arxiv.org/abs/2611.31577 ；代码：未公开（项目页 https://fabricbench.github.io/ ）
- 核对深度：全文
- 一句话：基于 Newton 引擎和改进的 Style3D 布料-刚体双向力耦合接触求解器，构建含 10,000 资产的双臂织物操作标准化基准，系统暴露主流 VLA 在初始大形变泛化上的剧烈退化。
- 输入模态：RGB / 本体状态 / 语言（用于评测 6 种代表性 VLA 与世界动作模型）
- 力信号的用法：仿真引擎内部构建真实摩擦接触与双向力耦合（取代人工 attach-detach 绑定），但被评测的 6 个策略以视觉-语言-本体为主，未使用接触力历史
- 是否有显式的形变或物体物理状态表征：基准将初始形变程度显式分级（C0–C2）用于评测构型泛化，但被测策略内部无显式形变表征
- 对象与任务：布 / 织物（衣物、丝绸、布袋等 6 项双臂操作任务：长时程折 T 恤、构型恢复、拎起装物布袋等）
- 实验平台：仿真（Newton + Style3D 接触驱动布料求解器）+ 真机零样本部署校验（$\pi_{0.5}$）
- 解决的难点：现有布料仿真多靠人工吸附（attach-detach）规避接触不稳定，导致策略评测失真；分离了“初始形变泛化”与“外观迁移泛化”两类变量
- 留下的局限：面向织物而非具有弯曲刚度和装配公差约束的工程弹性薄壁/梁板构件，未评测力觉策略
- 关键数字：受控抓取-保持-释放测试 45/45 全部成功（对比基线仿真器 0/45）；最佳策略平均成功率 77%，长时程折 T 恤所有策略均不超过 36%，最严重初始形变下成功率暴跌至 6–14%；$\pi_{0.5}$ 真机零样本任务难度排序一致性 Spearman $\rho=0.94$（Abstract、Table 1、Table 2）
- 与本 idea 的关系：背景 / 基准设计参考（物理接触真实性与形变分级评测范式）
- 核对人与日期：Gemini，2026-12-06

### ClothDojo（2026）

- 标题：ClothDojo: Learned Data Generation and Benchmarking for Bimanual Garment Flattening and Folding
- 作者 / 机构：Zilong Huang, Zipeng Ye, Caicheng Wang, Yuchen Xie, Jiaxiang Luo；未核实机构
- 发表处：arXiv:2611.01190（2026-10）
- 链接：https://arxiv.org/abs/2611.01190 ；代码：未核实
- 核对深度：仅摘要
- 一句话：把布料规范网格坐标（NOCS）作为纹理编码进预训练 VLA 的视觉接口，用少量人类示教微调出特权数据生成策略，自动产出约 8,000 条多外观布料轨迹以训练纯 RGB 下游策略。
- 输入模态：RGB（下游策略）/ NOCS 规范表面坐标纹理（特权数据生成策略）/ 语言
- 力信号的用法：没用
- 是否有显式的形变或物体物理状态表征：有（仅在特权数据生成阶段用 NOCS 规范网格坐标纹理表达表面形变位置，下游 RGB 策略不含显式形变表征）
- 对象与任务：布（双臂衣物展平与折叠）
- 实验平台：仿真平台（具体底层求解器未核实）
- 解决的难点：可变形物体人工遥操作示教采集昂贵且跨外观泛化差；用特权几何纹理+VLA 自动滚出大规模成功轨迹并重渲染外观
- 留下的局限：聚焦布料无力反馈纯视觉展平折叠，未涉及接触力约束或刚性-弹性配合装配
- 关键数字：跨数百件衣物生成近 8,000 条成功轨迹，在此之上训练的 RGB 策略在所有衣物划分与外观设置下均优于直接在原始人工示教上训练的策略（Abstract）
- 与本 idea 的关系：背景 / 可借用的技术（仿真特权形变信息辅助生成高质量 VLA 示范数据）
- 核对人与日期：Gemini，2026-12-06

### Perspective on Open Challenges in DOM（2026）

- 标题：A Perspective on Open Challenges in Deformable Object Manipulation
- 作者 / 机构：Ryan Paul McKenna, John Oyekan；约克大学（University of York）
- 发表处：arXiv:2602.22998（2026-02）
- 链接：https://arxiv.org/abs/2602.22998 ；代码：不适用（综述）
- 核对深度：全文
- 一句话：2026 年可变形物体操作（DOM）综述，系统总结了多视角+触觉抗遮挡感知、物理仿真（MSS/PBD/FEM）权衡、可微物理 RL 与 Sim-to-Real 的开放挑战。
- 输入模态：综述涵盖 RGB-D / 点云 / 触觉 / 主动视觉等多模态感知
- 力信号的用法：综述讨论了 PBD 无法精确仿真力、力/触觉与多视角主动相机结合抗遮挡的趋势
- 是否有显式的形变或物体物理状态表征：系统评述了粒子、网格、占据场与 GNN 等形变表征
- 对象与任务：综述涵盖布料、绳索、软组织、工业制造与食品等各类可变形体
- 实验平台：不适用（综述）
- 解决的难点：梳理 DOM 领域从高维观测到低维物理状态、从视觉遮挡到仿真保真度（MSS/PBD/FEM）的核心瓶颈
- 留下的局限：偏广谱综述，对“VLA 时代+力历史+薄壁弱刚性装配”的交叉细节缺乏定量基准分析
- 关键数字：指出 PBD 因采用冲量位置投影无法精确模拟力且刚度与时间步耦合；归纳 DOM 三大核心需求为泛化、缩小状态与高维观测鸿沟、以及物理精度（Sec. 1、Sec. 3）
- 与本 idea 的关系：背景（支持文献树定位与 PBD vs FEM 选型论据）
- 核对人与日期：Gemini，2026-12-06

### DeformerNet（2024）

- 标题：DeformerNet: Learning Bimanual Manipulation of 3D Deformable Objects
- 作者 / 机构：Bao Thach, Brian Y. Cho, Shing-Hei Ho, Tucker Hermans, Alan Kuntz；犹他大学、NVIDIA
- 发表处：arXiv:2305.04449（2023-05 初稿，2024-02 v3，投 IEEE T-RO）
- 链接：https://arxiv.org/abs/2305.04449 ；代码：未核实
- 核对深度：全文
- 一句话：以局部视角点云和目标形状点云为输入，端到端学习低维 3D 形变表征与闭环视觉伺服控制，并扩展到双臂操作以泛化至未见刚度与真实离体肌肉组织。
- 输入模态：点云（当前局部点云 + 目标点云）/ 操作点位置
- 力信号的用法：没用
- 是否有显式的形变或物体物理状态表征：有（网络隐层学习 3D 形状嵌入表征当前与目标点云差异，用于视觉伺服）
- 对象与任务：3D 弹性体与软组织（单臂/双臂形状伺服、牵拉、组织包裹、双管对接）
- 实验平台：仿真（Isaac Gym + dVRK）+ 真机（Baxter + 腹腔镜工具，操作离体鸡肉组织）
- 解决的难点：免去手工设计特征点或特定物体解析模型，直接从局部点云泛化到不同杨氏模量与几何形状
- 留下的局限：完全依赖无遮挡点云视觉伺服、不含力/力矩反馈，且在需要大幅末端位移的复杂目标形状上易出现收敛失败（Sec. V 局限）；不能感知接触内力或装配卡阻
- 关键数字：端到端预测 18 维双臂位姿增量（前 6 维位置 MSE + 后 12 维姿态测地线损失），在形状控制上优于采样规划和无模型 RL 基线，并以 Chamfer 距离、节点距离及收敛步数评估（Sec. IV、Sec. V-A2）
- 与本 idea 的关系：背景 / 对比参考（纯视觉点云 3D 弹性体形状伺服的代表作，反衬无力觉方案的局限）
- 核对人与日期：Gemini，2026-12-06

### Challenges and Outlook in DOM（2022）

- 标题：Challenges and Outlook in Robotic Manipulation of Deformable Objects
- 作者 / 机构：Jihong Zhu, Andrea Cherubini, Claire Dune, David Navarro-Alarcon, Dmitry Berenson, Wenzhen Yuan 等；本田研究院、TU Delft、LIRMM、密歇根大学、CMU 等
- 发表处：IEEE Robotics & Automation Magazine, Vol. 29, No. 3, pp. 67–77（2022）
- 链接：https://doi.org/10.1109/mra.2022.3147415 ；代码：不适用（综述）
- 核对深度：仅摘要
- 一句话：多机构联合撰写的 DOM 领域里程碑展望论文，从硬件、感知、形变建模、规划与控制五个层面系统拆解可变形物体操作的瓶颈。
- 输入模态：综述涵盖视觉、触觉、力觉等
- 力信号的用法：综述梳理了力/触觉在可变形操作中的角色（细节未核实）
- 是否有显式的形变或物体物理状态表征：系统分类讨论解析形变建模与数据驱动表征
- 对象与任务：工业、服务与医疗领域的各类可变形物体
- 实验平台：不适用（综述）
- 解决的难点：建立 DOM 子领域统一分类体系并指明感知-建模-控制耦合的关键开放问题
- 留下的局限：发表于 VLA 兴起之前（2022），未涵盖大模型策略与流匹配控制
- 关键数字：截至 2026 年 12 月 OpenAlex 统计被引 391 次，为 DOM 领域核心参考框架
- 与本 idea 的关系：背景
- 核对人与日期：Gemini，2026-12-06

### Yin et al. DOM Survey（2021）

- 标题：Modeling, learning, perception, and control methods for deformable object manipulation
- 作者 / 机构：Hang Yin, Anastasia Varava, Danica Kragic；瑞典皇家理工学院（KTH）
- 发表处：Science Robotics, Vol. 6, Issue 54（2021）
- 链接：https://doi.org/10.1126/scirobotics.abd8803 ；代码：不适用（综述）
- 核对深度：仅摘要
- 一句话：在 *Science Robotics* 上系统综述 100 余篇可变形操作文献，以“学习视角”统一解析物理先验与数据驱动方法在建模、感知和控制中的结合。
- 输入模态：综述涵盖视觉、深度、力/触觉等
- 力信号的用法：综述涵盖力/触觉感知与接触控制（细节未核实）
- 是否有显式的形变或物体物理状态表征：系统对比显式连续体/几何表征与隐式学习表征
- 对象与任务：食品处理、衣物分拣、辅助穿衣及一般可变形体
- 实验平台：不适用（综述）
- 解决的难点：阐明如何在数据驱动策略中合理引入物理模型先验与仿真评测基准
- 留下的局限：发表于 2021 年，未涵盖大语言/视觉基础模型与近年高并发可微仿真器
- 关键数字：综述超过 100 篇 DOM 研究，OpenAlex 统计被引 434 次（Abstract）
- 与本 idea 的关系：背景
- 核对人与日期：Gemini，2026-12-06

### She et al. Tactile Cable（2021）

- 标题：Cable manipulation with a tactile-reactive gripper
- 作者 / 机构：Yu She, Shaoxiong Wang, Siyuan Dong, Neha Sunil, Alberto Rodriguez, Edward Adelson；MIT CSAIL
- 发表处：The International Journal of Robotics Research (IJRR), Vol. 40, Issue 12–14, pp. 1385–1401（2021）
- 链接：https://doi.org/10.1177/02783649211027233 ；代码：未核实（项目页 http://gelsight.csail.mit.edu/cable/ ）
- 核对深度：仅摘要
- 一句话：用配备 GelSight 高分辨视触觉传感器的双夹爪实现无夹具实时随动捋线与插头插入，通过握持力 PD 控制器与基于学习线性动力学的 LQR 位姿控制器闭环防滑落。
- 输入模态：触觉（GelSight 估计指间线缆位姿与滑动摩擦力）
- 力信号的用法：实时闭环反馈（非历史窗口编码进 VLA）；由 GelSight 估计摩擦滑动力送入带漏积分器的 PD 握持力控制器，同时用 LQR 维持指尖对中
- 是否有显式的形变或物体物理状态表征：有局部接触内线缆位姿与滑动摩擦力估计，无全局构件形变场
- 对象与任务：绳 / 柔性线缆（1 米悬垂自由线缆随动捋线 + 耳机插头定位与插入）
- 实验平台：真机双臂夹爪 + GelSight 视触觉传感器
- 解决的难点：摆脱传统线缆操作对夹具/导向销和准静态小步试探的依赖，实现动态实时滑动跟踪与端部插装
- 留下的局限：针对细长线缆与局部夹持面，属于经典局部状态估计+LQR 反应控制而非泛化型多任务 VLA；未处理刚性-弹性板梁装配中的远端整体弯曲变形
- 关键数字：仅需 2–3 次倒手即可实时随动 1 米随机构型线缆，并适应不同材质与粗细线缆完成耳机插头插入（Abstract）
- 与本 idea 的关系：背景 / 经典对照（触觉闭环处理柔性装配的代表性经典方法）
- 核对人与日期：Gemini，2026-12-06

---

## 二、弹性与柔性构件的机器人操作与装配（核心关注）

### HermiteTwin（2026）

- 标题：HermiteTwin: Bicubic Hermite Shell Digital Twins for Contact-Rich Deformable Manipulation
- 作者 / 机构：Kangrui Zhang, Mu Huang, Xing Shen, Tiantian Liu, Bo Ren；南开大学、复旦大学、上海人工智能实验室
- 发表处：arXiv:2611.27282（2026-11）
- 链接：https://arxiv.org/abs/2611.27282 ；代码：未公开
- 核对深度：全文
- 一句话：将薄壳类弹性体的“弯曲形变建模”与“夹爪精细接触”解耦——用粗网格双三次 Hermite $C^1$ 壳单元描述 Kirchhoff–Love 弯曲，同时用稠密材料空间采样点处理夹持接触，从多视角视频和触觉事件重建高保真数字孪生。
- 输入模态：RGB（多视角视频）/ 触觉（用于提取接触开始、夹紧与释放事件时间戳）/ 本体状态（机器人运动轨迹）
- 力信号的用法：仅用触觉信号离线切分接触/夹紧/释放事件，未把连续力历史输入策略网络
- 是否有显式的形变或物体物理状态表征：有（粗网格双三次 Hermite 壳的节点位置与空间导数自由度，显式刻画薄板/薄壳的 $C^1$ 连续弯曲曲率）
- 对象与任务：弹性薄板 / 薄壳（Deform360 真机数据集中的柔性布片与较硬泡沫薄板抓取、折叠、覆盖与放物互动）
- 实验平台：真机多视角视触觉数据集（Deform360，10 段真实机器人交互：8 段红布 + 2 段较硬白泡沫板）
- 解决的难点：克服 PhysTwin 等弹簧-质点模型用同一套粒子兼顾弯曲与接触导致的“折痕失真”和“硬薄板刚度维持失败”
- 留下的局限：属于离线物理数字孪生重建与参数辨识（CMA-ES + 伴随梯度微调），不是在线闭环装配策略或 VLA；不直接以腕部 F/T 历史驱动在线形变估计
- 关键数字：10 段交互重仿真平均 Chamfer 距离 $42.05\text{ mm}^2$（vs PhysTwin $61.89$、GS-Dynamics $116.95$），IoU 88.89%、PSNR 24.242 dB（Table 1）；未来帧预测 CD $67.75\text{ mm}^2$（vs PhysTwin $120.40$、GS-Dynamics $552.40$）（Table 2）；壳自由度 5,292 标量配 21,000 接触候选点（Appendix A）
- 与本 idea 的关系：可借用的技术（薄板/薄壳的紧凑 Hermite 弯曲表征与形变-接触解耦思想）
- 核对人与日期：Gemini，2026-12-06

### Flexibility-Aware Manipulation（2026）

- 标题：Flexibility-Aware Robotic Manipulation: Deformation Estimation, Kinematics, and Control via Distributed Inertial Measurement
- 作者 / 机构：Amir Hossein Barjini, Sadeq Yaqubi, Pauli Mustalahti, Jouni Mattila；坦佩雷大学（Tampere University）
- 发表处：arXiv:2610.41702（2026-10，投 IEEE 期刊）
- 链接：https://arxiv.org/abs/2610.41702 ；代码：未公开
- 核对深度：全文
- 一句话：针对柔性长梁结构，根据响应收敛与激励带宽准则自动选取主导振动模态阶数 $m$，证明在满秩模态可观条件下仅需 $m$ 个分布式 IMU 即可重建连续弯曲形变并驱动基于 PDE 的闭环控制。
- 输入模态：分布式 IMU（加速度计+陀螺仪斜率测量）/ 液压缸压力传感器
- 力信号的用法：非接触力历史策略；用压力传感器做液压控制回路，用分布式 IMU 倾角观测反演梁模态坐标
- 是否有显式的形变或物体物理状态表征：有（假设模态法 AMM 展开的显式前 $m$ 阶主导弯曲模态坐标，用于运动学补偿与 PDE 闭环控制）
- 对象与任务：弹性梁（4.5 m 长、60×60×3 mm 钢制方管柔性长臂的单/双连杆轨迹跟踪与末端精准到达）
- 实验平台：真机重载液压单连杆（SLFM）与双连杆（DLFM）柔性臂，Speedgoat 1 kHz 实时控制
- 解决的难点：首次建立“主导弹性模态阶数 $m$ ↔ 最小可观传感器配置 ↔ 柔顺前向运动学与闭环控制”的严格可观性理论链条
- 留下的局限：柔顺体是机械臂连杆自身而非被夹持装配的工件；假定平面小变形，非视觉-力觉学习策略；但其**模态截断收敛分析与满秩可观性条件对本 idea 的“接触力历史能否唯一辨识梁/板形变模态”具有直接理论启示**
- 关键数字：单连杆负载条件下 2 阶模态将末端形变 RMSE 从分段刚体法的 46.59 mm 降至 14.00 mm（Table I）；双连杆长臂末端位姿估计 RMSE 降至 $x=10.7\text{ mm}$、$y=19.4\text{ mm}$、$\theta=0.0102\text{ rad}$，远优于刚体假设的 144.9 mm / 407.6 mm / 0.0926 rad（Table II）；闭环跟踪误差 $0.363^\circ / 0.477^\circ$（Table III）
- 与本 idea 的关系：可借用的技术 / 理论参考（弹性梁主导模态数选取与形变状态可观性判据）
- 核对人与日期：Gemini，2026-12-06

### LABIT（2026）

- 标题：LABIT: Long-Horizon Robotic Assembly Benchmark for Industrial Tasks
- 作者 / 机构：Constantin Schempp, Christian Friedrich, Luca Kofler, Laura Suhm；未核实机构（摘要注明已投 Elsevier 期刊）
- 发表处：arXiv:2610.16398（2026-10）
- 链接：https://arxiv.org/abs/2610.16398 ；代码/数据：摘要称已公开（具体 URL 未核实）
- 核对深度：仅摘要
- 一句话：提出面向真实工业标准（DIN 规范）的长时程机器人装配基准，串联拧紧、放置、插入与卡扣（snapping）等高低公差子任务，并以传统力位混合控制建立基线。
- 输入模态：力-位控制基线（具体学习接口未核实）
- 力信号的用法：基线采用传统力-位混合控制（未涉及 VLA）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：工业标准件长时程装配（拧螺钉、放置、插入、弹性卡扣扣合等，含高低公差及误差跨步传播）
- 实验平台：真机工业装配套件（提供完整零件清单与 CAD 模型）
- 解决的难点：弥补现有基准（如单一 peg-in-hole）缺乏跨多步装配误差累积与工业复杂度分级指标的不足
- 留下的局限：主体仍为刚体及小型卡扣标准件，未包含大挠度弱刚性薄板/梁的整体变形耦合装配
- 关键数字：提出按装配复杂度分类的多层级可靠性与得分指标（按原语、子任务、类别与子装配汇总），具体数值因仅看摘要未核实
- 与本 idea 的关系：背景 / 基准参考（工业长时程装配任务定义与评分协议参考）
- 核对人与日期：Gemini，2026-12-06

### FORM（2026）

- 标题：FORM: Robot Manipulation through Direct Material Law Identification
- 作者 / 机构：Stepan Tretiakov, Ruihan Zhao, Cheng-Hsi Hsiao, Xingjian Li, Adam Thorpe, Hassan Iqbal, Sandeep Chinchali, Ufuk Topcu, Krishna Kumar；UC Berkeley、UT Austin
- 发表处：arXiv:2609.38105（2026-09，投 IEEE 会议/期刊）
- 链接：https://arxiv.org/abs/2609.38105 ；代码：https://github.com/form-robots/FORM
- 核对深度：全文
- 一句话：用弱形式动量守恒把单次交互观测到的材料位移和接触力直接转化为本构参数的线性最小二乘方程（与 MPM 离散完全一致），2–5 秒即可在线辨识未知可变形材料的物理定律并规划弹性杆插入等操作。
- 输入模态：视觉点跟踪（观测材料变形运动）/ 接触力（需要时测量）
- 力信号的用法：单次主动试探交互中的接触力+位移序列输入弱形式动量守恒方程，直接线性求解材料杨氏模量/屈服应力/黏度，而非作为黑盒策略输入
- 是否有显式的形变或物体物理状态表征：有（直接显式辨识连续体本构定律与弹性/弹塑性物理参数，并驱动 MPM 前向物理仿真规划）
- 对象与任务：弹性杆 / 弹塑性体 / 流体（弹性杆插入 elastic rod insertion、弹性球杆推杆、弹塑性面团塑形、液体定量倾倒）
- 实验平台：仿真（MPM）+ 真机硬件验证（4 项真实操作任务，具体臂型细节未核实）
- 解决的难点：现有可微物理辨识需反复前向仿真与轨迹反向传播（耗时 10–25 分钟且易陷入非凸局部最优）；FORM 化为线性求解提速至 2–5 秒且直接复用至新几何/新动作
- 留下的局限：需要可见表面点追踪以构造连续体应变场，无法直接用于大面积遮挡或纯端到端语言条件 VLA 任务；但**其“主动接触力-位移反演未知材料刚度”的范式是解决弱刚性构件跨刚度泛化的极强对照与技术灵感**
- 关键数字：物理参数辨识耗时从 10–25 分钟降至 2–5 秒；弹性参数辨识误差 $\le 3.4\%$，弹塑性参数误差 $\le 2\%$；真机面团塑形 IoU 达 72.4–77.8%，定量倾倒平均误差 3.8 mL（Abstract、Sec. I）
- 与本 idea 的关系：可借用的技术 / 强对照（显式物理辨识+规划 vs 端到端 VLA）
- 核对人与日期：Gemini，2026-12-06

### FRCH Automated Assembly（2026）

- 标题：Automated Terminal-to-Housing Assembly System for Flat Ribbon Cable Harness
- 作者 / 机构：Eunkyu Choi, Joonho Seo, Seungmin Lee, Seokhwan Jeong；未核实机构（摘要称已投 IEEE 期刊）
- 发表处：arXiv:2608.06996（2026-08）
- 链接：https://arxiv.org/abs/2608.06996 ；代码：未公开
- 核对深度：仅摘要
- 一句话：针对柔性扁平排线束（FRCH）多端子耦合插装难题，设计纯机械无视觉无力传感的四步机构序列（对准、斜滑、编织、夹紧），达成 83.75% 端到端成功率。
- 输入模态：无主动视觉与力觉传感（纯机械柔顺导向机构）
- 力信号的用法：没用
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：柔性扁平排线束（FRCH）多针脚端子插入护套的耦合柔性装配
- 实验平台：专用自动化装配原型机（80 次真机实验）
- 解决的难点：克服单端子插装方法无法应对的多根柔性线束几何耦合偏差与插入干涉失稳
- 留下的局限：依赖高度专用机械工装序列，无法泛化到多品种弱刚性构件或非结构化场景
- 关键数字：80 次试验端到端成功率 83.75%（前后半段分别 85.0% 和 82.5%），半速节拍 33 s（Abstract）
- 与本 idea 的关系：背景（反衬传统硬自动化在柔性线束装配上的专用化局限）
- 核对人与日期：Gemini，2026-12-06

### Delicate Snap-Fit Dual-Arm（2025）

- 标题：A Coordinated Dual-Arm Framework for Delicate Snap-Fit Assemblies
- 作者 / 机构：Shreyas Kumar, Barat S, Debojit Das, Yug Desai, Siddhi Jain, Rajesh Kumar, Harish J. Palanthandalam-Madapusi；印度理工学院甘地纳加尔分校（IITGN）、Addverb Technologies
- 发表处：arXiv:2511.18153（2025-11）
- 链接：https://arxiv.org/abs/2511.18153 ；代码/数据：摘要与正文称公开多模态卡扣数据集（具体 URL 未核实）
- 核对深度：全文
- 一句话：面向精密易损弹性卡扣装配（如眼镜片压入镜框、3C 接插件），用基于关节速度瞬变的轻量网络 SnapNet 在 100 Hz 检测卡扣扣合瞬间，并触发沿插入轴刚度骤降、保持侧向高刚度的双臂动态系统变阻抗控制。
- 输入模态：本体状态（关节速度滑动窗口，无需外置 F/T 传感器；文中同时对比了关节力矩与外部模态）
- 力信号的用法：历史窗口（关节速度/力矩时序滑动窗口经 1D-CNN-GRU-Attention 即 SnapNet 实时检测卡扣弹跳瞬变），触发事件驱动的变阻抗控制（VIC）以吸收过冲冲击力
- 是否有显式的形变或物体物理状态表征：无显式几何形变场；显式建模卡扣“弹性储能 → 临界释放 → 锁定”的接触事件相位
- 对象与任务：弹性卡扣 / 精密薄壁装配件（眼镜片入镜框、Type-C 接口、急停按钮、马克笔帽、定制卡扣基准套件）
- 实验平台：真机异构双臂平台（Franka FR3 + Addverb Heal Cobot）
- 解决的难点：解决弹性卡扣越过临界点瞬间能量骤放导致的过冲撞击与零件损毁；证明仅靠低摩擦协作臂关节速度瞬变即可在 <50 ms 延迟内高召回检测扣合
- 留下的局限：上游定位与抓取视为已知（无视觉端到端策略/VLA），在高摩擦或高减速比机械臂上关节速度瞬变不可观；仅处理局部卡扣突跳，不估计构件整体变形场
- 关键数字：SnapNet 离线 F1 达 0.9778（Table IV），Franka FR3 上实时检测召回率 >96%（笔帽 93.3%、水瓶盖 100%、Type-C 86.7%，Table V）；眼镜片-镜框精密装配成功率从纯位控 40%、定阻抗 73% 提升至事件触发 VIC 的 100%，峰值冲击力较定阻抗降低约 30%（Abstract、Table VII）
- 与本 idea 的关系：可借用的技术 / 任务参考（弹性卡扣“储能-突变”物理特性与轴向变刚度防过冲控制）
- 核对人与日期：Gemini，2026-12-06

### RL-FFC Insertion（2025）

- 标题：Reinforcement Learning for Robotic Insertion of Flexible Cables in Industrial Settings
- 作者 / 机构：Jeongwoo Park, Seabin Lee, Changmin Park, Wonjong Lee, Changjoo Nam；西江大学（Sogang University）
- 发表处：arXiv:2509.13731（2025-09）
- 链接：https://arxiv.org/abs/2509.13731 ；代码：未公开
- 核对深度：全文
- 一句话：面向亚毫米公差的工业柔性扁平排线（FFC）插装，在 PyBullet 视觉简化仿真中训练纯视觉 SAC 策略，部署时用 VLM 自动提示 SAM2 把真机 RGB 转为分割掩码实现零样本 real-to-sim 迁移。
- 输入模态：RGB（经 VLM + SAM2 转为 FFC 与插座二值语义分割掩码）
- 力信号的用法：没用（纯视觉位置控制输出 6D 连续位姿指令）
- 是否有显式的形变或物体物理状态表征：部分有（通过 SAM2 分割掩码显式保留柔性排线与插座的 2D 几何形状与相对位置，去除背景与机械臂纹理干扰）
- 对象与任务：弹性薄片/排线（工业显示器用柔性扁平排线 FFC 亚毫米级插入插座，要求双角误差均在公差内）
- 实验平台：仿真（PyBullet）+ 真机 6-DoF 工业机械臂（Nachi MZ07L）
- 解决的难点：规避工业高速机械臂真机 RL 探索的碰撞风险，并靠“仿真简化 + 真机分割掩码映射”跨越视觉 sim-to-real 鸿沟
- 留下的局限：完全没有力觉反馈与弹性接触力学建模，易受视角变化和低对比度颜色影响（棕排线近垂直视角成功率跌至 60%），且无插装受力保护
- 关键数字：自动分割 mIoU 达 98.78–99.93%（Table II）；真机零样本近垂直视角下宽蓝/宽棕/窄蓝/窄棕 FFC 插入成功率分别为 90%、60%、70%、90%，平均节拍 21.97–38.40 s（Table III）
- 与本 idea 的关系：可作 baseline / 对比参考（柔性薄片/排线亚毫米级工业插装的纯视觉 sim-to-real 基线）
- 核对人与日期：Gemini，2026-12-06

### Funnel Peg-in-Hole（2025）

- 标题：Robust Peg-in-Hole Assembly under Uncertainties via Compliant and Interactive Contact-Rich Manipulation
- 作者 / 机构：Yiting Chen, Kenneth Kimble, Howard H. Qian, Podshara Chanrungmaneekul, Robert Seney, Kaiyu Hang；莱斯大学（Rice University）、美国国家标准与技术研究院（NIST）
- 发表处：Robotics: Science and Systems (RSS) 2025（arXiv:2506.22766）
- 链接：https://arxiv.org/abs/2506.22766 ；代码：未公开
- 核对深度：全文
- 一句话：提出免学习的“操作漏斗（manipulation funnel）”形式化框架，利用阻抗控制下的主动碰撞交互在感知空间单调收缩目标孔位不确定性，再借助倾角接触约束在物理执行空间将轴孔引导至精准插入。
- 输入模态：触觉/位姿（接触稳态位姿观测）+ 笛卡尔阻抗控制
- 力信号的用法：借助阻抗控制被动吸收接触碰撞力并利用势能梯度贴壁滑移，非数据驱动的力历史策略
- 是否有显式的形变或物体物理状态表征：无形变表征；显式维护目标孔位在感知空间的可行区域（proposal region）集合
- 对象与任务：刚体紧公差轴孔装配（NIST ATB 圆孔/方孔/多尺寸孔等真实工业插装）
- 实验平台：仿真（PyBullet 感知漏斗验证）+ 真机 NIST Assembly Task Board（ATB）
- 解决的难点：证明在不依赖高精度视觉与海量训练数据的前提下，仅靠柔顺接触约束即可严格收缩感知与执行双重不确定性
- 留下的局限：严格依赖刚体多边形几何假设和稳定夹持（无手内滑移），不适用于装配过程中构件自身发生明显弯曲翘曲的弱刚性件
- 关键数字：NIST ATB 真实紧公差插装在多种先验不确定性下平均综合成功率达 9.44/10（94.4%，含 Round 8/12/16 均 10/10、Rectangle 8 9/10，Table II）
- 与本 idea 的关系：背景 / 基准参考（NIST ATB 工业装配基准与柔顺交互收缩不确定性思想）
- 核对人与日期：Gemini，2026-12-06

---

## 三、工业与航空制造领域的弱刚性 / 薄壁构件装配变形预测与控制（T-ASE / RCIM / JMS / CIRP Annals 专项）

> **领域总览结论**：在航空壁板、复材机身、汽车白车身钣金等弱刚性构件装配领域，过去近三十年（1997–2026）在 *ASME JMSE / JMD*、*CIRP Annals*、*Journal of Manufacturing Systems (JMS)*、*Robotics and Computer-Integrated Manufacturing (RCIM)* 与 *IEEE T-ASE* 形成了一条非常成熟的工程研究脉络。**核心建模范式几乎清一色为**：离线高精度 **FEM（有限元）** / **影响系数法（MIC）** / **降阶模型（POD/RPCA）或神经网络代理模型（自编码器、CGAN）** + **激光跟踪仪/三维点云在线测量** + **多点柔性工装定位优化或经典柔顺/阻抗控制器**。**极少（近乎没有）将端到端 VLA 或接触力历史模仿学习直接用于薄壁装配变形控制**（仅在刚体/微过盈轴孔装配或柔顺磨削中出现局部 RL/阻抗学习）。下表总结了核心文献的建模与控制范式：

| 论文短名（年份） | 期刊 | 对象与工艺 | 变形建模 / 感知方式 | 是否使用学习型控制策略 |
| --- | --- | --- | --- | --- |
| Liu & Hu（1997） | ASME JMSE | 汽车/通用柔性钣金装配 | FEM + 影响系数法（MIC）线性叠加 | 否（开环公差分析） |
| Camelio et al.（2003） | ASME JMD | 多工位柔性钣金装配 | 线性力学状态空间偏差传递模型 | 否 |
| Hu & Camelio（2006） | CIRP Annals | 柔顺装配系统 | 偏差流（Stream-of-Variation）+ 夹具控制 | 否（经典控制/工装补偿） |
| Shah et al.（2018） | IEEE T-ASE | 航空互联线缆（DLO）装配 | 含重力力学形状求解与相似缩放 | 否（离散原语运动规划） |
| Manohar et al.（2018） | JMS | 波音商用飞机机身垫片间隙 | 鲁棒 PCA（RPCA）降阶 + 稀疏激光测量 | 否（离线间隙预测与配垫） |
| Wen et al.（2019） | JMS | 航空复材机身虚拟装配 | 非线性 FEM 虚拟装配与残余应力分析 | 否（离线仿真分析） |
| Luo et al.（2021） | IEEE T-ASE | 车门铰链板等柔顺件 | 参数化空间包络几何偏差仿真 | 否（早期设计与工装选型） |
| Guo et al.（2023） | RCIM | 航空薄壁结构件 | 数字化可量化可控装配与数字孪生综述 | 否（工艺与数字孪生调控） |
| Xu et al.（2024） | RCIM | 双机器人薄壁件协同加工 | 机器人-薄壁件耦合刚度匹配模型 | 否（经典刚度匹配补偿控制） |
| Zhang et al.（2024） | JMS | 飞机大部件装配变形 | 三重注意力条件卷积自编码器（FEM 代理模型） | 否（仅快速场预测，无策略学习） |
| Liu et al.（2025） | RCIM | 大型薄壁构件装配 | 柔性工装阵列 + FEM 联合位姿优化 | 否（优化算法调工装） |
| Wang et al.（2026） | IEEE T-ASE | 批次精密过渡配合轴孔 | 力-视融合控制 + 多任务 RL + 多教师蒸馏 | **是（RL，但对象为刚体微过盈件）** |
| Li et al.（2026） | RCIM | 未知曲面薄壁件机器人磨削 | 在线形变与法向姿态自适应柔顺控制 | 否（自适应阻抗/柔顺控制） |
| Sun et al.（2026） | JMS | 考虑结构变形的飞机装配间隙 | 增强 PointNet++ + CGAN 代理模型（替代 FEM） | 否（仅端到端间隙代理预测） |

以下按年份从新到旧给出各篇固定格式核验记录（注：受 Elsevier / IEEE 付费墙限制，无公开 arXiv 版本者标注“仅摘要”，具体未公开数字一律标注“未核实”）：

### Sun et al. CGAN Gap Surrogate（2026）

- 标题：Predicting aircraft assembly gaps considering structural deformation: A CGAN-based surrogate modeling approach
- 作者 / 机构：Haorui Sun, Yifan Zhang, Linbei Jiang, Shouguo Zheng, Qing Wang, Yinglin Ke；浙江大学流体动力与机电系统国家重点实验室
- 发表处：Journal of Manufacturing Systems (JMS), Vol. 84, pp. 518–540（2026）
- 链接：https://doi.org/10.1016/j.jmsy.2025.12.018 ；代码：未公开
- 核对深度：仅摘要（核验 Crossref/OpenAlex 元数据及公开检索摘要，付费全文未打开）
- 一句话：用改进 PointNet++ 提取零件点云与工装调姿多源特征并驱动条件生成对抗网络（CGAN），作为昂贵有限元虚拟装配的端到端代理模型，直接预测考虑结构变形后的飞机装配间隙。
- 输入模态：点云（零件形貌）+ 工装定位运动参数（无实时机器人接触力历史）
- 力信号的用法：没用（以几何扫描点云与工装位移为输入，离线训练数据来自 FEM 仿真）
- 是否有显式的形变或物体物理状态表征：有（输出考虑结构弹性变形后的装配间隙分布场，由 FEM 数据监督）
- 对象与任务：航空薄壁结构件（飞机装配间隙预测）
- 实验平台：航空部件 FEM 仿真与测量数据（具体细节未核实）
- 解决的难点：克服传统 FEM 虚拟装配耗时极长、难以用于装配现场快速预测与闭环迭代的瓶颈
- 留下的局限：仅做离线/开环间隙预测代理模型，不直接输出机器人实时接触装配控制动作，也未引入接触力历史闭环
- 关键数字：未核实（付费全文受限；OpenAlex 统计 2026 年内已被引 7 次）
- 与本 idea 的关系：背景 / 场景支撑（证明航空弱刚性装配对快速变形预测与间隙约束的强烈工程需求）
- 核对人与日期：Gemini，2026-12-06

### Li et al. Thin-Walled Compliance Grinding（2026）

- 标题：Robot compliance control framework for grinding thin-walled parts with unknown surface: Deformation and orientation adaptation
- 作者 / 机构：Yuming Li, Zhihao Xu, Shufei Li, Zhaoyang Liao, Shuai Li, Xuefeng Zhou；广东省科学院智能制造研究所、香港城市大学、奥卢大学
- 发表处：Robotics and Computer-Integrated Manufacturing (RCIM), Vol. 98, 103147（2026）
- 链接：https://doi.org/10.1016/j.rcim.2025.103147 ；代码：未公开
- 核对深度：仅摘要（核验 Crossref/OpenAlex 元数据及公开检索摘要，付费全文未打开）
- 一句话：提出面向未知曲面薄壁件机器人磨削的柔顺控制框架，在接触加工过程中在线自适应工件弹性变形与表面法向姿态，避免过切或损伤弱刚性结构。
- 输入模态：力-力矩 / 机器人本体状态（具体传感器型号未核实）
- 力信号的用法：经典主动/被动柔顺控制回路中的实时接触力反馈，用于在线补偿薄壁件受压挠曲与法向偏差（非学习型 VLA）
- 是否有显式的形变或物体物理状态表征：有局部接触点薄壁挠曲变形与法向姿态自适应估计（具体形式未核实）
- 对象与任务：弹性薄壁件（未知曲面薄壁件机器人接触磨削）
- 实验平台：工业机器人磨削平台（具体型号未核实）
- 解决的难点：解决薄壁件在未知曲面几何公差与加工接触力双重作用下发生的实时挠曲失稳与过切问题
- 留下的局限：针对单点连续接触磨削的经典控制框架，未涉及多特征配合装配任务及泛化型策略学习
- 关键数字：未核实（付费全文受限；OpenAlex 统计 2026 年内已被引 11 次）
- 与本 idea 的关系：背景 / 技术参考（说明真实工业薄壁件接触作业离不开底层柔顺/阻抗控制）
- 核对人与日期：Gemini，2026-12-06

### Wang et al. FVFC-MTRL Batch Assembly（2026）

- 标题：A Robust and Compliant Robotic Assembly Control Strategy for Batch Precision Assembly Task
- 作者 / 机构：Bin Wang, Jiwen Zhang, Song Wang, Dan Wu；清华大学摩擦学国家重点实验室
- 发表处：IEEE Transactions on Automation Science and Engineering (T-ASE), Vol. 23, pp. 5502–5515（2026）
- 链接：https://doi.org/10.1109/tase.2026.3669249 ；代码：未公开
- 核对深度：仅摘要
- 一句话：针对大批量过渡配合轴孔因加工误差在“间隙配合”与“微过盈配合”间连续未知变化的问题，提出力-视融合控制器驱动的多任务 RL（FVFC-MTRL）与多教师策略蒸馏，学出统一的鲁棒柔顺装配策略。
- 输入模态：RGB（视觉）/ 力-力矩 / 本体状态
- 力信号的用法：作为力-视融合控制器及 RL 状态/奖励闭环反馈，学习不同配合量下的柔顺控制策略（非大模型 VLA）
- 是否有显式的形变或物体物理状态表征：无显式几何形变场；将连续未知的装配配合量（间隙/过盈）离散化为多教师子任务再蒸馏
- 对象与任务：刚体/微过盈精密轴孔（批次过渡配合精密装配）
- 实验平台：仿真 + 真机精密装配实验（具体臂型未核实）
- 解决的难点：工业批次件因公差导致接触刚度与卡阻阻力剧烈变化，单一固定策略难以兼顾间隙与过盈两种物理模态
- 留下的局限：对象为刚性轴孔而非大变形弹性板/梁，未处理构件自身挠曲变形
- 关键数字：MTRL 框架将训练效率提升 50%，真机实现更高的力柔顺性与装配成功率（Abstract）
- 与本 idea 的关系：背景 / 可借用的技术（多物理参数子任务蒸馏提升跨刚度/跨配合量鲁棒性）
- 核对人与日期：Gemini，2026-12-06

### Liu et al. Flexible Fixture Optimization（2025）

- 标题：A flexible fixture system with integrated position optimization for large thin-walled component assembly
- 作者 / 机构：Changhui Liu, Ke Jin, Yixi Zhao, Xiaojia Liu, Jianzhi Sun, Xin Li, Qirong Tang；同济大学、上海交通大学机械系统与振动国家重点实验室
- 发表处：Robotics and Computer-Integrated Manufacturing (RCIM), Vol. 93, 102929（2025）
- 链接：https://doi.org/10.1016/j.rcim.2024.102929 ；代码：未公开
- 核对深度：仅摘要（核验 Crossref/OpenAlex 元数据及公开检索摘要，付费全文未打开）
- 一句话：面向大型薄壁构件装配，设计可重构柔性工装系统并将工装定位点优化与有限元分析耦合，以最小化夹持与装配过程中的局部结构畸变。
- 输入模态：几何测量与 FEM 仿真参数（无实时学习策略输入）
- 力信号的用法：离线夹持力学与工装布局优化（无在线力历史策略）
- 是否有显式的形变或物体物理状态表征：有（基于 FEM 计算薄壁件在不同支撑布局下的整体位移畸变场）
- 对象与任务：大型弹性薄壁构件装配定位与夹紧
- 实验平台：可重构柔性工装硬件与 FEM 仿真（具体型号未核实）
- 解决的难点：减少大型弱刚性薄壁件在自重与夹紧力下的过度挠曲与装配错边
- 留下的局限：属于工装布局离线优化而非机器人在线端到端操控策略，难以应对非结构化接触偏差
- 关键数字：未核实（付费全文受限；OpenAlex 统计被引 17 次）
- 与本 idea 的关系：背景（工业弱刚性装配主流工装优化路线对照）
- 核对人与日期：Gemini，2026-12-06

### Zhang et al. C2AE-Tri Deformation Surrogate（2024）

- 标题：A surrogate modeling framework for aircraft assembly deformation using triplet attention-enhanced conditional autoencoder
- 作者 / 机构：Yifan Zhang, Qiang Zhang, Ye Hu, Qing Wang, Liang Cheng, Yinglin Ke；浙江大学流体动力与机电系统国家重点实验室
- 发表处：Journal of Manufacturing Systems (JMS), Vol. 77, pp. 708–729（2024）
- 链接：https://doi.org/10.1016/j.jmsy.2024.10.009 ；代码：未公开
- 核对深度：仅摘要（核验 Crossref/OpenAlex 元数据及公开检索摘要，付费全文未打开）
- 一句话：用三重注意力增强的条件卷积自编码器（C2AE-Tri）压缩高维 FEM 位移场和应力场，建立从装配控制参数到飞机大部件全场变形的快速代理模型。
- 输入模态：装配控制/边界条件参数 → 预测全场节点位移与应力场
- 力信号的用法：未核实（主要从装配控制参数直接映射 FEM 变形/应力场）
- 是否有显式的形变或物体物理状态表征：有（自编码器低维潜变量压缩并重构高维 FEM 位移与应力场）
- 对象与任务：航空薄壁/大型弱刚性结构装配变形预测
- 实验平台：航空装配 FEM 仿真数据（具体细节未核实）
- 解决的难点：实现高维结构位移/应力场的极大幅度降维与毫秒级前向替代预测
- 留下的局限：仅是离线 FEM 代理模型（输入为已知边界/控制参数而非机器人实时 RGB + 腕部力历史），未接入闭环控制或 VLA
- 关键数字：未核实（付费全文受限；OpenAlex 统计被引 14 次）
- 与本 idea 的关系：背景 / 思路对照（用自编码器低维隐变量压缩 FEM 位移场与本 idea 的 $z_t$ 呼应）
- 核对人与日期：Gemini，2026-12-06

### Xu et al. Dual-Robot Stiffness Matching（2024）

- 标题：A stiffness matching-based deformation errors control strategy for dual-robot collaborative machining of thin-walled parts
- 作者 / 机构：Longkun Xu, Desheng Zhang, Jinting Xu, Ruoqi Wang, Yuwen Sun；大连理工大学
- 发表处：Robotics and Computer-Integrated Manufacturing (RCIM), Vol. 88, 102726（2024）
- 链接：https://doi.org/10.1016/j.rcim.2024.102726 ；代码：未公开
- 核对深度：仅摘要（核验 Crossref/OpenAlex 元数据及公开检索摘要，付费全文未打开）
- 一句话：针对工业机器人自身柔性叠加薄壁工件柔性的双弱刚性耦合问题，提出双机器人“辅助支撑 + 刚度匹配”变形误差控制策略。
- 输入模态：机器人位姿与接触力/刚度模型（具体细节未核实）
- 力信号的用法：基于力学刚度耦合模型在线调控双臂支撑力与刚度以抑制薄壁挠曲（经典控制，非学习策略）
- 是否有显式的形变或物体物理状态表征：有（基于刚度矩阵耦合模型解析计算薄壁件受力变形误差）
- 对象与任务：航空/工业薄壁件双机器人协同加工（一臂加工、一臂顶撑抑振防变形）
- 实验平台：双工业机器人协同平台（具体型号未核实）
- 解决的难点：解决薄壁件加工中“工件变形+机器人柔顺”双向耦合引发的轮廓误差
- 留下的局限：面向轨迹已知的铣削/加工而非未知偏差下的自主装配策略学习
- 关键数字：未核实（付费全文受限；OpenAlex 统计被引 35 次）
- 与本 idea 的关系：背景 / 物理机制参考（强调薄壁操作中机器人刚度与构件刚度耦合的重要性）
- 核对人与日期：Gemini，2026-12-06

### Guo et al. Aeronautical Thin-Walled Assembly（2023）

- 标题：Analysis on quantifiable and controllable assembly technology for aeronautical thin-walled structures
- 作者 / 机构：Feiyan Guo, Qingdong Xiao, Shihong Xiao, Zhongqi Wang；北京科技大学、中国航空制造技术研究院（AVIC MTI）、西北工业大学
- 发表处：Robotics and Computer-Integrated Manufacturing (RCIM), Vol. 80, 102473（2023）
- 链接：https://doi.org/10.1016/j.rcim.2022.102473 ；代码：不适用
- 核对深度：仅摘要（核验 Crossref/OpenAlex 元数据及公开检索摘要，付费全文未打开）
- 一句话：系统分析航空薄壁结构件如何从传统“强行夹紧+人工修配”转向基于数字孪生、变形/应力演化监测与间隙补偿的可量化可控装配。
- 输入模态：工程综述涉及三维扫描测量、应力/变形传感器、数字孪生模型
- 力信号的用法：讨论装配夹紧力与内应力演化监测（非 VLA）
- 是否有显式的形变或物体物理状态表征：核心强调对薄壁结构应力与变形状态的可量化监测与控制
- 对象与任务：航空薄壁复材（CFRP）与金属壁板装配（蒙皮-骨架对合、隙差控制与低应力装配）
- 实验平台：航空制造体系综述
- 解决的难点：提炼航空弱刚性装配的核心痛点——强行合拢不仅引发外形超差，更会锁入隐蔽残余装配应力导致分层或疲劳失效
- 留下的局限：聚焦大型产线工艺与工装测量体系，尚未融合通用机器人策略学习与视觉-力觉大模型
- 关键数字：未核实（付费全文受限；OpenAlex 统计被引 41 次）
- 与本 idea 的关系：背景 / 动机支撑（直接印证“薄壁装配不仅要位置到位，更须满足形变与接触力/内应力约束”）
- 核对人与日期：Gemini，2026-12-06

### Luo et al. Parametric Space Envelope（2021）

- 标题：Early Stage Variation Simulation and Visualization of Compliant Part Based on Parametric Space Envelope
- 作者 / 机构：Chen Luo, Pasquale Franciosa, Darek Ceglarek, Zhonghua Ni, Zhijie Mo；东南大学、英国华威大学（University of Warwick）
- 发表处：IEEE Transactions on Automation Science and Engineering (T-ASE), Vol. 18, No. 3, pp. 1505–1515（2021）
- 链接：https://doi.org/10.1109/tase.2020.3035735 ；代码：未公开
- 核对深度：仅摘要
- 一句话：用少量边界控制点构造参数化空间包络（Parametric Space Envelope），在不依赖历史生产数据的早期设计阶段低维生成并可视化柔顺零件（如车门铰链板）的几何形态偏差。
- 输入模态：CAD 几何与公差规范（无机器人传感器输入）
- 力信号的用法：没用
- 是否有显式的形变或物体物理状态表征：有（由少量边界控制点参数化的连续变形包络，捕捉零件内部耦合形态误差）
- 对象与任务：汽车薄壁/柔顺件（可变形车门铰链板的早期装配偏差仿真与工装选型）
- 实验平台：CAD/CAE 仿真案例研究
- 解决的难点：传统刚体偏差分析忽略非刚性零件自身形态误差与内部耦合变形
- 留下的局限：仅面向设计阶段开环偏差仿真，无在线感知与机器人控制
- 关键数字：在汽车车门铰链板案例中可视化预测高风险装配区域并指导工装选择（具体量化指标未核实）
- 与本 idea 的关系：背景（低维参数化表达构件变形形态的制造工程先例）
- 核对人与日期：Gemini，2026-12-06

### Wen et al. Composite Fuselage Virtual Assembly（2019）

- 标题：Virtual assembly and residual stress analysis for the composite fuselage assembly process
- 作者 / 机构：Yuchen Wen, Xiaowei Yue, Jeffrey H. Hunt, Jianjun Shi；佐治亚理工学院、弗吉尼亚理工、波音公司（Boeing）
- 发表处：Journal of Manufacturing Systems (JMS), Vol. 52, pp. 55–62（2019）
- 链接：https://doi.org/10.1016/j.jmsy.2019.04.001 ；代码：未公开
- 核对深度：仅摘要（核验 Crossref/OpenAlex 元数据及公开检索摘要，付费全文未打开）
- 一句话：针对波音复材机身段装配，建立非线性 FEM 虚拟装配模型，定量预测强制调形载荷在卸载后锁入复材结构中的残余应力与几何回弹畸变。
- 输入模态：机身扫描尺寸偏差 + 作动器调形载荷（FEM 输入）
- 力信号的用法：离线非线性 FEM 计算作动器调形力与释放后残余应力的关系
- 是否有显式的形变或物体物理状态表征：有（FEM 全场位移与残余应力场）
- 对象与任务：航空大型碳纤维复材（CFRP）机身段对接装配
- 实验平台：非线性 FEM 虚拟装配仿真（波音实际工程背景）
- 解决的难点：量化揭示“仅对齐几何外形但施加过大装配力会锁入致命残余应力与分层风险”
- 留下的局限：全靠离线非线性 FEM 求解，非在线闭环机器人装配策略
- 关键数字：未核实（付费全文受限；OpenAlex 统计被引 43 次）
- 与本 idea 的关系：背景 / 关键物理动机（强力支撑弱刚性装配必须把形变/应力约束而非单纯末端位姿误差作为评价指标）
- 核对人与日期：Gemini，2026-12-06

### Manohar et al. PIXI-DUST Shim Gaps（2018）

- 标题：Predicting shim gaps in aircraft assembly with machine learning and sparse sensing
- 作者 / 机构：Krithika Manohar, Thomas Hogan, Jim Buttrick, Ashis G. Banerjee, J. Nathan Kutz, Steven L. Brunton；华盛顿大学、波音公司（Boeing）
- 发表处：Journal of Manufacturing Systems (JMS), Vol. 48, pp. 87–95（2018）
- 链接：https://doi.org/10.1016/j.jmsy.2018.01.011 ；代码：未公开
- 核对深度：仅摘要
- 一句话：在 54 架真实波音商用飞机生产数据上，用鲁棒主成分分析（RPCA）提取机身装配间隙的低维模态，并优化稀疏测点布置，仅用约 3% 激光扫描点即在公差内预测 99% 的装配垫片间隙。
- 输入模态：稀疏激光三维扫描测量点
- 力信号的用法：没用（旨在预测间隙并配垫，从而最小化合拢所需的强迫拉紧力 pull-down forces）
- 是否有显式的形变或物体物理状态表征：有（基于 RPCA 从历史实测提取的低维主成分空间/模态基）
- 对象与任务：航空大型机身结构件（波音商用飞机真实装配间隙预测与配垫优化）
- 实验平台：54 架波音商用客机真实产线历史测量数据（交叉验证）
- 解决的难点：大幅削减航空大型结构件高密度激光扫描和手工填隙的产线关键路径耗时
- 留下的局限：属于离线/静态几何测量降阶，未涉及动态接触过程或机器人在线力控装配
- 关键数字：在 54 架波音真实飞机数据上，仅使用常规激光扫描点数的约 3%，即可在目标测量公差内准确预测 99% 的垫片间隙（Abstract）
- 与本 idea 的关系：背景 / 强力理论依据（真实航空数据证明大尺寸弱刚性结构的装配变形/间隙高度集中在极低维主成分模态子空间内）
- 核对人与日期：Gemini，2026-12-06

### Shah et al. Interlinked DLO Aircraft Assembly（2018）

- 标题：Planning for Manipulation of Interlinked Deformable Linear Objects With Applications to Aircraft Assembly
- 作者 / 机构：Ankit Shah, Lotta Blumberg, Julie Shah；麻省理工学院（MIT）
- 发表处：IEEE Transactions on Automation Science and Engineering (T-ASE), Vol. 15, No. 4, pp. 1823–1838（2018）
- 链接：https://doi.org/10.1109/tase.2018.2811626 ；代码：未公开
- 核对深度：仅摘要
- 一句话：面向飞机装配中相互交联的线束固定夹持任务，在重力弹性力学模型下提出几何相似缩放性质以加速线缆构型计算，并规划满足交联约束的操作原语序列。
- 输入模态：已知夹具位姿、参考固定点与线缆物理参数
- 力信号的用法：离线考虑重力弹性平衡，无在线力觉闭环
- 是否有显式的形变或物体物理状态表征：有（含重力效应的弹性曲线解析形状模型与长度-刚度相似缩放律）
- 对象与任务：航空装配互联柔性线缆（固定到支撑结构卡箍）
- 实验平台：规划算法验证（真机细节未核实）
- 解决的难点：在存在多条交联约束与重力下垂的航空布线任务中，快速计算无违约的夹持安装顺序
- 留下的局限：开环模型规划，依赖已知线缆参数与夹具精确位姿，缺乏在线视触/力反馈应对未建模偏差
- 关键数字：提出跨长度与刚度的单位长度相似缩放性质以加速含重力 DLO 构型求解（具体耗时加速比因仅读摘要未核实）
- 与本 idea 的关系：背景（航空柔性件装配规划经典工作）
- 核对人与日期：Gemini，2026-12-06

### Hu & Camelio Compliant Assembly（2006）

- 标题：Modeling and Control of Compliant Assembly Systems
- 作者 / 机构：S. Jack Hu, Jaime Camelio；密歇根大学、密歇根理工大学
- 发表处：CIRP Annals, Vol. 55, No. 1, pp. 19–22（2006）
- 链接：https://doi.org/10.1016/s0007-8506(07)60357-6 ；代码：不适用
- 核对深度：仅摘要（核验 Crossref/OpenAlex 元数据及公开检索摘要，付费全文未打开）
- 一句话：奠基性提出柔顺装配系统的建模与控制统一框架，将线性弹性力学与多工位偏差流（Stream-of-Variation）理论结合，用于汽车与航空非刚性薄板装配质量控制。
- 输入模态：制造尺寸偏差与夹具位置测量
- 力信号的用法：通过静态刚度矩阵关联夹紧力与薄板弹回（spring-back）偏差
- 是否有显式的形变或物体物理状态表征：有（线性刚度矩阵与状态空间偏差向量）
- 对象与任务：汽车与航空非刚性薄板/钣金多工位装配系统
- 实验平台：理论建模与工业案例（具体细节未核实）
- 解决的难点：打破传统刚体公差累积假设，为柔性薄板装配的偏差传播与前馈/反馈工装补偿奠定理论基石
- 留下的局限：基于线性小变形与静态夹具假设，不含机器人动态接触交互与视觉/力觉学习策略
- 关键数字：未核实（付费全文受限；OpenAlex 统计被引 68 次）
- 与本 idea 的关系：背景（柔顺装配领域奠基文献）
- 核对人与日期：Gemini，2026-12-06

### Camelio et al. Multi-Station Variation（2003）

- 标题：Modeling Variation Propagation of Multi-Station Assembly Systems With Compliant Parts
- 作者 / 机构：Jaime Camelio, S. Jack Hu, Dariusz Ceglarek；密歇根大学、威斯康星大学麦迪逊分校
- 发表处：Journal of Mechanical Design (ASME JMD), Vol. 125, No. 4, pp. 673–681（2003）
- 链接：https://doi.org/10.1115/1.1631574 ；代码：未公开
- 核对深度：仅摘要
- 一句话：首次以线性力学和状态空间方程刻画柔顺钣金件在多工位装配中由零件误差、夹具误差和焊枪误差耦合引发的尺寸偏差传递规律。
- 输入模态：零件/夹具/焊枪初始制造偏差向量
- 力信号的用法：由零件刚度矩阵隐含处理夹紧与焊接释放回弹
- 是否有显式的形变或物体物理状态表征：有（多工位状态空间偏差向量与刚度灵敏度矩阵）
- 对象与任务：汽车车身柔性钣金多工位装配
- 实验平台：汽车车身装配案例仿真
- 解决的难点：将单工位柔顺件弹性变形拓展至多工位定位基准切换后的误差级联传播
- 留下的局限：仅适用于线性弹性静态公差分析，不面向自主机器人闭环接触装配
- 关键数字：OpenAlex 统计被引 319 次，奠定多工位柔顺装配状态空间法（Abstract）
- 与本 idea 的关系：背景（奠基文献）
- 核对人与日期：Gemini，2026-12-06

### Liu & Hu MIC Sheet Metal（1997）

- 标题：Variation Simulation for Deformable Sheet Metal Assemblies Using Finite Element Methods
- 作者 / 机构：S. Charles Liu, S. Jack Hu；密歇根大学（University of Michigan）
- 发表处：Journal of Manufacturing Science and Engineering (ASME JMSE), Vol. 119, No. 3, pp. 368–374（1997）
- 链接：https://doi.org/10.1115/1.2831115 ；代码：未公开
- 核对深度：仅摘要
- 一句话：提出影响系数法（Method of Influence Coefficients, MIC），只需预先求少量单位载荷 FEM 响应即可线性叠加预测薄板装配后的回弹变形，将蒙特卡洛有限元仿真加速数个数量级。
- 输入模态：薄板自由态制造偏差（FEM 节点位移）
- 力信号的用法：通过单位力灵敏度矩阵关联接触夹紧力与薄板变形回弹
- 是否有显式的形变或物体物理状态表征：有（线性 FEM 影响系数矩阵 $S$ 与节点偏差向量）
- 对象与任务：2D/3D 自由曲面柔性金属薄板装配偏差预测
- 实验平台：FEM 仿真案例
- 解决的难点：避免蒙特卡洛公差分析中成百上千次全量 FEM 计算的巨大算力开销
- 留下的局限：局限于线性弹性小变形和无接触状态切换的预定义接触点，无法应对机器人实时装配中不断变化的未知接触构型
- 关键数字：相对直接 FEM 蒙特卡洛仿真提速数个数量级且精度几乎一致，OpenAlex 统计被引 455 次（Abstract）
- 与本 idea 的关系：背景 / 奠基文献（弹性薄板“接触力 ↔ 变形场”线性刚度/影响系数关系的工程起源）
- 核对人与日期：Gemini，2026-12-06

---

## 四、常用评价指标与公开基准 / 数据集汇总

| 类别 | 常用评价指标 | 代表性公开基准 / 数据集 | 与弱刚性装配的适配度 |
| --- | --- | --- | --- |
| **任务完成与过程质量** | 二值装配成功率（SR）、长时程阶段完成率/得分（`LABIT`）、节拍时间（takt time，`RL-FFC`）、对齐公差内角点误差（mm） | `NIST ATB`（刚体紧公差轴孔/卡扣/线缆）、`LABIT`（2026，DIN 工业长时程装配）、`Delicate Snap-Fit`（2025，多模态卡扣数据集） | `NIST ATB` 与 `LABIT` 偏刚体与小卡扣，**尚无公认的“弹性薄板/梁/舱门接触装配”机器人学习公开基准** |
| **接触安全与力学约束** | 峰值接触力 $F_{\max}$ / 力矩峰值（`Delicate Snap-Fit`、`LeCo`）、接触力稳定性/方差、是否发生过冲/压溃/屈服损伤（Safe Success Rate，`ManiPhysicsBench`）、残余装配应力（`Wen et al.`） | `ManiPhysicsBench / ManiPhysicsZoo`（2026，含薄壁容器变形与损伤阈值）、`Deform360`（多视角视触觉薄片操作，引自 `HermiteTwin`） | **高度契合**：顶会审稿人极其看重“Task Success vs Safe/Deformation-Constrained Success”分离报告 |
| **几何形变与形状精度** | 节点位移 RMSE / 最大偏移（mm）、双向 Chamfer 距离（CD，$\text{mm}^2$ 或 mm）、表面 Dice / HD95、轮廓 IoU、装配隙差（shim gap error，mm） | `FabricBench`（2026，10k 织物资产+C0–C2 形变分级）、`ClothDojo`（2026，8k 轨迹）、`SoftGym` / `DaXBench` | 多聚焦布料/绳索/塑形，缺乏具有明确弯曲刚度与装配间隙公差的弹性结构件基准 |

---

## 五、这条线是怎么演化的

这条脉络呈现出**两条长期平行、直到 2025–2026 年才开始在局部靠拢的分支**：
1. **机器人学习社区的 DOM 主线**：从早期经典视觉/触觉反馈控制（`She et al. IJRR 2021`）与 3D 视觉伺服（`DeformerNet 2024`），经由 `SoftGym` / `DaXBench` 等早期布料/绳索仿真基准，在 2025–2026 年迅速升级为强调真实接触力耦合的高并发基准（`FabricBench`、`ClothDojo`）、基础动力学模型（`DLO-Anything`）以及薄壳级物理数字孪生（`HermiteTwin`、`FORM`）。然而，这一主线绝大多数工作仍围绕**低弯曲刚度的布料/绳索/面团**或**刚体轴孔插装**（`Funnel Peg-in-Hole`、`LABIT`）；少数切入工业柔性件装配的工作要么完全放弃力觉（`RL-FFC Insertion` 靠 SAM2 掩码做纯视觉 RL），要么仅关注局部卡扣瞬变检测与经典双臂变阻抗（`Delicate Snap-Fit`），极少涉及大挠度薄板/梁的整体变形感知与 VLA 决策闭环。
2. **航空与先进制造社区的弱刚性装配主线**：自 `Liu & Hu (1997)` 影响系数法（MIC）和 `Camelio / Hu (2003, 2006)` 柔顺偏差流理论起，沿 `Manohar (2018)` 稀疏测量+RPCA 降阶、`Wen (2019)` 复材残余应力分析，一直演化到 2024–2026 年的深度学习代理模型（`Zhang 2024` C2AE-Tri、`Sun 2026` CGAN）与薄壁柔顺加工/柔性工装优化（`Xu 2024`、`Liu 2025`、`Li 2026`）。该社区清晰地定义了**真实工业痛点**（装配间隙、残余内应力、结构变形超差），并证明了结构变形具有极强的低维模态特性；但几乎全部停留在“离线 FEM/代理预测 + 固定测量/工装/经典柔顺控制”范式，**尚未打通面向非结构化装配任务的视觉-力觉大模型策略（VLA）**。两条线的断层，恰恰构成了 `DeformForceVLA` 的潜在真实场景机会。
