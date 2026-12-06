# 脉络二：力觉 / 触觉增强的 VLA 与模仿学习（最核心竞争脉络）

> 本脉络直接对应 `docs/IDEA.md` 的核心竞争区：将力/力矩（F/T）、关节力矩或视触觉信号（单帧或历史窗口）接入 VLA 或扩散/流匹配模仿学习策略，用于接触丰富操作。下文严格按固定字段格式梳理，单独列节覆盖 **2025 年下半年至 2026 年 12 月**的新出工作，并专节整理“力/触觉是否真正有效及负面/模态坍缩结果”的实证证据。

---

## 一、2025 年下半年至 2026 年 12 月新出的 Force-Aware / Contact-Rich / Tactile VLA 专项

> 2025 年下半年以来，该方向呈现爆发式竞争态势，arXiv 上仅 2025-07 至 2026-12 标题/摘要直接涉及力/触觉/接触与 VLA 的工作即超过 95 篇（详见 `search-log.md` 的 `SL-05`、`SL-06`）。以下按时间从新到旧挑选最具代表性与最直接竞争的工作。

### GuidedVTLA（2026）

- 标题：GuidedVTLA: Where Proactive Tactile Guidance Meets Reactive Tactile Refinement
- 作者 / 机构：Shengqi Xu, Guojin Zhong, Yutao Fan, Tianyi Lu 等；复旦大学、NeoteAI、哈尔滨工业大学、香港中文大学（深圳）
- 发表处：arXiv:2612.05631（2026-12）
- 链接：https://arxiv.org/abs/2612.05631 ；代码：https://github.com/Shengqi77/GuidedVTLA
- 核对深度：全文
- 一句话：把光学触觉的时序动力学同时用作慢专家的接触阶段主动路由（MoE）和快专家的低频谱动作块修正，实现多阶段接触丰富操作。
- 输入模态：RGB / 触觉（光学触觉图像及光流变形）/ 本体状态 / 语言
- 力信号的用法：历史窗口（累积触觉光流位移均值 + 帧间瞬时差分）；作为共享引导信号驱动慢专家的 contact-aware MoE 路由，并调制快专家在低频谱子空间对动作块的实时修正强度
- 是否有显式的形变或物体物理状态表征：部分有（提取光学触觉凝胶的累积位移与帧间瞬时变化来表征接触阶段与切换，但属于传感器表面而非被操作构件的整体形变场；无构件形变监督）
- 对象与任务：刚体 / 多阶段接触装配（如多齿轮装配等真机任务及 UniVTAC 仿真 8 任务）
- 实验平台：仿真（UniVTAC 8 任务）+ 真机多阶段接触任务（20 trials/任务）
- 解决的难点：现有视触觉方法仅把触觉当作局部被动反馈，忽视了触觉时序动态对长时程多阶段接触切换的主动路由价值，且未对动作块修正做频域平滑约束
- 留下的局限：未涉及弹性薄壁/梁板等弱刚性结构构件装配；依赖光学触觉凝胶表面形变，无法直接反映构件远端/整体结构弹性弯曲模态；未见类似 D2 的均值力安慰剂对照
- 关键数字：真机多阶段任务与 UniVTAC 8 任务均取得最优成功率（Table 1、Table 2；含按模态分组对比及触觉动态特征消融）
- 与本 idea 的关系：直接竞争
- 核对人与日期：Gemini，2026-12-06

### RT2C（2026）

- 标题：RT$^2$C: Closing the Tactile Feedback Loop in Real-Time Chunking for Dexterous Manipulation
- 作者 / 机构：Xingyu Ji, Tutian Tang, Wanli Xing, Wensi Huang, Cewu Lu, Kaifeng Zhang, Qiaojun Yu；上海交通大学、Sharpa、上海人工智能实验室、中国科学技术大学
- 发表处：arXiv:2611.38170（2026-11）
- 链接：https://arxiv.org/abs/2611.38170 ；代码：未公开（项目页 https://jxyjxyw.github.io/RT2C ）
- 核对深度：全文
- 一句话：保持异步 VLA 主干冻结，在其输出干净动作块后叠加轻量级反射触觉模块（RTM）逐控制步局部重加噪-滑动窗口去噪，并用 Feedback Replay 消除跨块跳变。
- 输入模态：RGB / 力-力矩（关节力矩历史）/ 触觉（指尖触觉历史）/ 本体状态 / 语言
- 力信号的用法：历史窗口（近期本体、关节力矩与指尖触觉历史）；送入轻量级反射模块 RTM，在每个控制步对慢主干生成的干净动作块做阶梯式重加噪与滑动窗口去噪；跨块切换时用 Feedback Replay 回放规划延迟期间收集的触觉观测
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：脆弱/薄片/刚体与轻度软物双臂灵巧操作（10 项真机双臂任务，含蓝莓、面包、薄卡片抽取、插接件对准等）
- 实验平台：真机双臂灵巧手平台（10 项真实任务）
- 解决的难点：异步实时动作块（RTC）在规划延迟期间若加入逐帧触觉修正，会导致新旧动作块边界不连续与控制跳变
- 留下的局限：聚焦灵巧手抓捏与薄卡片/易碎品操作，未面向弱刚性工程构件装配，无显式形变表征；做了去掉实时触觉与 Feedback Replay 的消融，未做等维均值安慰剂对照
- 关键数字：10 项任务平均成功率 76.5%，较基线提升 5.0 个百分点，在 Blueberry / Bread / Card 上分别提升 15 / 20 / 20 个百分点；Feedback Replay 在 Blueberry 与 Card 上分别降低边界跳变比 10.9% / 5.4%、过渡加加速度（jerk）6.8% / 20.3%（Abstract、Sec. IV）
- 与本 idea 的关系：直接竞争 / 可借用的技术（异步流匹配块内高速力闭环）
- 核对人与日期：Gemini，2026-12-06

### FiLM-VLA / How Force Enters Matters（2026）

- 标题：How Force Enters Matters: FiLM Conditioning for Behavior-Cloned VLA Policies
- 作者 / 机构：Chanho Lee；LG CNS
- 发表处：arXiv:2611.36786（2026-11）
- 链接：https://arxiv.org/abs/2611.36786 ；代码：未公开
- 核对深度：全文
- 一句话：证明将六维腕力直接拼进 VLA 状态向量会导致策略在接触时无视力信号继续下压，而把已有力特征通过 FiLM 仿射调制注入状态 token 可使策略获得随外力单调增强的因果制动与分布外安全退让。
- 输入模态：RGB / 深度（colorized）/ 力-力矩（6 轴腕力）/ 真空吸盘密封信号 / 本体状态 / 语言
- 力信号的用法：单帧（从已有 6D 腕力计算接触标志、力幅值与密封状态组成条件向量，并从原始状态中屏蔽原始腕力，仅通过单一 FiLM 仿射调制层作用于 VLA 状态 token；不改主干结构，可后装到已训练策略）
- 是否有显式的形变或物体物理状态表征：有轻量接触条件向量（contact, force magnitude, seal），非物体形变场
- 对象与任务：刚体高刚度力敏负载（真空吸盘拾取力敏堆叠负载，要求触碰即停不得超过安全力上限）
- 实验平台：真机机械臂 + 腕部 6D F/T 传感器 + 真空吸盘（含离线与真机反事实外力探针测试）
- 解决的难点：揭示行为克隆 VLA 即使输入了完整六维力且离线模仿误差相同，仍只学到“模板化力响应”，遇超分布外力不会加强制动；以因果探针（推理时强制注入外力）量化力通路的因果权威度
- 留下的局限：对象为刚性堆叠件，仅单帧力幅值标量调制而非时序力历史，未考虑构件自身弹性形变耦合；但**其方法与反事实探针思想直接冲击本 idea 的 D0/D1/D2 实验设计**
- 关键数字：相同数据与同等模仿误差下，朴素拼力 VLA 在真机每次尝试均撞破安全力上限触发急停，而 FiLM 策略在所有尝试及 3 种堆叠高度（含未见高度）下均自主低力停止，离线与真机反事实探针均复现了随力单调增强的交叉响应（Abstract、Sec. I、Sec. V）
- 与本 idea 的关系：直接竞争 / 关键方法论警示（可借用 FiLM 注入与推理时反事实探针评估）
- 核对人与日期：Gemini，2026-12-06

### FORTH（2026）

- 标题：FORTH: Grounding Tactile VLA Execution via Forward-Only Proxy-Control Pairing
- 作者 / 机构：Junde Li, Wei-Han Yu, Xiangyi Chu, Yaoxin Li, Jiawei Xu, Ka-Fai Un, Pui-In Mak；澳门大学
- 发表处：arXiv:2611.26744（2026-11）
- 链接：https://arxiv.org/abs/2611.26744 ；代码：https://github.com/Jordanlllll/FORTH
- 核对深度：全文
- 一句话：指出冻结 VLA 主干存在“力错位落地（force misgrounding）”，提出无反向传播的 Forward-Forward 局部触觉编码器 + 零阶动作头适配器 + 连续滑移守护门控 SlipGuard，并在弹塑性薄壳上验证防止压溃。
- 输入模态：RGB / 触觉（光学触觉空间接触图）/ 本体状态 / 语言
- 力信号的用法：短时序（2 帧防抖剪切比门控 SlipGuard + 层局部 Forward-Forward 触觉主干保持空间接触几何 + 零阶低秩动作头适配）
- 是否有显式的形变或物体物理状态表征：无完整构件形变场，但显式监测接触界面剪切滑移率与压溃阈值
- 对象与任务：橡胶/塑料/金属与**弹塑性结构薄壳**抓持防滑/防压溃，以及 LIBERO 三个仿真套件
- 实验平台：仿真（LIBERO）+ 真机边缘部署平台 + 弹塑性薄壳测试台
- 解决的难点：揭露“代理损失下降 ≠ 物理力控制落地”的三重断裂（冻结视觉主干丢失接触几何、下游损失掩盖梯度对齐、离散滑移指示器引发优化坍缩）
- 留下的局限：薄壳实验仅停留在抓持防压溃与防滑移，未做薄壁构件对准/插装等接触装配闭环，未建构件级显式形变估计
- 关键数字：弹塑性结构薄壳上 SlipGuard 峰值抓握力低于基线反射斜坡从而避免永久塑性压溃；LIBERO 三个套件达到 SOTA 级别平均成功率，同时激活显存峰值显著降低（Abstract）
- 与本 idea 的关系：直接竞争（含弹塑性薄壳与触觉 VLA 边缘部署）
- 核对人与日期：Gemini，2026-12-06

### TacInno（2026）

- 标题：TacInno: Teaching Vision-Language-Action Models the Contact Dynamics Beyond Vision and Action
- 作者 / 机构：Weile Li, Yunfan Lou, Muqing Shi, Zihao Zhang, Zhenbiao Huang, Boxian Yao, Xiyu Zhu, Zhibo Pang；上海科技大学、中科院工业人工智能研究院、北京大学、圣路易斯华盛顿大学等
- 发表处：arXiv:2611.26405（2026-11）
- 链接：https://arxiv.org/abs/2611.26405 ；代码：未公开（项目页 https://tacinno.github.io ）
- 核对深度：全文
- 一句话：提出“触觉新息（tactile innovation）”——只提取视觉和已执行动作无法解释的未来触觉残差变化编码为离散码，仅作 VLA 训练辅助目标，部署时不增加额外模块。
- 输入模态：RGB / 触觉（视触觉多帧输入）/ 本体状态 / 语言
- 力信号的用法：多帧视触觉观测作为输入，同时用条件 VQ 分词器将未来窗口内视觉与动作无法解释的“触觉残差（innovation）”压缩为 16-bit 离散码，在 $\pi_0$（PaliGemma + Gemma-300M Flow Matching）训练时作为辅助预测目标
- 是否有显式的形变或物体物理状态表征：有隐式/离散“不可见接触动态新息码”（仅训练期辅助监督，部署期无额外开销，非构件几何形变场）
- 对象与任务：刚体/容器接触丰富操作（UniVTAC 仿真 6 任务 + 真机 4 任务如 Lift Can、插装等）
- 实验平台：仿真（UniVTAC，每任务 50 条示教）+ 真机 Franka FR3 配视触觉传感器
- 解决的难点：通过“tactile-off 测试”（推理时关闭触觉）发现许多已有视触觉 VLA 几乎不依赖触觉输入，原因是大部分触觉变化可由视觉与动作直接预测（信号冗余）
- 留下的局限：对象非弱刚性弹性构件，依赖视触觉传感器的凝胶变形而非六维力历史；其“推理时关闭触觉（tactile-off）”测试与“编码全部触觉 vs 仅编码残差”消融是极具说服力的对照设计（优于单纯 D2）
- 关键数字：UniVTAC 仿真 6 任务平均成功率 87.5%（超最强基线 SimpleTouch / N₀-VTLA 10.7 / 12.2 个百分点，Table 1）；真机 4 任务平均 70.5%（超最强基线 9.0 个百分点）；Lift Can 在 tactile-off 测试下从 88% 骤降至 0%，证明策略真正因果依赖触觉；若改为预测全部触觉变化而非残差新息，抓取任务下降 21 个百分点（Sec. 1、Tab. 1、Tab. 2）
- 与本 idea 的关系：直接竞争 / 关键可借用技术（“视觉+动作不可解释残差”思路与 tactile-off 因果验证协议）
- 核对人与日期：Gemini，2026-12-06

### CoRA-VTLA（2026）

- 标题：CoRA-VTLA: Contact-Guided Attention and Queryable Response Memory for Tactile Post-Training
- 作者 / 机构：Chengye Song, Rui Song, Shengqi Wang, Jiawei Zhang, Hongzhou Wang, Xueyang Guo, Yang Liu；大连理工大学、吉林大学、清华大学、Enomind Technology
- 发表处：arXiv:2611.23963（2026-11）
- 链接：https://arxiv.org/abs/2611.23963 ；代码：未公开（项目页 https://cora-vtla.github.io/ ）
- 核对深度：全文
- 一句话：用可查询动作–响应记忆记录近期每次动作引起的指尖压力与腕力变化，配合接触引导视觉注意力监督，防止 VLA 后训练接入触觉后视觉注意力分散。
- 输入模态：RGB / 力-力矩（腕部 6D wrench）/ 触觉（指尖压力图或光学触觉）/ 本体状态 / 语言
- 力信号的用法：历史窗口（可查询 action-response memory 存储连续动作引发的载荷差分与相对初值腕力；语义时间编码器将绝对压力与腕力编码为语义 token 送入 VLM 前缀，当前接触与检索记忆 token 送入 Action Expert 后缀；附带下一帧响应预测预训练）
- 是否有显式的形变或物体物理状态表征：有接触语义标签（contact / stability / load change）及下一步载荷响应预训练，无物体形变场
- 对象与任务：受阻插装/管件插入等精密装配任务（3 个自建 MuJoCo 任务 + 公开 UniVTAC Insert Tube + 3 个真机任务）
- 实验平台：仿真（MuJoCo、UniVTAC）+ 真机（腕力 + 压力/光学触觉）
- 解决的难点：指出单帧触觉无法区分“顶到障碍物增载”与“正常落位”，且直接触觉融合会分散动作专家对指尖接触区域的视觉注意力
- 留下的局限：未针对弱刚性薄壁/板梁的大范围弹性形变建模；任务以插管/插装为主
- 关键数字：3 个 MuJoCo 任务平均成功率 73.33%，同传感器输入的直接触觉融合仅为 50.0%；UniVTAC Insert Tube 达 67%；3 个真机任务平均 66.7%（Abstract、Fig. 1）
- 与本 idea 的关系：直接竞争（同时用到腕力历史差分 + 接触响应预训练 + VLA 动作专家）
- 核对人与日期：Gemini，2026-12-06

### ForceHarness（2026）

- 标题：ForceHarness: Turning Force into Action and Physics for Frozen Frontier Models
- 作者 / 机构：Ke Sun, Kevin Yuchen Ma, Yike Zhang, Yanzhe Chen, Mike Zheng Shou；新加坡国立大学 Show Lab
- 发表处：arXiv:2611.21099（2026-11）
- 链接：https://arxiv.org/abs/2611.21099 ；代码：未公开（项目页 https://showlab.github.io/ForceHarness ）
- 核对深度：全文
- 一句话：不微调冻结大模型，通过底层自终止力基元闭环与“力轨迹→带不确定度物理量”翻译层，让 API 级视觉大模型零样本完成隐藏物理变量操作，并开源 7 任务 HiddenPhys 基准。
- 输入模态：RGB / 力-力矩（腕力或无腕力传感器的关节力矩估计）/ 语言
- 力信号的用法：历史轨迹片段（在自终止力基元内高频实时闭环调节，完成后由物理翻译层将整段力轨迹转译为带不确定度的物理量，以工具返回值喂给冻结大模型）
- 是否有显式的形变或物体物理状态表征：有（将力轨迹显式转译为接触刚度/阈值/载荷等物理量与不确定度）
- 对象与任务：含隐藏物理变量（未知摩擦力、刚度、阻力阈值等）的接触操作；ForceBench + 自建 HiddenPhys（7 任务）+ 6 个真机接触任务
- 实验平台：仿真（MuJoCo HiddenPhys、ForceBench）+ 真机（无腕力传感器机械臂，仅关节力矩标定）
- 解决的难点：冻结大模型决策频率远低于接触演化速度，且无法直接解读原始力时序；同时证明对较小模型而言，输入“显式物理量”显著优于输入原始力数值
- 留下的局限：依赖人工封装的力基元（guarded move / slide / insert）与冻结大模型工具调用，不适用于连续多自由度协同形变装配动作生成；但**其消融结论直接支撑“将原始力转为显式物理表征对小模型更有效”**
- 关键数字：真机 6 任务将 GPT-6 Astra 零样本成功率从 3.3% 提至 90.0%；ForceBench 从 70.0% 提至 87.5%（+17.5 pp）；HiddenPhys 从 62.1% 提至 96.4%（+34.3 pp），远超约 200 条示教训练的 Diffusion Policy 与 ForceVLA（Abstract、Sec. I）
- 与本 idea 的关系：可借用的技术 / 背景对比（其 HiddenPhys 基准及“物理量转译优于原始力”消融值得直接引用）
- 核对人与日期：Gemini，2026-12-06

### DEFT-VLA（2026）

- 标题：DEFT-VLA: Stage-Localized Force Specialization for Contact-Rich Robotic Manipulation
- 作者 / 机构：Zan Huang, Yibo Qiu, Kan Ding, Xuanping Zhang, Ao Tian, Ronald Xu, Mingzhai Sun；中国科学技术大学苏州高研院、西交利物浦大学
- 发表处：arXiv:2610.14854（2026-10）
- 链接：https://arxiv.org/abs/2610.14854 ；代码：未公开
- 核对深度：全文
- 一句话：揭示接触操作存在阶段性感知冲突（非接触阶段力是噪声，接触阶段视觉与本体位姿易成捷径），采用双专家分工与接触期视觉模糊+状态 token 掩码课程学习。
- 输入模态：RGB / 力-力矩（因果腕力历史用于阶段估计 + 接触专家力 token）/ 本体状态 / 语言
- 力信号的用法：历史窗口（轻量级阶段估计器融合视觉、本体与因果腕力历史以路由专家；接触专家接收额外力 token，并在仅限接触段的数据上用视觉抑制 + 本体状态 token 掩码课程微调）
- 是否有显式的形变或物体物理状态表征：无物体形变表征（仅有接触/非接触阶段路由估计）
- 对象与任务：精密接触装配与表面作业（移液枪吸头安装、双臂移液吸取、擦白板；含未见抓持高度泛化）
- 实验平台：真机双臂/单臂平台 + 腕部 F/T 传感器
- 解决的难点：缓解全局统一微调导致的“非接触期被力噪声干扰、接触期视觉与本体位姿形成捷径压制力模态”
- 留下的局限：未涉及弹性薄壁构件及其显式形变估计；擦白板任务仍需手动切换专家（Sec. V 局限提及）
- 关键数字：三项真机任务整体成功率较基线提升 20–40 个百分点，提升主要集中在力敏感接触阶段（Abstract、Table I）
- 与本 idea 的关系：直接竞争 / 可借用的技术（状态 token 掩码与接触段局部力特化）
- 核对人与日期：Gemini，2026-12-06

### MIM-VLA（2026）

- 标题：MIM-VLA: Learning Physical Interaction Representations from Gripper Motor Feedback
- 作者 / 机构：Jaeyoung Lee, Jiyeon Koo, Taehwa Kim, Yerin Cha, Andrew Jaeyong Choi；嘉泉大学（Gachon University）
- 发表处：arXiv:2610.08425（2026-10）
- 链接：https://arxiv.org/abs/2610.08425 ；代码：未公开
- 核对深度：全文
- 一句话：在 **SmolVLA** 上利用夹爪电机电流/位置/速度历史预训练 128 维交互表征 token，仅注入夹爪动作通路以区分外观相似但刚度/阻力不同的物体并轻柔抓取易碎物。
- 输入模态：多视角 RGB / 夹爪电机反馈历史（电流、位置、速度、信号有效性）/ 本体状态 / 语言
- 力信号的用法：历史窗口（Motor Interaction Module 编码近期夹爪电机电流-位置-速度历史为 128 维交互 token，预训练阶段用人工标注的接触与交互阶段辅助头监督；冻结 SmolVLM，仅条件化 **SmolVLA** 的夹爪动作通路，不改动机械臂位控接口）
- 是否有显式的形变或物体物理状态表征：有（128 维交互阻力/接触阶段表征 token，带辅助监督，可支持 MEM 选择器比较物体柔顺度/阻力差异，但无构件几何形变场）
- 对象与任务：不同交互阻力物体主动探测区分（13 对物体）、外观相似真品/仿品分辨、易碎物体轻柔抓取（含未见实例）
- 实验平台：真机低成本臂/夹爪（无需额外 F/T 或触觉阵列，基于 SmolVLA）
- 解决的难点：**直接给出了在 SmolVLA 上接入时序力/电机反馈历史的公开先例**，并证明冻结 SmolVLM 仅条件化动作通路可稳定提升交互感知
- 留下的局限：仅针对单一夹爪平台的 1D 电流反馈与抓握动作，无法处理 6 轴腕力耦合下的薄板/梁多模态装配形变
- 关键数字：13 对物体高阻力判别任务中，MIM-VLA 正确率达 75.0%，显著高于 SmolVLA 基线的 48.8%（Abstract）
- 与本 idea 的关系：直接竞争 / **SmolVLA 接入时序力表征的直接先例**（定向问题 6 关键证据）
- 核对人与日期：Gemini，2026-12-06

### Opt2VLA（2026）

- 标题：Opt2VLA: Force-Aware Vision-Language-Action for Contact-Rich Humanoid Whole-Body Manipulation
- 作者 / 机构：Fukang Liu, Yipu Chen, Jaehwi Jang, Danfei Xu 等；佐治亚理工等（作者信息见 arXiv:2609.23968）
- 发表处：arXiv:2609.23968（2026-09）
- 链接：https://arxiv.org/abs/2609.23968 ；代码：未公开
- 核对深度：全文
- 一句话：基于 GR00T-N1.7 输入上肢关节力矩历史，在 VLA 到全身控制接口上显式联合输出几何运动目标与连续接触力参考，并由全身轨迹优化（TO）生成物理一致的力矩监督数据。
- 输入模态：RGB / 力-力矩（上肢感知关节力矩历史）/ 本体状态 / 语言
- 力信号的用法：历史窗口（上肢关节力矩历史扩展进 GR00T-N1.7 输入空间，同时动作空间扩展显式接触力参考指令，交由带力矩监督的 RL 全身控制器追踪）
- 是否有显式的形变或物体物理状态表征：无物体形变表征（动作接口显式输出接触力参考）
- 对象与任务：刚体/环境受限接触人形全身操作（3 项接触丰富人形任务，如推入受限空间、按语言指定力档位调节接触力）
- 实验平台：仿真与人形全身控制框架（基于 GR00T-N1.7 + 全身 TO + RL 控制器）
- 解决的难点：纯几何运动目标在接触后无法区分“相似轨迹但不同接触力需求”，通过 TO 生成物理可行的动作–力配对数据替代昂贵遥操作
- 留下的局限：聚焦人形刚体推压/全身力控，未考虑弱刚性被操作构件弹性形变
- 关键数字：三项接触丰富人形任务上显式力条件化显著提升力跟踪精度、语言指定力档位一致性与闭环完成率（Abstract、Sec. III-A）
- 与本 idea 的关系：可借用的技术（轨迹优化/物理仿真生成多模态力数据 + 显式力指令接口）
- 核对人与日期：Gemini，2026-12-06

### CompVLA（2026）

- 标题：CompVLA: A Variable Compliance Vision-Language-Action Model for Contact-rich Manipulation
- 作者 / 机构：Jongmin Kim, Junsu Ha, Che-Sang Park, Minchang Song, Hyeokju Jeong, Himchan Hwang, Jianlong Fu, Frank C. Park；首尔国立大学、微软亚洲研究院
- 发表处：Conference on Robot Learning (CoRL) 2026（arXiv:2609.23614）
- 链接：https://arxiv.org/abs/2609.23614 ；代码：未公开（项目页 https://compvla.github.io ）
- 核对深度：全文
- 一句话：在主流 VLM+Action Expert 架构上新增独立的 Compliance Expert，联合预测参考运动轨迹、$SE(3)$ 方向性对角刚度矩阵与虚拟位移，由几何阻抗控制器执行。
- 输入模态：RGB / 本体状态 / 语言（训练阶段利用遥操作 F/T 数据反推刚度与虚拟位移标签，推理时以 RGB 与语言为主）
- 力信号的用法：训练期用 F/T 测量推导方向性刚度与虚拟位移监督目标，推理期由 Compliance Expert 输出变柔顺参数，交几何阻抗控制器在 $SE(3)$ 上实现方向柔顺与施力调制
- 是否有显式的形变或物体物理状态表征：无物体形变表征（输出机器人端显式方向刚度与虚拟位移）
- 对象与任务：刚体/表面接触操作（3 项真机接触丰富任务：擦白板、取杯/分杯等方向柔顺与力调制任务）
- 实验平台：真机机械臂 + F/T 遥操作采集 + $SE(3)$ 几何阻抗控制
- 解决的难点：指出 ForceVLA、TA-VLA 虽输入了力但动作空间仍是纯位置控制，无法主动调节各方向刚度
- 留下的局限：接触前难以从 F/T 推导期望刚度，且聚焦单一主导柔顺方向（Sec. 7 局限）；未涉及弱刚性被装配件的形变约束
- 关键数字：3 项接触丰富任务平均成功率 67.1%，超过最强基线（含 ForceVLA、TA-VLA）12.7 个百分点（Table 1、Sec. 6）
- 与本 idea 的关系：直接竞争 / 可作 baseline（尤其对照本 idea 仍输出纯位姿 $a_t \in \mathbb{R}^7$ 的短板）
- 核对人与日期：Gemini，2026-12-06

### ForceRFT（2026）

- 标题：ForceRFT: Refining VLA Actions through Force-Guided Residual Reinforcement Learning
- 作者 / 机构：Yichen Wang, Chaoyang Zhang, Xuqi Su, Jun Ma, Haiyue Zhu, Xiaocong Li；宁波东方理工大学、江南大学、上海交通大学、香港科技大学（广州）、新加坡国立大学
- 发表处：arXiv:2609.22840（2026-09）
- 链接：https://arxiv.org/abs/2609.22840 ；代码：未公开
- 核对深度：全文
- 一句话：冻结经示教微调的 **SmolVLA** 力条件先验策略，用轻量级力引导残差强化学习（结合人类纠正与自主执行结果）在动作块执行期内逐指令微调末端位姿。
- 输入模态：RGB / 力-力矩（决策时刻腕部 6D wrench 及其时间差分）/ 本体状态 / 语言
- 力信号的用法：短历史/一阶差分（决策时刻腕部力矩 + 时间变化量，同时送入冻结的力条件 SmolVLA 先验和轻量级残差 Actor + Twin Critics）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：刚体接触装配与擦拭（插头插入、环套轴装配、擦白板 3 项真机任务）
- 实验平台：真机机械臂 + 腕部六维 F/T 传感器；底座为 **SmolVLA**
- 解决的难点：纯示教模仿学习的力条件 VLA 无法从真机部署失败结果中学习恢复策略；限制 TD 自举不跨过人类干预边界
- 留下的局限：无弹性可变形件与形变表征；在 SmolVLA 上采用外部残差 RL 修正，未检验显式物理状态监督
- 关键数字：插头插入、环套轴、擦白板 3 项真机任务自主成功率均高于 SmolVLA-SFT、Force Prior 与残差模仿学习基线，插头插取消融证实执行期实时腕力反馈的必要性（Abstract、Sec. IV）
- 与本 idea 的关系：直接竞争 / **SmolVLA + 腕力闭环的直接先例**
- 核对人与日期：Gemini，2026-12-06

### VT-Bridge（2026）

- 标题：VT-Bridge: Bridging Pretrained Foundation VLAs to VTLAs via Lightweight Residual Adaptation
- 作者 / 机构：Yansong Wu, Tuo Yang, Rongping Zhao, Lingyun Chen, Xiao Chen, Junnan Li, Fan Wu, Alois Knoll；慕尼黑工业大学、MBZUAI、上海大学
- 发表处：arXiv:2609.22606（2026-09）
- 链接：https://arxiv.org/abs/2609.22606 ；代码：未公开
- 核对深度：全文
- 一句话：不修改预训练 VLA 任何结构，在其外部挂载仅 0.98M 参数的触觉残差适配器，高频修正接触阶段动作，在 $\pi_0$、$\pi_{0.5}$ 与 **SmolVLA** 上均以 ≤50 条示教大幅突破“最后一英寸”瓶颈。
- 输入模态：RGB / 力-力矩（外力与外部关节力矩估计）/ 本体状态 / 语言
- 力信号的用法：高频实时反馈（慢频率预训练 VLA 出动作块，快频率 0.98M 残差适配器基于最新外力/关节力矩实时输出动作残差；非接触样本目标残差强制置零以保持自由空间轨迹）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：4 项真机接触丰富任务（含按压泵头、插头插入等典型“最后一英寸”接触敏感任务）
- 实验平台：真机 Franka Emika Panda + 双 RealSense D435i；横跨三大底座（$\pi_0$、$\pi_{0.5}$、**SmolVLA**）
- 解决的难点：量化并攻克 VLA 在接触任务中“几何几乎成功但最后一步力不达标”的 last-inch bottleneck，且无需修改大底座结构
- 留下的局限：对象非弱刚性薄壁结构，不显式建模构件形变；且证明“在 SmolVLA 上靠极轻量残差适配器就能获巨大收益”，给本 idea 改 SmolVLA 内部架构提出更高举证门槛
- 关键数字：4 项任务 × 3 种底座（含 SmolVLA）平均完成率从任务级 VLA 微调的 11.7% 跃升至 62.9%，条件完成率（克服最后一英寸瓶颈）平均提升 58.8 个百分点，仅需每任务 ≤50 条示教与 0.98M 参数适配器（Abstract、Sec. VI-B、Table IV）
- 与本 idea 的关系：直接竞争 / **必比强基线**（已在 SmolVLA 上验证）
- 核对人与日期：Gemini，2026-12-06

### ForceDelta-VLA（2026）

- 标题：ForceDelta-VLA: Distilling Force-Conditioned Action Corrections for Contact-Rich Manipulation
- 作者 / 机构：Ju Dong, Yu Fu, Jian Chen, Yimeng Liu, Haocheng Zhao, Lei Zhang, Kaixin Bai, Liding Zhang, Diwen Zheng, Alois Christian Knoll, Angela P. Schoellig, Jianwei Zhang；汉堡大学 TAMS、慕尼黑工业大学、中国科学技术大学
- 发表处：arXiv:2609.18242（2026-09）
- 链接：https://arxiv.org/abs/2609.18242 ；代码：未公开
- 核对深度：全文
- 一句话：利用冻结教师模型在“力条件模式”与“习得的无力模式”下的配对预测之差，从原有示教中自动蒸馏出显式的力修正目标与延迟修正目标，训练高速轻量学生修正器。
- 输入模态：RGB / 力-力矩（近期时间戳腕力估计历史）/ 本体状态 / 语言
- 力信号的用法：历史窗口（近期高频率 wrench 历史；严格区分“无力输入”与“物理零力”，用可学习 token + 低秩适配器构建 force-agnostic 模式，进而把冻结教师的力条件与无力模式之差作为力修正监督，训练异步快学生）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：5 项单臂 + 4 项双臂真机接触任务（含 USB 插入、接触摩擦移动、受限环境运动等）
- 实验平台：真机 7-DoF Franka Panda（单臂）+ X Square 双臂机器人 + RealSense D405 + 3Dconnexion SpaceMouse 遥操作
- 解决的难点：示教数据只记录最终动作，没有“参考动作 vs 力修正量”的分解标签；通过教师双模式反事实差分构造显式监督
- 留下的局限：仍面向刚体插装与表面摩擦任务，无弹性构件形变建模；未来工作提到需接入高精度六维 F/T 传感器
- 关键数字：9 项单/双臂真机任务（每任务 20 trials）平均成功率显著高于 ForceVLA 与直接执行 Stage-1 Temporal Teacher（Abstract、Table I）
- 与本 idea 的关系：直接竞争 / 可借用的技术（严格区分“无力占位 token”与“物理零力”对本 idea 的 D2 对照设计有直接启发）
- 核对人与日期：Gemini，2026-12-06

### CC-VLA / CR-VLA-Force（2026）

- 标题：CR-VLA-Force: Learning Control-aware Compliance VLA Model for Robust Contact-rich Robotic Manipulation
- 作者 / 机构：Zhaohong Mai, Chao Wang, Chao Zeng, Sitong Mao, Heng Zhang, Shunbo Zhou, Chenguang Yang；华为、华南理工大学、香港理工大学等
- 发表处：IEEE Robotics and Automation Letters (RA-L) 2026 录用（arXiv:2609.05832）
- 链接：https://arxiv.org/abs/2609.05832 ；代码：未公开
- 核对深度：全文
- 一句话：构建慢–快控制感知柔顺 VLA，用分块历史力序列编码器 + 多模态 MoE 输出期望位置与前馈力，配合高频 VLA 引导自适应柔顺控制器（VG-ACC）解决动作块延迟与过载问题。
- 输入模态：RGB / 力-力矩（历史 F/T 序列 + 实时力特征）/ 本体状态 / 语言
- 力信号的用法：历史窗口（将推理间隔内累积的历史力序列切分为连续 patch，用共享 MLP 编码加时间位置编码，经 Causal Observation Perceiver 与视觉语言特征送入多模态 MoE；动作块经 $SO(3)$ 球面插值送给高频自适应柔顺控制器）
- 是否有显式的形变或物体物理状态表征：无物体形变表征（显式输出前馈力 + 位置给柔顺控制器）
- 对象与任务：多类真机接触丰富与部分 OOD 接触任务
- 实验平台：真机机械臂 + 六维 F/T 传感器 + 对抗共享遥操作；底座为 $\pi_0$（PaliGemma + Flow Matching）
- 解决的难点：指出视觉与力在语义抽象度、信息密度、稀疏度与时间动态上高度异构，直接端到端融合会产生模态主导（modality dominance），且单帧观测违反非马尔可夫接触过程
- 留下的局限：未涉及弱刚性弹性构件及其显式形变表征与形变约束
- 关键数字：多项真机接触任务与部分 OOD 场景中在成功率与力-位跟踪精度上均显著优于纯视觉与已有力感知 VLA（Abstract、Sec. IV）
- 与本 idea 的关系：直接竞争（历史力序列 patch 编码 + $\pi_0$ 流匹配底座 + 自适应柔顺控制）
- 核对人与日期：Gemini，2026-12-06

### N0-VTLA（2026）

- 标题：$N_0$-VTLA: Scaling Vision-Tactile-Language-Action Model with Latent Tactile Tokens
- 作者 / 机构：NeoteAI Team & Fudan TEAI Team；NeoteAI、复旦大学
- 发表处：arXiv:2607.23782（2026-07）
- 链接：https://arxiv.org/abs/2607.23782 ；代码：https://github.com/neoteai/N0-VTLA
- 核对深度：全文
- 一句话：首个在大规模视触觉机器人数据集 NeoData 上预训练的 VTLA 底座模型，通过预测性潜触觉 token 瓶颈条件化流匹配动作专家，并提出离线优势强化学习 ALTER 持续改进部署策略。
- 输入模态：RGB / 触觉（触觉差分图像）/ 本体状态 / 语言
- 力信号的用法：触觉差分图像；在 PaliGemma 底座上引入预测未来触觉潜 token 的瓶颈通道（防止触觉信号在脱离接触时噪声主导或退化为前缀复制），再条件化流匹配动作专家
- 是否有显式的形变或物体物理状态表征：有预测性潜触觉 token（表征未来接触状态，非构件整体形变场）
- 对象与任务：9 项真机 NeoReal 接触任务 + 20 项仿真基准 + 3 项长时程真机任务（含可变形物体操作）
- 实验平台：仿真（20 任务套件）+ 真机 NeoReal 平台（9 任务 + 3 长时程任务）
- 解决的难点：规模化视触觉预训练缺失、触觉帧在非接触时近乎空白导致的模态退化、离线部署数据强化改进
- 留下的局限：聚焦光学触觉与通用日常/软物抓取操作，未针对弱刚性工程板梁装配的力学形变估计与形变约束
- 关键数字：赢得全部 9 项 NeoReal 真机任务，并在 20 项仿真基准上大幅领先最强基线（Abstract、Sec. 4）
- 与本 idea 的关系：直接竞争 / 可借用的技术（未来触觉潜 token 瓶颈设计）
- 核对人与日期：Gemini，2026-12-06

### FM-VLA（2026）

- 标题：FM-VLA: Force-based Memory for Vision-Language-Action Models in Contact-Rich Manipulation
- 作者 / 机构：Ruicheng Li, Qixiu Li, Ruichun Ma, Yu Deng 等（详见 arXiv:2607.18231）
- 发表处：arXiv:2607.18231（2026-07）
- 链接：https://arxiv.org/abs/2607.18231 ；代码：未公开
- 核对深度：全文
- 一句话：用预训练 Force-VAE 将整个回合的六维腕力长程历史压缩为 8 个潜记忆 token，辅以 1 秒短窗口关节状态历史送入 $\pi_0$ 动作专家，解决视觉变化极微小的非马尔可夫接触计数与进度追踪。
- 输入模态：RGB / 力-力矩（长程整回合 6 轴腕力历史）/ 本体状态（1 秒短窗口关节历史）/ 语言
- 力信号的用法：历史窗口（长程无界六维腕力历史经分位数归一化 + EMA 平滑 + 预训练 Force-VAE 压成 8 个潜 token，与 1 秒关节状态历史 token 一起作为条件 token 注入 $\pi_0$ 流匹配动作专家后缀；**对比了 Force-VAE / GRU / Q-Former 三种长程编码器**）
- 是否有显式的形变或物体物理状态表征：无物体形变场（Force-VAE 潜 token 表征接触事件历史记忆）
- 对象与任务：3 项需要长程记忆的双臂接触丰富任务（含按压按钮、擦拭碗内壁指定次数等视觉变化微小的非马尔可夫任务）
- 实验平台：真机双臂 7-DoF 平台 + 腕部 6 轴 F/T 传感器；底座为 $\pi_0$（RTX 4090 评估延迟）
- 解决的难点：**首次明确诊断出“力历史长度泄漏回合时间进度”的捷径学习陷阱**，并用前拼接随机长度（0–10 秒）低幅高斯噪声消除该捷径；同时发现仅靠力历史无短程本体状态历史会在接触前诱发重复动作
- 留下的局限：无弹性构件与显式形变估计；但其“力历史长度捷径”发现对本 idea 的力历史窗 $F_{t-k:t}$ 设计是重大防坑提醒
- 关键数字：3 项双臂任务（每任务 18 trials）平均成功率达 83.3%，8 个力记忆 token 达到峰值，且在 RTX 4090 上较视觉记忆基线 $\pi_0$-MEM 仅增加极小推理延迟（Abstract、Table 1、Table 2）
- 与本 idea 的关系：直接竞争 / 极关键技术参照（长程力历史 + 动作专家后缀注入 + 防长度捷径增强）
- 核对人与日期：Gemini，2026-12-06

### ResTacVLA（2026）

- 标题：Feeling the Unexpected: ResTacVLA for Contact-Rich Manipulation via Residual Tactile Representation
- 作者 / 机构：Pengwei Zhang, Bin Xie, Xinpan Meng, Xinyu Guo, Tiancai Wang, Ce Hao, Long Cheng, Fang Deng 等；中科院自动化所/国科大、中关村学院、Dexmal
- 发表处：IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS) 2026 录用（arXiv:2607.03387）
- 链接：https://arxiv.org/abs/2607.03387 ；代码：未公开（项目页 https://awilekong.github.io/ResTacVLA/ ）
- 核对深度：全文
- 一句话：受大脑预测编码启发，用跨模态预测器从腕部视觉预测“预期触觉”，仅将实测触觉与视觉预期之差（残差/惊奇度）离散化并经惊奇门控注入 VLA，消除视觉压制触觉的模态坍缩。
- 输入模态：RGB（含腕部视角）/ 触觉（视触觉图像）/ 本体状态 / 语言
- 力信号的用法：单帧/接触事件残差（跨模态预测器 CMP 由腕部视觉预测预期触觉潜向量，取实测与预期之残差经 VQ 离散化为潜接触基元，并由 Surprise-Aware Gate 按惊奇度自适应放大注入）
- 是否有显式的形变或物体物理状态表征：有离散“潜接触基元（Latent Contact Primitives）”，非构件形变场
- 对象与任务：5 项真机接触丰富任务（精密轴孔插入、拧灯泡、插头插入、擦表面等，分阶段评估对齐 A 与物理交互 I）
- 实验平台：真机机械臂 + 腕部相机 + 视触觉传感器；底座为 $\pi_0$ 族 VLA
- 解决的难点：直接针对视触觉 VLA 的“模态坍缩（Modality Collapse）”，证明提取与视觉正交的触觉信息增益远胜直接拼接 ResNet 触觉特征
- 留下的局限：未涉及弱刚性弹性构件及其全构件形变场建模
- 关键数字：5 项真机接触任务平均成功率 62.8%（最高单项 86.7%），显著超越纯视觉 VLA 基线（28.2%，+34.6 pp）与 Diffusion Policy（18.8%，+44.0 pp），也远高于朴素 ResNet 触觉融合（Abstract、Table I）
- 与本 idea 的关系：直接竞争 / 可借用的技术（预测编码残差过滤视觉冗余、定量验证触觉正交信息增益）
- 核对人与日期：Gemini，2026-12-06

### TACO（2026）

- 标题：TACO: TActile World Model as a Self-COrrector for Scalable Robot Policy Post-Training
- 作者 / 机构：Shengbang Liu, Yueru Jia, Yuyang Yan, Jiaming Liu, Xinran Zhang, Qiuxuan Feng, Yandong Guo, Shiji Zhou, Boxin Shi, Shanghang Zhang；北京大学、中山大学、北航、AI Robotics
- 发表处：arXiv:2607.02840（2026-07）
- 链接：https://arxiv.org/abs/2607.02840 ；代码：未公开（项目页 https://taco-wm.github.io/ ）
- 核对深度：全文
- 一句话：构建组合式视触觉世界模型（基于 Wan2.2-TI2V-5B），在真实失败临近状态想象局部视频+触觉纠偏片段并筛选回标，对冻结 VLM 主干的 VLA 做知识隔离式触觉后训练与 CFG-RL。
- 输入模态：RGB 视频 / 触觉（视触觉序列）/ 本体状态 / 语言
- 力信号的用法：时序序列（在世界模型中用时间 RoPE 对齐视频与力/触觉 token 联合去噪生成未来片段；策略端冻结 VLM，仅更新触觉编码器、适配层与动作专家）
- 是否有显式的形变或物体物理状态表征：隐式视触觉未来世界模型，无显式构件形变场
- 对象与任务：多类真机接触丰富操作任务（由真实 rollout 失败状态驱动自我纠偏）
- 实验平台：真机机械臂 + 视触觉传感器（在 DROID/AgiBot/RoboMIND 等预训练世界模型基础上微调）
- 解决的难点：纯视觉世界模型生成的纠偏轨迹往往视觉合理但物理接触不一致，引入视触觉联合生成过滤不可行纠偏
- 留下的局限：计算开销极大（5B 视频扩散世界模型），未面向弹性结构件力学形变装配
- 关键数字：在多项真机接触任务上显著优于示教微调与纯视觉世界模型后训练，消融验证想象纠偏数据与触觉可行性过滤的有效性（Abstract、Sec. IV）
- 与本 idea 的关系：背景 / 竞争路线（世界模型驱动触觉后训练）
- 核对人与日期：Gemini，2026-12-06

### PaCo-VLA（2026）

- 标题：PaCo-VLA: Passivity-Shielded Compliance Prior for Contact-Rich Vision-Language-Action Manipulation
- 作者 / 机构：Haofan Cao, Zhaoyang Li, Zhichao You；西南交通大学、利兹大学
- 发表处：arXiv:2606.00515（2026-06，v2 2026-09）
- 链接：https://arxiv.org/abs/2606.00515 ；代码：未公开
- 核对深度：全文
- 一句话：让 VLA 不直接输出底层位置指令，而是提出任务阶段与对角导纳柔顺调度先验，经与策略无关的无源性能量罐安全护盾投影后执行，并用配对语义反事实实验剥离 VLA 语义贡献与护盾贡献。
- 输入模态：RGB / 力-力矩（底层实时力矩监测与护盾）/ 语言
- 力信号的用法：底层高频力监测与能量罐无源性约束（VLA 低频输出语义绑定、阶段、恢复线索与对角导纳调度，底层护盾独立保证采样无源性与防过载）
- 是否有显式的形变或物体物理状态表征：无物体形变表征（显式输出接触阶段与材料条件化柔顺参数）
- 对象与任务：连接器插装与电动车充电枪真机插拔（及跨任务仿真）
- 实验平台：仿真（1584 组配对反事实条件）+ 真机连接器/EV 充电枪插入
- 解决的难点：解决低频 VLA 直接控机不安全的问题，并提出严格的“反事实归因评测”，防止高成功率其实是底层控制器或基准捷径的功劳
- 留下的局限：聚焦刚体插拔与充电枪，未处理被操作构件自身柔性形变
- 关键数字：1000 次对抗柔顺提议下完整无源性投影违约率为 0/1000（Table I）；1584 组配对反事实中实时语言+视觉条件成功率达 141/144（Table II）；真机 EV 充电枪插拔 17/30，远超基线 4/30（Sec. V-F）
- 与本 idea 的关系：可借用的技术（无源性柔顺护盾 + 严格的因果反事实归因评测）
- 核对人与日期：Gemini，2026-12-06

### TactileReflex（2026）

- 标题：TactileReflex: Noise-Statistics-Driven Vision-Tactile Reflex Control for Force-Sensitive Manipulation
- 作者 / 机构：Ziyan Feng, Yulong Fu, Zheng Li, Yuxin He, Jieji Ren, Yudong Zhong, Lujia Wang, Jinni Zhou, Qiang Nie；香港科技大学（广州）、上海交通大学
- 发表处：IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS) 2026（arXiv:2605.23568）
- 链接：https://arxiv.org/abs/2605.23568 ；代码：未公开（项目页 https://shayfeng.github.io/TactileReflex/ ）
- 核对深度：全文
- 一句话：通过 2 分钟静态噪声统计标定自动导出阈值，从双指视触觉图像提取剪切强度、接触强度与压力中心三个可解释物理代理量，以 12 Hz 三通道反射安全层即插即用保护易变形薄壁容器不滑落且不永久压扁。
- 输入模态：触觉（双指视触觉图像，提取剪切强度、接触强度与压力中心代理量）
- 力信号的用法：实时闭环反射控制（不依赖外部力校准或端到端黑盒训练，直接用噪声分位数阈值驱动力保护/防滑/失重减力三通道，可作底层透明安全层挂于高层 VLA 之下）
- 是否有显式的形变或物体物理状态表征：无构件全局形变场，但显式提取可解释接触代理量以施加透明防永久形变安全边界
- 对象与任务：极易变形透明薄壁容器（0.3–0.5 mm 壁厚一次性塑料杯动态倒水与跨材质抓持防压扁）
- 实验平台：真机机械臂 + 双视触觉传感器
- 解决的难点：指出端到端黑盒策略缺少可解释中间量而无法施加透明安全边界，以噪声统计驱动的可解释反射层在极窄力裕度下同时兼顾防滑与防压溃
- 留下的局限：面向局部夹持防压扁的 12 Hz 底层反射安全层，不具备高层装配运动规划或构件远端弯曲变形感知能力
- 关键数字：仅完整三通道反射控制能阻止不可逆容器变形（**5/5** 成功 vs 局部通道最多 **1/5**）；动态倒水任务中定力基线 **0/10** 全败，TactileReflex 跨两种水量达 **9/10** 成功（Abstract、Sec. V）
- 与本 idea 的关系：可借用的技术 / 强支撑论据（直接论述“端到端策略无显式可解释中间状态难以施加透明形变安全上界”）
- 核对人与日期：Gemini，2026-12-06

### ForceFlow（2026）

- 标题：ForceFlow: Learning to Feel and Act via Contact-Driven Flow Matching
- 作者 / 机构：Shuoheng Zhang, Yifu Yuan, Hongyao Tang, Yan Zheng 等（详见 arXiv:2605.11048）
- 发表处：arXiv:2605.11048（2026-05）
- 链接：https://arxiv.org/abs/2605.11048 ；代码：https://github.com/JokerESC/ForceFlow
- 核对深度：全文
- 一句话：提出视觉向力觉交接（V2F handover）的接触驱动流匹配策略，在 DiT 块内用非对称融合（本体+力历史作向量条件、视觉作序列条件）联合预测动作与主动接触力。
- 输入模态：RGB / 力-力矩（时序力历史）/ 本体状态
- 力信号的用法：历史窗口（本体状态 + 时序力历史作为向量条件注入 DiT 块，视觉作为序列条件，防止高维视觉淹没稀疏力信号；同时进行主动未来力预测监督）
- 是否有显式的形变或物体物理状态表征：无物体形变表征（有主动接触力预测）
- 对象与任务：刚体/工具接触操作（插装、盖章、擦拭等，严格对齐 ForceVLA 输入空间做架构公平对比）
- 实验平台：真机机械臂 + 腕部 F/T 传感器（20 trials/任务）
- 解决的难点：通过非对称 DiT 融合防止视觉淹没力历史，并在 RQ4 与 Appendix E 分别做“力历史 vs 主动预测力”消融及“接触期完全遮蔽视觉（w/o vis）”消融
- 留下的局限：无语言指令泛化，无弱刚性弹性构件与显式形变估计
- 关键数字：在多项任务上以更简洁流匹配架构超越 ForceVLA 等基线，报告力保真度 MAE（Table 2）、空间 OOD 泛化（Table 9）及接触阶段完全关闭视觉仍可保持高成功率的消融（Table 7）
- 与本 idea 的关系：直接竞争 / 可作 baseline（开源流匹配 + 力历史非对称融合架构）
- 核对人与日期：Gemini，2026-12-06

### FD-VLA（2026）

- 标题：FD-VLA: Force-Distilled Vision-Language-Action Model for Contact-Rich Manipulation
- 作者 / 机构：Ruiteng Zhao, Wenshuo Wang, Yicheng Ma, Xiaocong Li 等
- 发表处：2026 IEEE International Conference on Robotics and Automation (ICRA 2026)
- 链接：https://doi.org/10.1109/icra57385.2026.11695889 ；代码：未核实
- 核对深度：仅摘要（IEEE 付费墙，经 OpenAlex/Crossref 与 `2609.18242` / `2609.19976` 正文引用交叉核实）
- 一句话：通过跨模态力蒸馏将训练期的力感知表征迁移进 VLA 模型，使其在接触丰富操作中具备力感知能力而减轻对推理期力传感器的依赖。
- 输入模态：RGB / 力-力矩（训练期特权蒸馏）/ 本体状态 / 语言（推理期无力传感版本）
- 力信号的用法：跨模态特征蒸馏（训练期利用力表征监督视觉–语言策略，细节受限于付费墙未核实全文）
- 是否有显式的形变或物体物理状态表征：未核实
- 对象与任务：接触丰富操作（具体对象与任务未核实）
- 实验平台：未核实
- 解决的难点：探索在 ICRA 顶会层面对 VLA 做力模态知识蒸馏，降低部署端硬件门槛
- 留下的局限：去除推理期实时力闭环后，对外观相同但刚度/接触约束变化的弹性构件存在本质可观性瓶颈（类似 ZeroTouch 局限）
- 关键数字：未核实（受限于 IEEE 全文访问权限）
- 与本 idea 的关系：背景 / 相邻技术（力蒸馏对照）
- 核对人与日期：Gemini，2026-12-06

### HapticVLA（2026）

- 标题：HapticVLA: Contact-Rich Manipulation via Vision-Language-Action Model without Inference-Time Tactile Sensing
- 作者 / 机构：Konstantin Gubernatorov, Mikhail Sannikov, Ilya Mikhalchuk, Egor Kuznetsov 等
- 发表处：arXiv:2603.15257（2026-03，v2 2026-08）
- 链接：https://arxiv.org/abs/2603.15257 ；代码：未公开（基于 https://github.com/huggingface/lerobot ）
- 核对深度：全文
- 一句话：基于 **SmolVLA-450M**，先以离线触觉安全奖励加权流匹配（SA-RWFM）训练含双触觉编码器的教师模型，再通过离线动作蒸馏（TD）迁移到部署期无需触觉传感器的原版 SmolVLA 学生模型。
- 输入模态：RGB / 触觉（教师模型输入触觉图，学生模型仅 RGB + 本体状态）/ 本体状态 / 语言
- 力信号的用法：单帧触觉图经双触觉编码器提取嵌入与本体状态拼接给教师模型，同时从触觉图离线计算平均力代理、峰值压力、压力集中度构成安全奖励加权 Flow Matching 损失；部署期蒸馏进无触觉学生
- 是否有显式的形变或物体物理状态表征：无构件形变表征（仅离线提取触觉接触统计量作奖励）
- 对象与任务：脆弱/轻度易变形物品抓取与接触操作（3 项真机任务，含华夫饼、鸡蛋等极脆弱物体）
- 实验平台：真机机械臂 + 指尖视触觉传感器；底座为 **SmolVLA-450M（LeRobot）**
- 解决的难点：**直接给出了 SmolVLA（LeRobot）在接触敏感任务上的改造与流匹配奖励加权微调先例**，并对比了“部署保留触觉 vs 蒸馏去触觉”的 4 组消融
- 留下的局限：无力历史窗口，且学生模型在推理期彻底抛弃实时力觉，无法处理外观几乎不变但受载形变不同的薄板/梁装配
- 关键数字：3 项真机接触丰富任务（20 trials/任务）平均成功率 86.7%，显著超越原版 SmolVLA、X-VLA 与 VLA-0（Abstract、Sec. IV-C、Fig. 5）
- 与本 idea 的关系：直接竞争 / **SmolVLA 接触任务改造直接先例**
- 核对人与日期：Gemini，2026-12-06

### ForceVLA2（2026）

- 标题：ForceVLA2: Unleashing Hybrid Force-Position Control with Force Awareness for Contact-Rich Manipulation
- 作者 / 机构：Yang Li, Zhaxizhuoma, Hongru Jiang, Junjie Xia, Hongquan Zhang, Jinda Du, Yunsong Zhou, Jia Zeng, Ce Hao, Jieji Ren, Qiaojun Yu, Cewu Lu, Yu Qiao, Jiangmiao Pang；上海人工智能实验室、同济大学、上海交通大学、新加坡国立大学等
- 发表处：IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2026 录用（arXiv:2603.15169）
- 链接：https://arxiv.org/abs/2603.15169 ；代码：未公开
- 核对深度：全文
- 一句话：ForceVLA 升级版，用“力提示（Force Prompt）”在 VLM 层构建长时程力感知任务概念，用跨尺度 MoE（Cross-Scale MoE）在动作专家层融合实时 6D 腕力，首次端到端输出混合力–位控制指令。
- 输入模态：RGB / 力-力矩（6D 腕力）/ 本体状态（EE 6D pose）/ 语言
- 力信号的用法：单帧 6D 腕力经线性映射为力 token；一路与 EE 位姿拼合后通过交叉注意力吸收 VLM 语义，另一路旁路直连 Cross-Scale MoE 形成短程快速反应通路；输出从纯位姿升级为混合力–位控制目标
- 是否有显式的形变或物体物理状态表征：无（附录 A 做了经典控论可观性/可控性分析证明纯位控缺陷，但未建构件形变模型）
- 对象与任务：刚体/半刚体接触丰富操作（ForceVLA2-Dataset 5 项任务：Press bottle, Clean vase, Clean board, Retrieve plate, Assemble gears）
- 实验平台：真机机械臂 + 6D F/T 传感器；底座为 $\pi_0$ / $\pi_{0.5}$ 系列
- 解决的难点：攻克 ForceVLA（纯位置输出）在硬接触时机械臂过载、齿轮卡滞问题，从输入融合推进到输出混合力–位闭环
- 留下的局限：仍为单帧力（无时序力历史），全部 5 项任务均不含弱刚性弹性构件，无显式形变表征与形变约束
- 关键数字：5 项任务（每任务 20 trials）平均成功率 **66.0%**，显著超过 ForceVLA（35.0%）、$\pi_{0.5}$（31.0%）、$\pi_0$（18.0%）、$\pi_0$ w/ F（17.0%）和 ACP（16.0%），在齿轮装配（Assemble gears）上达 70.0%，领先次优模型 50 个百分点（Table 1）；Table 2 逐步消融证实 Cross-Scale MoE 贡献最大，Table 3 消融验证力/视觉双模态组合价值
- 与本 idea 的关系：直接竞争 / **必比强基线**（2026 CVPR 顶会标杆）
- 核对人与日期：Gemini，2026-12-06

### TacVLA（2026）

- 标题：TacVLA: Contact-Aware Tactile Fusion for Robust Vision-Language-Action Manipulation
- 作者 / 机构：Kaidi Zhang, Heng Zhang, Zhengtong Xu, Zhiyuan Zhang, Yu She 等；普渡大学、意大利理工学院（IIT）
- 发表处：arXiv:2603.12665（2026-03，v4 2026-09）
- 链接：https://arxiv.org/abs/2603.12665 ；代码：未公开
- 核对深度：全文
- 一句话：在 $\pi_{0.5}$ 底座上提出接触感知门控（contact-aware gating），仅在检测到接触时激活触觉 token 参与 Transformer 跨模态注意力，在非接触阶段置零以屏蔽传感器漂移与噪声干扰。
- 输入模态：RGB / 触觉（视触觉）/ 本体状态 / 语言
- 力信号的用法：单帧/当前接触态门控激活；检测接触时将触觉 token 与视觉/语言 token 在 Transformer 内联合交互，未接触时置零并屏蔽注意力计算，避免位置编码偏置与预接触漂移干扰
- 是否有显式的形变或物体物理状态表征：无（仅有二值/连续接触门控）
- 对象与任务：受限锁止拆卸（4 项 constraint-locked disassembly 任务）与盒内盲抓（in-box picking）+ 遮挡相机/人为扰动鲁棒性测试
- 实验平台：真机机械臂 + 视触觉传感器；底座为 $\pi_{0.5}$
- 解决的难点：避免非接触阶段将大量触觉像素 token 直接拼接进 VLA 带来的噪声干扰与算力浪费
- 留下的局限：无时序力历史编码，对象为刚体约束件/盒内物体，无构件形变估计；仅短时程接触任务（Sec. V 局限）
- 关键数字：4 项拆卸任务平均成功率 **83.75%**（微调 $\pi_{0.5}$ 基线 63.75%，+20 pp；DP 48.75%；3D DP 31.25%，Table II）；盒内盲抓从 $\pi_{0.5}$ 的 10% 跃升至 70%（+60 pp）；遮挡相机扰动下达成 2.1× 成功率（Fig. 6、Table III 消融门控有效性）
- 与本 idea 的关系：直接竞争 / 可借用的技术（接触门控屏蔽非接触噪声）
- 核对人与日期：Gemini，2026-12-06

### CRAFT（2026）

- 标题：CRAFT: Adapting VLA Models to Contact-rich Manipulation via Force-aware Curriculum Fine-tuning
- 作者 / 机构：Yike Zhang, Yaonan Wang, Xinxin Sun, Kaizhen Huang, Zhiyuan Xu, Junjie Ji, Zhengping Che, Jian Tang；湖南大学、北京人形机器人创新中心
- 发表处：arXiv:2602.12532（2026-02）
- 链接：https://arxiv.org/abs/2602.12532 ；代码：未公开
- 核对深度：全文
- 一句话：针对高熵视觉/语言模态压制低熵关节力矩的问题，在视觉–语言编码器后加入变分信息瓶颈（VIB），按课程调度先压缩视觉/语言逼迫 VLA 依赖力矩，再逐步放松恢复全模态融合。
- 输入模态：多视角 RGB / 关节力矩 / 本体状态 / 语言
- 力信号的用法：同步关节力矩输入（经阻抗控制底层执行）；核心是训练期对 VLM 输出加 KL 正则化 VIB 信息瓶颈并按课程权重逐步退火，强制模型在微调初期关注力模态
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：精密插装、滚压可变形物体、连续表面擦拭等真机接触任务
- 实验平台：真机同构主从力反馈遥操作机械臂（阻抗控制 + 关节力矩）
- 解决的难点：把 FACTR 的“像素模糊课程”升级为模型无关的特征空间 VIB 信息瓶颈课程，直接用于 VLA 微调以对抗模态失衡
- 留下的局限：未显式建模物体形变状态，未做弹性结构件接触装配与形变约束评估
- 关键数字：相比无课程微调与纯视觉 VLA 显著提升接触任务成功率与泛化性（Sec. IV-B/IV-D）
- 与本 idea 的关系：直接竞争 / 可借用的技术（VIB 力感知课程微调防模态忽略）
- 核对人与日期：Gemini，2026-12-06

### TaF-VLA（2026）

- 标题：TaF-VLA: Tactile-Force Alignment in Vision-Language-Action Models for Force-aware Manipulation
- 作者 / 机构：Yuzhe Huang, Pei Lin, Wanlin Li, Daohan Li 等；北京航空航天大学、上海科技大学、北京通用人工智能研究院（BIGAI）、香港大学
- 发表处：arXiv:2601.20321（2026-01）
- 链接：https://arxiv.org/abs/2601.20321 ；代码：未公开（项目页 https://peilin-666.github.io/projects/TaF-VLA/ ）
- 核对深度：全文
- 一句话：提出从“触觉–视觉对齐”转向“触觉–力对齐”，构建 1000 万帧同步视触觉–六维力–矩阵力图数据集（TaF-Dataset），用历史聚合 TaF-Adapter 提取力对齐离散潜表征并交错注入 VLA。
- 输入模态：RGB / 触觉（视触觉序列）/ 预训练阶段用 6 轴 F/T 与矩阵压力图对齐 / 语言（含力感知描述）
- 力信号的用法：历史窗口（论文明确发现“从触觉图像到接触力的映射是历史依赖的，单帧静态图无法表达动态交互力”，因此 TaF-Adapter 聚合历史触觉帧并输出离散力对齐 token，交错插入 VLA 语言–动作流）
- 是否有显式的形变或物体物理状态表征：有离散力对齐触觉潜表征（面向传感器与局部接触动态，非构件整体形变场）
- 对象与任务：7 项真机力关键日常操作（含工具使用、镊子夹砝码、可变形物体操作等）
- 实验平台：自研自动化采集设备 TaF-Device + 真机机械臂 + 视触觉传感器
- 解决的难点：**实证指出触觉→力的动态映射具有强历史依赖性**，避免直接把视触觉当视觉纹理导致语义错配与跨传感器漂移
- 留下的局限：虽提及日常可变形物体操作，但对象非工程薄壁/板梁结构件，未构建物体级形变场或形变约束验证；主要失败模式集中在接触前的自由空间定位误差（Sec. VI-B）
- 关键数字：构建超 10M 帧同步多模态 TaF-Dataset（自动化每小时 >100K 帧）；在 7 项力关键真机任务上显著超越触觉–视觉对齐与纯视觉 VLA 基线（Abstract、Sec. IV/V）
- 与本 idea 的关系：直接竞争（明确验证了力/触觉的历史依赖性）
- 核对人与日期：Gemini，2026-12-06

### TA-VLA（2025）

- 标题：TA-VLA: Elucidating the Design Space of Torque-aware Vision-Language-Action Models
- 作者 / 机构：Zongzheng Zhang, Haobo Xu, Zhuo Yang, Chenghao Yue 等（详见 arXiv:2509.07962）
- 发表处：Conference on Robot Learning (CoRL) 2025（arXiv:2509.07962；PMLR v305）
- 链接：https://arxiv.org/abs/2509.07962 ；代码：未核实（项目页见论文）
- 核对深度：全文
- 一句话：系统剖析力矩感知 VLA 的设计空间，对比力矩嵌入位置、历史聚合架构与预测辅助目标，发现将整段力矩历史用简单 MLP 压缩成**单个 token 注入动作解码器（Decoder）**效果最好，并给出随机噪声干扰对照实验。
- 输入模态：RGB / 关节力矩（含历史窗口）/ 本体状态 / 语言
- 力信号的用法：历史窗口（系统比较不同接入位置与聚合器：Table 1/3/10 表明在有限微调数据下，用轻量 MLP 将整段力矩历史压缩为单个 token 注入 Decoder/Action Expert 优于注入 Encoder，也优于 RNN/Attention 聚合器，且辅助监督期望力矩预测进一步提效）
- 是否有显式的形变或物体物理状态表征：无物体形变表征（有期望力矩辅助监督）
- 对象与任务：5 项接触丰富任务 + 5 项常规操作任务（每任务 20 trials，含按按钮、插装等；跨 $\pi_0$/RDT 架构验证）
- 实验平台：真机机械臂（关节力矩）+ 跨模型验证（PaliGemma VLA、RDT、ACT）
- 解决的难点：**直接回答了“力历史该怎么进 VLA”以及“加噪声/破坏 token 会怎样”的设计空间问题**
- 留下的局限：仅验证刚体/常规接触任务，不涉及弹性薄壁构件形变；且其“单 token + 简单 MLP 注入 Decoder 最优”结论直接对本 idea 的复杂 TCN/Transformer 力历史编码器提出挑战
- 关键数字：Table 2 & Table 4 专门测试给 Encoder/Decoder 注入随机噪声力 token 的破坏效应（类似 D2 安慰剂对照的先例）；Table 3 验证单 token 注入 Decoder 最优；Table 5（5 接触任务 + 5 常规任务 × 20 trials）与 Table 6（RDT 跨底座）均全面领先纯视觉基线；Sec. A.10 证明有限微调数据下 MLP 聚合力历史胜过 RNN 与 Attention
- 与本 idea 的关系：直接竞争 / **最关键架构设计参照与 Q6/Q8 直接先例**
- 核对人与日期：Gemini，2026-12-06

### OmniVTLA（2025）

- 标题：OmniVTLA: Vision-Tactile-Language-Action Models with Semantic-Aligned Tactile Sensing
- 作者 / 机构：Zhengxue Cheng, Yiqian Zhang, Anni Tang, Keyu Wang, Wenkang Zhang, Haoyu Li, Hengdi Zhan 等；上海交通大学、帕西尼感知科技（Paxini Tech）
- 发表处：IEEE Robotics and Automation Letters (RA-L) 录用（arXiv:2508.08706，2025-08，v3 2026-06）
- 链接：https://arxiv.org/abs/2508.08706 ；代码：未公开（项目页 https://readerek.github.io/Objtac.github.io/ ；数据集 https://omnisharingdb.paxini.com/ ）
- 核对深度：全文
- 一句话：提出双路径触觉编码器（预训练 ViT + 对比学习语义对齐 SA-ViT）和 13.5 万三模态数据集 ObjTac，将触觉嵌入对齐到 CLIP/SigLIP 视觉–语言空间后再接入 VLA。
- 输入模态：RGB / 触觉（高分辨率视触觉）/ 本体状态 / 语言
- 力信号的用法：单帧触觉图像经双路径 ViT（原生 ViT + 语义对齐 SA-ViT）编码为触觉 token 与视觉/语言联合输入 VLA（底座基于 $\pi_0$）
- 是否有显式的形变或物体物理状态表征：无（对齐材质/硬度/纹理语义，无几何形变场）
- 对象与任务：刚体及软物抓放（Pick-and-place，含 4.3 节“泛化到软物体”）与轴孔插装（Peg-insertion）
- 实验平台：真机二指夹爪与四指灵巧手 + 视触觉传感器
- 解决的难点：现有 VTLA 把触觉当低级像素信号，未与 VLM 潜空间语义对齐；在参数量严格匹配下验证了语义对齐双编码器增益
- 留下的局限：无时序力历史；软物实验仅做抓取抓放（检验不压坏/泛化），未做弱刚性构件接触装配与形变估计；未做 D2 式均值安慰剂对照
- 关键数字：ObjTac 包含 56 种物体、10 大类、135K 三模态样本；真机抓放与轴孔插装较典型 VLA 底座提升 >20% 成功率，并缩短耗时与提升夹爪轨迹平滑度（Abstract、Table 3/4/5）
- 与本 idea 的关系：直接竞争（定向问题 3 核查对象）
- 核对人与日期：Gemini，2026-12-06

### VLA-Touch（2025）

- 标题：VLA-Touch: Enhancing Vision-Language-Action Models with Dual-Level Tactile Feedback
- 作者 / 机构：Jianxin Bi, Kevin Yuchen Ma, Ce Hao, Mike Zheng Shou, Harold Soh；新加坡国立大学
- 发表处：arXiv:2507.17294（2025-07）
- 链接：https://arxiv.org/abs/2507.17294 ；代码：论文摘要声明开源（URL 见论文页外链，未在正文中直接列出明文仓库名）
- 核对深度：全文
- 一句话：无需微调冻结 VLA 底座（如 RDT），在高层用触觉–语言模型（Octopi）把触觉序列转成文本供 VLM 规划，在底层用扩散/插值控制器（8 Hz）结合触觉合力实时修正 VLA 动作。
- 输入模态：RGB / 触觉（视触觉 7×9 标记点位移聚合合力与幅值）/ 本体状态 / 语言
- 力信号的用法：高层把触觉序列转语言描述输入 VLM 规划器；底层用聚合触觉力向量和幅值条件化扩散插值控制器修正 RDT 输出的动作序列
- 是否有显式的形变或物体物理状态表征：高层有语言化的硬度/粗糙度触觉描述，无物体几何形变场
- 对象与任务：视觉模糊材质/硬度辨别（如芒果成熟度）、抓纸杯、擦除白板墨迹
- 实验平台：真机机械臂 + 视触觉传感器；底座为冻结 RDT（8 Hz 插值控制器）
- 解决的难点：证明仅靠场景图 GPT-4o 无法判断硬度/粗糙度（接近随机猜测），而结构化语言触觉反馈+底层触觉控制器可在不微调 VLA 的前提下兼顾规划与控制
- 留下的局限：底层控制器仅 8 Hz（Sec. 6 局限），对象为刚体/果蔬/纸杯抓擦，非薄壁构件装配，无构件形变估计
- 关键数字：GPT-4o 在纯视觉下无法判定硬度/粗糙度，接入触觉后表面粗糙度识别达 100%（Fig. 3C）；杯子抓放与擦拭任务中插值触觉控制器显著优于冻结 RDT 与 LSTM 残差基线（Table 1）
- 与本 idea 的关系：背景 / 可借用的双层触觉解耦思路
- 核对人与日期：Gemini，2026-12-06

### Tactile-VLA（2025）

- 标题：Tactile-VLA: Unlocking Vision-Language-Action Model's Physical Knowledge for Tactile Generalization
- 作者 / 机构：Jialei Huang, Shuo Wang, Fanqi Lin, Yihang Hu, Chuan Wen, Yang Gao；清华大学、电子科技大学、上海交通大学
- 发表处：arXiv:2507.09160（2025-07）
- 链接：https://arxiv.org/abs/2507.09160 ；代码：未公开
- 核对深度：全文
- 一句话：基于 $\pi_0$ 在前缀 token 级深度融合视觉、语言、本体与触觉，让动作专家联合输出目标位置与目标力交由混合力–位控制器执行，激活预训练 VLM 的隐式物理常识（如理解“轻柔/用力”副词和不同脆弱物的恰当握力）。
- 输入模态：RGB / 触觉（力传感器/触觉）/ 本体状态 / 语言
- 力信号的用法：单帧触觉嵌入以 token 级拼接进入 VLM 非因果前缀，与视觉/语言自由交互；动作专家联合输出目标位姿与目标力，底层位置主导混合控制器在力误差超阈值时做位置修正；Tactile-VLA-CoT 变体支持基于失败推理加大施力
- 是否有显式的形变或物体物理状态表征：无（Table 3 虽以“不造成物体形变”作为易碎物抓取成功判据，但模型内部没有显式形变表征或形变监督）
- 对象与任务：USB/充电器插拔、按力副词调节插入力、12 种硬/软/脆弱物体（含火龙果、瓜、蓝莓、纸盒等 ID/OOD 物体）无形变抓取
- 实验平台：真机机械臂 + 力/触觉传感；底座为 $\pi_0$
- 解决的难点：用极少示教激活 VLM 隐含的物理常识与零样本力副词外推（从训练词“softly 0.51N / hard 2.57N”外推到未见词“harder 2.94N”及跨任务 9.13N）
- 留下的局限：非时序力历史，不建模柔性构件受力后的弹性形变状态，且未涉及弱刚性薄壁装配（定向问题 3 核查对象）
- 关键数字：力副词控制中“softly” 0.51 N、“hard” 2.57 N、未见词“harder”外推至 2.94 N（Table 2）；易碎物无形变抓取（Table 3，每物体 10 trials）中 $\pi_0$-base 在 OOD 蓝莓/纸盒上均为 0%，Tactile-VLA 在各组 ID/OOD 物体上取得 80%–100% 高成功率
- 与本 idea 的关系：直接竞争（定向问题 3 核查对象）
- 核对人与日期：Gemini，2026-12-06

---

## 二、2024–2025 上半年奠基与核心力 / 触觉 VLA 与模仿学习代表作（含系列后续）

### FA-RDP（2026）

- 标题：FA-RDP: A Frequency-Adaptive Reactive Diffusion Policy for Contact-Rich Manipulation
- 作者 / 机构：Lifeng Zhuo, Wendi Chen, Han Xue, Shirun Tang, Jun Lv, Cewu Lu, Chuan Wen；上海交通大学、上海创智学院、Noematrix
- 发表处：arXiv:2607.28596（2026-07）
- 链接：https://arxiv.org/abs/2607.28596 ；代码：项目页 https://fa-rdp.github.io
- 核对深度：全文
- 一句话：RDP 的升级版，用单个共享多频视觉–力 Transformer 配合习得的多模态指示器，在接触前自动切换低频多步扩散保留路径多样性，接触后自动切换高频一步流形一致性蒸馏（MCD）快速响应腕力。
- 输入模态：RGB / 力-力矩（实测 6D wrench）/ 本体状态
- 力信号的用法：高频实时腕力反馈；由单一多频视觉–力 Transformer 联合预测低频与高频动作块，消除 RDP 慢–快分离带来的信息损失
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：3 项接触丰富操作任务（未涉及弱刚性工程板梁装配）
- 实验平台：真机机械臂 + 腕力传感器
- 解决的难点：化解接触前“需要多模态路径多样性（低频多步）”与接触后“需要快速力闭环响应（高频单步）”的根本矛盾
- 留下的局限：单任务非语言模仿策略（非 VLA），无物体形变估计与形变约束
- 关键数字：3 项接触丰富任务上取得最高平均成功率并保持接触前多模态轨迹多样性（Abstract、Sec. I）
- 与本 idea 的关系：可作 baseline / 可借用的技术（接触前后自适应控制频率）
- 核对人与日期：Gemini，2026-12-06

### FACTR 2（2026）

- 标题：FACTR 2: Learning External Force Sensing for Commodity Robot Arms Improves Policy Learning
- 作者 / 机构：Steven Oh, Jason Jingzhou Liu, Tony Tao, Philip Han, Kenneth Shaw, Satoshi Funabashi, Ruslan Salakhutdinov, Deepak Pathak；卡内基梅隆大学（CMU）、早稻田大学
- 发表处：arXiv:2606.12406（2026-06，v2 2026-08）
- 链接：https://arxiv.org/abs/2606.12406 ；代码：项目页 https://jasonjzliu.com/factr2
- 核对深度：全文
- 一句话：用 10 分钟自由空间运动数据训练 LSTM 外部关节力矩估计器（NEXT），使无力传感器的廉价臂也能感知外力，并用外力分割并重采样接触前/接触段数据（FIRST）大幅提升模仿学习。
- 输入模态：RGB / 估计外部关节力矩（由本体位置/速度/电流历史通过 LSTM 估计）/ 本体状态
- 力信号的用法：历史窗口（NEXT 用 LSTM 处理本体关节位置/速度历史预测自由空间力矩，与实测电机力矩作差得到外力估计，捕获滞回与摩擦记忆）；策略端 FIRST 用外力识别接触前与接触段做数据重采样
- 是否有显式的形变或物体物理状态表征：无（显式估计机器人自身外部关节力矩，而非物体形变）
- 对象与任务：5 项长时程接触丰富任务（含插装、紧固、可变形物操作等）
- 实验平台：真机低成本商品臂（AgileX Piper, YAM, Nero）+ Franka 误差标定对比
- 解决的难点：证明无需昂贵 F/T 传感器即可在低成本臂上获高质外力估计，并发现策略失败高度集中在接触前短暂对准期与接触交互期
- 留下的局限：无语言条件 VLA 评测，不建模弹性构件形变；且绝对力矩标度依赖电机力矩常数 $K_t$（局限节提及）
- 关键数字：仅 10 分钟自由运动数据 + 1 分钟训练即获优于扰动观测器与 FILIC 的外力估计精度；5 项长时程任务上 FIRST 较既有力量策略平均任务进度提升 >17%（Abstract、Sec. 7）
- 与本 idea 的关系：可借用的技术（低成本臂无传感器外力估计 + 接触段数据重采样）
- 核对人与日期：Gemini，2026-12-06

### Feel the Force / FTF（2025）

- 标题：Feel the Force: Contact-Driven Learning from Humans
- 作者 / 机构：Ademi Adeniji, Zhuoran Chen, Vincent Liu, Venkatesh Pattabiraman, Raunaq Bhirangi, Siddhant Haldar, Pieter Abbeel, Lerrel Pinto；纽约大学、UC Berkeley
- 发表处：arXiv:2506.01944（2025-06）
- 链接：https://arxiv.org/abs/2506.01944 ；代码：项目页 https://feel-the-force-ftf.github.io
- 核对深度：全文
- 一句话：用低成本触觉手套直接采集人类手部操作与接触力，基于共享关键点表征训练同时预测位姿与目标力的闭环策略，零样本迁移至 Franka 机械臂由外环 PD 力控跟踪。
- 输入模态：RGB（经 DIFT 传播的物体/手部 3D 关键点）/ 触觉力标量 / 夹爪二值态
- 力信号的用法：单帧连续标量力重复 3 维拼入点轨迹 Transformer 输入，并作为动作空间目标力显式预测，部署时用外环 PD 控制器调节夹爪闭合以追踪预测力
- 是否有显式的形变或物体物理状态表征：无（以物体稀疏关键点追踪代替形变场）
- 对象与任务：5 项力敏感操作任务（如轻放鸡蛋、分杯子等，含部署期对抗外力扰动测试）
- 实验平台：真机 Franka Panda + 指尖触觉传感器（训练数据来自人类触觉手套，零机器人示教）
- 解决的难点：明确指出“把力仅作被动输入（passive input）效果不如主动预测目标力并由底层控制器跟踪（active force prediction & reproduction）”
- 留下的局限：仅控制夹爪 1D 握力标量、依赖单帧人工标注关键点与首帧手-爪对齐假设，无法处理薄板/梁多维受力形变装配
- 关键数字：5 项力敏感任务零样本迁移平均成功率 **77%**，显著优于机器人遥操作基线与被动输入基线；对抗扰动下仍达 **67%**（Abstract、Sec. 1、Table 1）
- 与本 idea 的关系：背景 / 关键观点支撑（“被动输入力”不如“主动输出力/控制约束”）
- 核对人与日期：Gemini，2026-12-06

### ForceVLA（2025）

- 标题：ForceVLA: Enhancing VLA Models with a Force-aware MoE for Contact-rich Manipulation
- 作者 / 机构：Jiawen Yu, Hairuo Liu, Qiaojun Yu, Jieji Ren, Ce Hao, Haitong Ding, Guangyu Huang, Guofan Huang, Yan Song, Panpan Cai, Wenqiang Zhang, Cewu Lu；上海交通大学、上海人工智能实验室、新加坡国立大学、复旦大学等
- 发表处：Advances in Neural Information Processing Systems (NeurIPS) 2025（arXiv:2505.22159）
- 链接：https://arxiv.org/abs/2505.22159 ；代码：https://github.com/ft-robotic/ForceVLA
- 核对深度：全文
- 一句话：首个将 6 轴腕部外力作为一等模态通过后融合力感知混合专家（FVLMoE）接入 $\pi_0$ 流匹配 VLA 的代表作，并开源 ForceVLA-Data 与代码。
- 输入模态：多视角 RGB（固定第三人称 D435 + 腕部 D415）/ 力-力矩（6 轴外部 F/T）/ 本体状态（TCP 位姿+夹爪宽度）/ 语言
- 力信号的用法：**单帧 6 轴力矩**经线性投影为 1 个力 token，在预训练 PaliGemma VLM 编码之后拼接到视觉–语言上下文序列末尾，经自注意力层后由稀疏 Top-1 MoE（FVLMoE）动态路由融合，再条件化 $\pi_0$ 的 Flow Matching 动作头（**未用历史窗口**）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：刚体及日常蔬果表面接触（5 项任务：按压瓶泵 Bottle Pumping、插插头 Plug Insertion、插 U 盘 USB Drive Insertion、擦白板 Whiteboard Wiping、削黄瓜 Cucumber Peeling；**无任何弱刚性弹性结构构件**）
- 实验平台：真机 Flexiv Rizon 7-DoF + 大寰自适应夹爪 + 双 RealSense 相机 + Quest 3 VR 遥操作（244 条轨迹，约 50 条/任务；1–2 张 RTX 4090 微调 9–12 小时）
- 解决的难点：证明在 VLM 之前注入（early fusion）会严重破坏预训练视觉–语言分布（MoE before VLM 直接 0%），而在 VLM 之后用 FVLMoE 融合可充分利用六维外力
- 留下的局限：1) 仅用单帧力无时序历史；2) 仍输出纯位姿动作块（后续被 ForceVLA2 改进）；3) 全是刚体/蔬果任务，完全无弹性薄板/梁与显式形变估计；4) 未做 D2 均值力安慰剂对照（定向问题 2 核心证据）
- 关键数字：5 项任务平均成功率 **60.5%**（单项最高 80%），较无力 $\pi_0$-base（37.3%）提升 **+23.2 个百分点**，较朴素拼力 $\pi_0$-base w/ F（40.2%）高 20.3 个百分点（Sec. 5.2、Fig. 5）；**重要负面发现**：直接给 $\pi_0$-fast 拼入原始力反而使成功率从 **31.0% 骤降至 14.2%**（Sec. 5.2）；Table 3 架构消融：baseline 45%、linear before VLM 55%、MoE before VLM **0%**、concat after VLM 60%、ForceVLA **80%**
- 与本 idea 的关系：直接竞争 / **必比第一基线**（定向问题 2 专项对象）
- 核对人与日期：Gemini，2026-12-06

### VTLA（2025）

- 标题：VTLA: Vision-Tactile-Language-Action Model with Preference Learning for Insertion Manipulation
- 作者 / 机构：Chaofan Zhang, Peng Hao, Xiaoge Cao, Xiaoshuai Hao, Shaowei Cui, Shuo Wang；中科院自动化所、三星中国研究院（SRC-B）、北京智源研究院
- 发表处：arXiv:2505.09577（2025-05）
- 链接：https://arxiv.org/abs/2505.09577 ；代码：未公开
- 核对深度：全文
- 一句话：在 TLA 基础上补齐腕部视觉，提出视觉引导时序增强 token（VGTE）将左右指尖触觉序列拼成网格与视觉融合，并用直接偏好优化（DPO）弥补离散 token 交叉熵与连续动作回归之间的鸿沟。
- 输入模态：RGB（腕部相机）/ 触觉（左右指尖触觉图像序列网格）/ 语言
- 力信号的用法：短历史序列（单次试探接触产生的左右触觉图像序列按空间网格拼接，配合 VGTE 机制在分词前增强视觉引导与时序融合，送入 Qwen-VL 族 VLM 以 Next Token Prediction + DPO 偏好学习输出动作）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：刚体精密轴孔插装（5 种形状插销，间隙 0.6–2.0 mm，含未见形状 OOD 与真机零样本 Sim2Real 插装）
- 实验平台：仿真数据 28,000 条（带域随机化）+ 真机轴孔插装
- 解决的难点：解决纯触觉 TLA 缺乏全局视觉定位、以及自回归离散动作 token 分类损失与连续回归误差不匹配的问题
- 留下的局限：完全面向刚体轴孔插装，无弹性构件形变表征；时序编码仍依赖将帧拼成静态 2D 网格，未显式处理连续高频力历史（定向问题 3 核查对象）
- 关键数字：0.6 mm 紧间隙仿真插装中 VTLA/LLM 族成功率 >80%，而视触觉 Diffusion Policy 仅为 22%（Table 2）；未见形状插销成功率超 90%（Abstract、Tab. 1/2/3）；含纯视觉 VLA、纯触觉 TLA、无 VGTE、无 DPO 消融，无 D2 安慰剂对照
- 与本 idea 的关系：直接竞争（定向问题 3 核查对象）
- 核对人与日期：Gemini，2026-12-06

### TLA（2025）

- 标题：TLA: Tactile-Language-Action Model for Contact-Rich Manipulation
- 作者 / 机构：Peng Hao, Chaofan Zhang, Dingzhe Li, Xiaoge Cao, Xiaoshuai Hao, Shaowei Cui, Shuo Wang；三星中国研究院（SRC-B）、中科院自动化所、北京智源研究院
- 发表处：arXiv:2503.08548（2025-03）
- 链接：https://arxiv.org/abs/2503.08548 ；代码：未公开
- 核对深度：全文
- 一句话：基于 Qwen2-VL 7B（LoRA 微调）构建纯触觉–语言–动作模型，将双指接触产生的时序触觉图像合成为复合图输入冻结 ViT，通过文本数字编码预测 3D 插装修正动作。
- 输入模态：触觉（双指时序视触觉图像合成图）/ 语言（无外部场景 RGB）
- 力信号的用法：单步接触引发的双指时序触觉图像序列拼成单张空间复合图送入冻结的 Qwen2-VL ViT + MLP 压成触觉 token，以 LoRA 微调 Qwen2-7B 预测缩放取整后的 3D 动作
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：刚体单/多插销轴孔插装（不同间隙，最紧至 1.0 mm，及跨形状泛化）
- 实验平台：真机机械臂 + 双指视触觉传感器（24k 触觉–动作指令对）
- 解决的难点：探索将预训练大模型语言接地迁移到纯触觉精密插装并泛化到不同间隙与几何形状
- 留下的局限：无场景视觉、不建模构件形变、论文 Sec. VI 坦承“用空间排布近似时序未能严格捕获触觉时间动力学”
- 关键数字：实机多步轴孔插装成功率较次优基线高 50%（Table III），在 1.0 mm 紧间隙下保持高成功率；单/多插销测试集 ID/OOD 的 L1 误差最低（Table II）
- 与本 idea 的关系：背景 / 早期触觉 VLA 脉络节点
- 核对人与日期：Gemini，2026-12-06

### Reactive Diffusion Policy / RDP（2025）

- 标题：Reactive Diffusion Policy: Slow-Fast Visual-Tactile Policy Learning for Contact-Rich Manipulation
- 作者 / 机构：Han Xue, Jieji Ren, Wendi Chen, Gu Zhang, Yuan Fang, Guoying Gu, Huazhe Xu, Cewu Lu；清华大学 IIIS、上海期智研究院、上海人工智能实验室、上海交通大学
- 发表处：Robotics: Science and Systems (RSS) 2025（arXiv:2503.02881）
- 链接：https://arxiv.org/abs/2503.02881 ；代码：项目页与传感器驱动见论文（GelSight/MCTac）
- 核对深度：全文
- 一句话：提出 AR 实时触觉遥操作系统 TactAR 及慢–快层级扩散策略 RDP：慢策略以 12 Hz 潜扩散生成动作块保持长程一致性，快策略（非对称分词器）以 24 Hz 实时根据触觉/六维腕力自回归修正动作块。
- 输入模态：RGB（腕部/第三人称）/ 力-力矩（Flexiv 估算 TCP 6D wrench）或光学触觉（GelSight Mini / MCTac 标记点 3D 位移场经 PCA 降维）/ 本体状态
- 力信号的用法：高频实时反馈（慢网络 LDP 以低频观测输出潜动作块；快网络 Asymmetric Tokenizer 以 24 Hz 实时输入当前 6D wrench 或 PCA 触觉特征，逐步解码并修正动作块）
- 是否有显式的形变或物体物理状态表征：仅在光学触觉传感器表面提取标记点 3D 变形场做 PCA，**无被操作物体的显式形变表征**
- 对象与任务：削悬空黄瓜（Peeling）、擦悬空花瓶（Wiping）、**双臂夹举软/硬纸杯（Bimanual Lifting，含薄壁软纸杯防压扁）**
- 实验平台：真机双臂 Flexiv Rizon 4 + RealSense D435/D415 + GelSight Mini / MCTac / 关节力矩估算 TCP 力
- 解决的难点：化解标准动作块扩散策略“块内开环无法响应突发外力扰动”的核心痛点，同时给出“直接给 DP 加触觉反而无增益甚至微降”的关键反例
- 留下的局限：无语言条件（非 VLA）；软纸杯任务仅控制双臂夹持防压扁而非结构件接触装配，无物体形变估计（定向问题 3 核查对象）
- 关键数字：削黄瓜综合得分 RDP(Force) **0.95** / RDP(GelSight) 0.90 vs 纯视觉 DP 0.44、**DP w. tactile emb. 0.39（朴素加触觉反而掉分）**（Table II）；擦花瓶 RDP(Force) **0.87** vs DP 0.57、DP w. tactile emb. 0.50（Table III）；双臂举软/硬纸杯 DP **0.00**、DP w. tactile emb. 0.08 vs RDP(GelSight+MCTac) **0.48**（Table IV）；去掉切向剪切力仅留法向力性能大降（Table VI），去掉非对称分词器直接拼接动作与力平均分从 **0.95 跌至 0.58**（Table VI）
- 与本 idea 的关系：直接竞争 / **必比强基线**（定向问题 3 核查对象）
- 核对人与日期：Gemini，2026-12-06

### FACTR（2025）

- 标题：FACTR: Force-Attending Curriculum Training for Contact-Rich Policy Learning
- 作者 / 机构：Jason Jingzhou Liu, Yulong Li, Kenneth Shaw, Tony Tao, Ruslan Salakhutdinov, Deepak Pathak；卡内基梅隆大学（CMU）
- 发表处：arXiv:2502.17432（2025-02，v2 2025-04）
- 链接：https://arxiv.org/abs/2502.17432 ；代码：https://jasonjzliu.com/factr/
- 核对深度：全文
- 一句话：打造低成本双向力反馈遥操作臂，并针对模仿学习过拟合视觉、忽略力信号的问题，提出训练期按退火课程对图像施加高斯模糊/下采样的“注力课程训练（FACTR）”。
- 输入模态：RGB（前视 + 双腕）/ 外部关节力矩 / 本体状态
- 力信号的用法：单帧外部关节力矩经 MLP 编成 1 个力 token，与 ViT 图像 token 一起输入 Encoder-Decoder Transformer；训练初期强模糊/降采样图像迫使策略依赖力 token，随后按课程退火恢复清晰视觉
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：4 项真机接触丰富任务：双臂抬箱（box lifting）、手内枢转（prehensile pivoting）、水果抓放、**擀面团（dough rolling，弹塑性可变形物体）**
- 实验平台：真机 Franka Panda / KUKA LBR iiwa（内置关节力矩）+ 低成本舵机主动主臂
- 解决的难点：实证揭示并缓解了“朴素拼接力信号时策略过度依赖视觉外观、遇到未见物体直接失效”的视觉过拟合问题
- 留下的局限：无语言条件（非 VLA），未用多步力历史，擀面团属塑性揉压而非弹性构件装配，无显式形变表征；论文 Sec. VI 也指出机械臂内置关节力矩噪声对微细力调控构成瓶颈（定向问题 3 核查对象）
- 关键数字：4 项任务上对未见几何/外观物体的平均成功率较无课程有力量基线提升 **+40.0%**（摘要称 +43%）；双向力反馈遥操作将人工采集成功率提升 64.7%、耗时减 37.4%、易用性提 83.3%（Abstract、Sec. I）
- 与本 idea 的关系：直接竞争 / 可借用的训练策略（视觉退化课程迫使策略真正使用力历史）
- 核对人与日期：Gemini，2026-12-06

### DexForce（2025）

- 标题：DexForce: Extracting Force-informed Actions from Kinesthetic Demonstrations for Dexterous Manipulation
- 作者 / 机构：Claire Chen, Zhongchun Yu, Hojung Choi, Mark Cutkosky, Jeannette Bohg；斯坦福大学
- 发表处：arXiv:2501.10356（2025-01，v2 2025-03）
- 链接：https://arxiv.org/abs/2501.10356 ；代码：项目页 https://clairelc.github.io/dexforce.github.io/
- 核对深度：全文
- 一句话：通过两阶段拖动示教测量指尖接触力，反推出在笛卡尔阻抗控制下能产生对应接触力的“力知情虚拟位置目标（force-informed actions）”来训练扩散策略，并系统消融了观测中是否需要六维力。
- 输入模态：RGB（ResNet18）/ 指尖 6 轴接触力与力矩（观测窗口 horizon = 2，10 Hz）/ 本体状态
- 力信号的用法：短历史窗口（2 步 @ 10 Hz）6 轴指尖力矩拼入 CNN Diffusion Policy 观测；更核心的是将示教力编码进动作标签（虚拟位置偏移量，通过阻抗控制转化为施力）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：6 项刚体灵巧接触任务（滑块、翻转笑脸、开 AirPods 盒、抓电池、拧螺母、翻盒，含外观相同但力学特征不同的 OOD 变体）
- 实验平台：真机多指灵巧手 + 指尖 6 轴 F/T 传感器 + 笛卡尔阻抗控制
- 解决的难点：**精细定量区分了“动作标签含力”与“观测含力”的各自作用，且证明二值接触（0/1）观测不如 6 轴力甚至差于纯视觉**
- 留下的局限：无语言（非 VLA），纯刚体灵巧操作，无弱刚性物体形变建模；两阶段回放采数难以大规模扩展（Sec. V）
- 关键数字：力知情动作策略在 6 项任务平均成功率 **76%**（最高 90%），而纯位置动作标签接近 **0%**（Fig. 7）；观测消融（Fig. 8）：6 轴 F/T 在所有 6 任务上均优于纯 RGB，高力敏感任务（开 AirPods、拧螺母、滑块）获统计显著提升，而 **RGB + 二值接触（0/1）与纯 RGB 持平甚至更差**
- 与本 idea 的关系：可借用的技术 / 强实证参照（6 轴连续力远优于二值接触信号；动作端力知情虚拟目标设计）
- 核对人与日期：Gemini，2026-12-06

### FuSe（2025）

- 标题：Beyond Sight: Finetuning Generalist Robot Policies with Heterogeneous Sensors via Language Grounding
- 作者 / 机构：Joshua Jones, Oier Mees, Carmelo Sferrazza, Kyle Stachowicz, Pieter Abbeel, Sergey Levine；UC Berkeley（BAIR）
- 发表处：arXiv:2501.04693（2025-01）
- 链接：https://arxiv.org/abs/2501.04693 ；代码：https://github.com/kylestach/bigvision-palivla （项目页 https://fuse-model.github.io ）
- 核对深度：全文
- 一句话：用自然语言作为公共跨模态桥梁，在微调通用策略（Octo 与 3B PaliGemma VLA）接入触觉/音频等异构传感器时加入多模态对比损失与感官语言生成辅助损失，克服小数据微调时策略无视新模态的问题。
- 输入模态：RGB（第三人称+腕部）/ 触觉（双 DIGIT 经预训练 TVL 编码）/ 音频（语谱图 ResNet26）/ IMU / 本体状态 / 语言
- 力信号的用法：短历史窗口（受算力限制观测历史仅 0.4 秒 @ 5 Hz，即 2 帧）；所有异构模态分词化送入 Octo 或 PaliGemma VLA，叠加 CLIP 式多模态对比损失与感官语言生成交叉熵辅助损失
- 是否有显式的形变或物体物理状态表征：无（以自然语言语义作为跨模态公共表征，无物理形变场）
- 对象与任务：桌面抓放、购物袋遮挡盲抓（含不同材质/软硬物体）、听声按按钮、零样本跨模态组合指令任务
- 实验平台：真机 WidowX 250（5 Hz 增量位控）+ 双 DIGIT + 麦克风 + IMU（26,866 条 VR 遥操作轨迹）
- 解决的难点：**最早在通用策略/VLA 上明确揭示“用普通 MSE 模仿损失微调新增传感器，策略会过度依赖预训练视觉而完全无视新传感器”**，并验证了语言接地辅助损失的有效性（Fig. 7 消融）
- 留下的局限：无力/力矩传感，历史窗口仅 0.4 s（Sec. V 明确列为局限），无弹性构件与显式形变估计，未做 D2 安慰剂对照（定向问题 3 核查对象）
- 关键数字：26,866 条多模态轨迹；购物袋遮挡盲抓与零样本跨模态组合任务全面超越纯视觉微调与从零多模态训练，Fig. 7 消融证实同时加入对比损失与语言生成损失显著优于只加其一或都不加
- 与本 idea 的关系：背景 / 关键方法论奠基（定向问题 3 核查对象；揭示新模态忽略现象）
- 核对人与日期：Gemini，2026-12-06

### FoAR（2025）

- 标题：FoAR: Force-Aware Reactive Policy for Contact-Rich Robotic Manipulation
- 作者 / 机构：Zihao He, Hongjie Fang, Jingjing Chen, Hao-Shu Fang, Cewu Lu；上海交通大学等
- 发表处：IEEE Robotics and Automation Letters (RA-L), vol. 10, no. 6, pp. 5625–5632, 2025
- 链接：https://doi.org/10.1109/lra.2025.3560871 ；代码：未核实
- 核对深度：仅摘要（IEEE 付费墙，结合 `FACTR 2502.17432` 与 `DEFT-VLA 2610.14854` 正文引用交叉核实）
- 一句话：通过显式预测未来接触/非接触状态动态门控视觉与力觉模态的融合权重，构建反应式力感知模仿学习策略。
- 输入模态：RGB / 力-力矩（F/T）/ 本体状态
- 力信号的用法：接触预测门控动态调节视觉–力觉融合权重（细节受限于付费墙未核实全文）
- 是否有显式的形变或物体物理状态表征：有接触状态预测，无物体形变表征
- 对象与任务：接触丰富操作任务（具体任务受限于付费墙未核实）
- 实验平台：真机机械臂 + F/T 传感器
- 解决的难点：在接触与非接触阶段动态分配力觉权重，缓解非接触阶段力噪声干扰（但据 FACTR 指出需额外接触阶段标注）
- 留下的局限：非 VLA，无弱刚性构件形变表征
- 关键数字：未核实（受限于 IEEE 全文权限）
- 与本 idea 的关系：背景 / 接触门控融合前驱
- 核对人与日期：Gemini，2026-12-06

### Adaptive Compliance Policy / ACP（2024 / 2025）

- 标题：Adaptive Compliance Policy: Learning Approximate Compliance for Diffusion Guided Control
- 作者 / 机构：Yifan Hou, Zeyi Liu, Cheng Chi, Eric Cousineau, Naveen Kuppuswamy, Siyuan Feng, Benjamin Burchfiel, Shuran Song；斯坦福大学、丰田研究院（TRI）
- 发表处：arXiv:2410.09309（2024-10，v2 2025-03；注：后发表于 ICRA 2025，本文核对基于 arXiv v2 全文）
- 链接：https://arxiv.org/abs/2410.09309 ；代码：项目页 https://adaptive-compliance.github.io
- 核对深度：全文
- 一句话：绕过“从人类示教直接反演完整刚度矩阵病态”的难题，推导出时空各向异性近似柔顺配置（沿施力方向变软、沿定位方向变硬）及虚拟目标位姿，由视觉–力扩散策略预测并驱动 500 Hz 柔顺控制器。
- 输入模态：RGB（GoPro 60 Hz）/ 力-力矩（ATI Mini-45）/ 本体状态（UR5e 500 Hz）
- 力信号的用法：力观测输入扩散策略，且在训练数据预处理阶段利用接触力幅值与方向反算各向异性柔顺轴（低刚度方向随力幅值连续降低）与虚拟目标位姿标签
- 是否有显式的形变或物体物理状态表征：无物体形变表征（显式输出机器人末端近似柔顺轮廓与虚拟目标）
- 对象与任务：2 项强接触模式维护任务：单臂翻起物体（Flipping-up，旋转 >70°）、双臂持握并擦拭花瓶（Wiping vase）
- 实验平台：真机 UR5e + GoPro + ATI Mini-45 6 轴 F/T 传感器
- 解决的难点：打破纯位控扩散策略与固定统一刚度策略在接触任务中易触发力保护或丢失接触的局限
- 留下的局限：非 VLA（无语言），依赖非零接触力与非完全受限接触等三条力学假设（Sec. III）；未面向弱刚性弹性结构构件形变控制
- 关键数字：两项接触丰富任务相比 SOTA 纯视觉位控与固定刚度基线提升 **>50%** 成功率（Abstract、Table I）；注：在 ForceVLA2 Table 1 对比中 ACP 平均仅 16.0%，反映单任务扩散柔顺策略在多任务语言场景下的迁移局限
- 与本 idea 的关系：可作 baseline / 可借用的技术（各向异性刚度与虚拟位姿输出空间）
- 核对人与日期：Gemini，2026-12-06

### ForceMimic（2025）

- 标题：ForceMimic: Force-Centric Imitation Learning with Force-Motion Capture System for Contact-Rich Manipulation
- 作者 / 机构：Wenhai Liu, Junbo Wang, Yiming Wang, Weiming Wang, Cewu Lu；上海交通大学
- 发表处：2025 IEEE International Conference on Robotics and Automation (ICRA 2025)（arXiv:2410.07554）
- 链接：https://arxiv.org/abs/2410.07554 ；代码：项目页 https://forcemimic.github.io
- 核对深度：全文
- 一句话：研制 $50 低成本手持力–位同步采集装置 ForceCapture（1000 Hz 六维力 + 200 Hz SLAM 位姿），提出以力为中心的 HybridIL 策略，联合输出位姿与期望力矩并由正交混合力–位控制基元执行。
- 输入模态：点云（RealSense L515 RGB-D 反投影）/ 力-力矩（六维 F/T，采集 1000 Hz 降采样对齐）/ 本体状态
- 力信号的用法：作为感知输入并作为输出动作（预测 wrench-position 参数；预测力 <6 N 切 IK 位控，连续 >6 N 切正交混合力–位控制基元）
- 是否有显式的形变或物体物理状态表征：无
- 对象与任务：真机削西葫芦（zucchini peeling，连续削皮 >10 cm 且不压断/损伤）
- 实验平台：手持采集器 ForceCapture + 真机 Flexiv 机械臂 + 六维 F/T + RealSense L515/T265
- 解决的难点：解决遥操作采集接触力数据极慢且反直觉的问题（ForceCapture 削 1 根 5 分钟 vs 力反馈遥操作 >13 分钟），并展示纯位控 DP 交互力飙升至 20–40 N 压碎蔬果
- 留下的局限：单任务非 VLA，硬编码 6 N 切换阈值（Sec. IV 指出过早切回位控导致断皮失败），不涉及弱刚性结构构件形变建模
- 关键数字：相比纯视觉 Raw DP 相对提升 **54.5%** 成功率（Abstract、Table I；Raw DP 运动成功率 80% 但因 20–40 N 过大力压伤物体，HybridIL 连续削皮达 85%）；采集效率较力反馈遥操作快约 3 倍（Fig. 4b）
- 与本 idea 的关系：背景 / 采集与正交混合力–位控制参照
- 核对人与日期：Gemini，2026-12-06

---

## 三、实证与负面结果专题：力 / 触觉信号对模仿学习到底有没有帮助？

综合 2025–2026 年的全文核查，学界对“把力/触觉喂给模仿学习或 VLA”已经从早期乐观进入**高度清醒的机制剖析期**，形成了六条高度一致的负面/反直觉实证结论：

1. **朴素拼接力信号往往无效，甚至显著掉点**：
   - `ForceVLA`（Sec. 5.2）：将原始 6 轴力直接接入 $\pi_0$-fast，平均成功率从 **31.0% 骤降至 14.2%**；将 MoE 放在 VLM 之前（early fusion），成功率直接跌至 **0%**（Table 3）。
   - `RDP`（Table II、Table III）：给标准 Diffusion Policy 拼接触觉嵌入（DP w. tactile emb.），削黄瓜从 **0.44 降至 0.39**，擦花瓶从 **0.57 降至 0.50**。
   - `ForceVLA2`（Table 1）：$\pi_0$ 原生拼力（w/ F）平均成功率仅 **17.0%**，反而略低于无力 $\pi_0$（**18.0%**）。
2. **模态坍缩 / 视觉压制（Modality Collapse / Masking）是常态而非特例**：
   - `FuSe`（Sec. III）、`FACTR`（Sec. I）、`CRAFT`（Sec. I/III）、`ResTacVLA`（Sec. I）、`CC-VLA`（Sec. I）、`Compliance for Free`（Sec. IV）**六篇独立研究共同确认**：高维连续视觉流在标准 BC/MSE/Flow Matching 损失下会主导梯度优化，导致预训练策略默默忽略低维、稀疏的力/触觉通道。
3. **“因果无权”与“模板化响应”——离线误差低 ≠ 闭环受控**：
   - `FiLM-VLA / How Force Enters Matters`（Sec. I、V）证明：在相同数据、相同初始化、**离线模仿误差完全不可区分**的条件下，直接拼力的 VLA 在真机接触后根本不会随超分布外力加强制动，每次尝试都撞破力限急停；只有通过 FiLM 等强结构化调制通路，力信号才真正获得因果控制权。
4. **信号冗余与触觉“假依赖”**：
   - `TacInno`（Sec. 1、4.4）通过推理期 `tactile-off` 探针发现，许多既有视触觉 VLA 关掉触觉后表现几乎不变，因为大部分触觉变化可由视觉和已执行动作直接预测；只有剥离冗余、聚焦“视觉与动作不可解释的新息（innovation）”才能建立真实依赖。
   - `DexForce`（Fig. 8）表明，仅提供粗粒度二值接触信号（0/1）不仅远逊于 6 轴连续力，还常常**差于纯 RGB 基线**。
5. **力历史特有的“长度捷径（Length Shortcut）”与非接触噪声陷阱**：
   - `FM-VLA`（Sec. III）发现，直接输入变长力历史会让策略走捷径——**偷看序列长度推断任务进度**，而非真正利用力波形结构（需前拼接 0–10 s 随机噪声破除捷径）。
   - `TacVLA` 与 `DEFT-VLA` 共同指出，在未接触阶段，腕力/触觉中只有传感器漂移与噪声，若全程无门控/无分阶段地注入 VLA，反而污染接触前的视觉对准。
6. **“接触之间”的自由空间失败往往多于接触本身**：
   - `Imitation Policies Fail Between Contacts`（`arXiv:2612.05635`，784 个策略、403,500 次仿真 rollout，跨 3 种 IL 与 5 种 VLA）发现，74%–95% 的模仿学习失败终止于**接触前的自由空间段**而非接触段，删除接触前帧对成功率的伤害（降至 28.7%）大于删除接触帧（36.2%）。这对“盲目以为只要加力就能解决装配成功率”构成重要纠偏。

---

## 四、这条线是怎么演化的

这条脉络在 2024–2026 年短短两年内走过了清晰的三代演进：**第一代（2024–2025 上半）解决“怎么采数、怎么把力/触觉塞进策略”**，以 `ACP`、`ForceMimic`、`DexForce`、`FACTR`、`RDP` 探索双向/手持力采数与慢–快扩散架构，以 `FuSe`、`TLA`、`VTLA`、`ForceVLA` 完成向 VLA 底座的首次接入；**第二代（2025 下半–2026 上半）直面“朴素接入反而掉点与模态坍缩”**，分化出三条工程化路线——融合架构精调（`TA-VLA`、`ForceVLA2`、`OmniVTLA`、`TaF-VLA`、`ForceFlow`）、阶段门控与课程防捷径（`CRAFT`、`TacVLA`、`ResTacVLA`、`DEFT-VLA`、`FM-VLA`），以及输出端从纯位姿走向变柔顺/混合力–位控制（`ForceVLA2`、`CompVLA`、`PaCo-VLA`、`CC-VLA`）；**第三代（2026 下半）转向轻量化适配与物理因果归因**，一方面出现不改冻结 VLA 底座的轻量残差/反射闭环与蒸馏（`HapticVLA`、`VT-Bridge`、`ForceRFT`、`ForceDelta-VLA`、`MIM-VLA`、`RT2C`，其中多篇直接落地于 `SmolVLA`），另一方面开始用因果探针与信息残差检验策略到底有没有真正“读懂物理”（`TacInno`、`FiLM-VLA`、`ForceHarness`）。然而纵观整条拥挤的赛道，**几乎全部工作仍聚焦刚体插装、表面擦拭/削皮或简单易碎物抓放，几乎没有工作把“力历史 + VLA”推进到“弱刚性弹性构件的整体形变感知与形变约束装配”**。
