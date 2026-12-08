# 图片来源与说明清单（figure-sources.md）

> 本文件记录 DeformForceVLA Notion 学习材料中使用的全部图片及其来源、绘制方式、是否含示意数字及引用页面。**严格遵守规范**：不下载重传任何论文原图；所有原理图均为本项目原创自绘（SVG 源文件存放在 `notion/figures/`）；原方案图直接复用仓库只读文件 `docs/figures/idea-v0.png`。

| 编号 | 文件路径（仓库内） | 图题 | 来源与绘制方式 | 是否含示意数字 | 引用页面 |
| --- | --- | --- | --- | --- | --- |
| 原图 | `docs/figures/idea-v0.png` | 初步方案图（v0） | 项目所有者原始方案图（只读，未修改，直接上传嵌入 Notion 第 1 页） | 否（原始架构图） | `01 我们的初步 idea（v0）` |
| 图 1 | `notion/figures/fig01-assembly-setup.svg` | 机械臂把 1 mm 铝板插入卡槽的硬件组成与闭环信号流 | Gemini 原创 SVG 自绘 | 是（已标注“示意，非真实测量数据”） | `02 场景`、`03 基础概念速览` |
| 图 2 | `notion/figures/fig02-thickness-stiffness.svg` | 同样的力，不同厚度的铝板弯多少？（刚度未知时的视觉歧义） | Gemini 原创 SVG 自绘；数值由 Euler–Bernoulli 梁公式 $\delta = FL^3/(3EI)$ 在理想参数（$L=200\text{ mm}, b=50\text{ mm}, E=70\text{ GPa}, F=1\text{ N}$）下精确计算 | 是（已标注“理论理想算例，示意，非实测数据”） | `02 场景`、`07 脉络四：形变状态估计`、`12 审稿人会怎么看 v0` |
| 图 3 | `notion/figures/fig03-position-vs-compliance.svg` | 卡槽对不准时，位置控制（硬顶）vs 柔顺控制（顺势让位） | Gemini 原创 SVG 自绘 | 是（已标注“示意，非真实数据”） | `03 基础概念速览`、`10 脉络七：学习与柔顺控制`、`12 审稿人会怎么看 v0` |
| 图 4 | `notion/figures/fig04-vla-dataflow.svg` | VLA（视觉–语言–动作模型）的端到端数据流（以 SmolVLA-450M 架构为例） | Gemini 原创 SVG 自绘；SmolVLA 架构参数（16 层、64 token/帧、单步 32 维、$H=50$）核对自 `huggingface/lerobot` 源码与 `literature/01-vla-foundations.md` | 架构参数为已核实事实，新增路径标注“示意” | `03 基础概念速览`、`04 脉络一：VLA 策略底座` |
| 图 5 | `notion/figures/fig05-force-injection-modes.svg` | 把接触力信号接进 VLA 的四种主流方式对比 | Gemini 原创 SVG 自绘；设计空间汇总自 `ForceVLA`、`ForceVLA2`、`TA-VLA`、`FM-VLA`、`FiLM-VLA` 原文（见 `literature/02-force-tactile-policies.md`） | 否（架构原理图；引用 ForceVLA Table 3 的 0% 实测数字） | `05 脉络二：力觉与触觉策略` |
| 图 6 | `notion/figures/fig06-seven-tracks-timeline.svg` | DeformForceVLA 相关七条研究脉络的演进时间线（1997–2026） | Gemini 原创 SVG 自绘；节点全部来自 `literature/01`–`07` 与 `literature/literature-tree.md` | 否（时间轴标注“非均匀分期示意”） | `DeformForceVLA` 主页总览（从 `00 一页读懂` 移至主页以保持第 0 页不超过一屏） |
| 图 7 | `notion/figures/fig07-competitive-map.svg` | 竞争地图 — 现有工作在“对象柔性 × 力与形变深度”二维空间的分布 | Gemini 原创 SVG 自绘；定位依据 `literature/questions.md` 问题 1 与 `literature/reviewer-analysis.md` | 是（已标注“定性定位示意，非定量实测值”） | `11 竞争地图` |
| 图 8 | `notion/figures/fig08-ablation-matrix.svg` | 实验对照升级 — 从 v0 的 D0 / D1 / D2 到顶会级六维因果消融矩阵 | Gemini 原创 SVG 自绘；依据 `docs/IDEA.md` 第 5 节与 `literature/questions.md` 问题 8、`literature/reviewer-analysis.md` 弱点 6 | 否（实验分组结构图） | `09 脉络六：显式物理中间表征`、`12 审稿人会怎么看 v0` |
| 图 9 | `notion/figures/fig09-imitation-learning.svg` | 模仿学习（Imitation Learning）与动作块（Action Chunking）的工作直觉 | Gemini 原创 SVG 自绘（配套第 3 页基础概念速览） | 是（已标注“示意”，0.2 mm 偏心为教学举例） | `03 基础概念速览` |
| 图 10 | `notion/figures/fig10-fem-sofa.svg` | 有限元方法（FEM）如何算铝板弯曲，以及 SOFA 的三模型解耦架构 | Gemini 原创 SVG 自绘（配套第 3 页基础概念速览；SOFA 局限依据 `LapGym`、`FLASH` 原文） | 否（原理示意） | `03 基础概念速览`、`08 脉络五：仿真与 Sim-to-Real` |
| 图 11 | `notion/figures/fig11-cantilever-modes.svg` | 1 mm 铝板悬臂梁前三阶正交振型与模态叠加拟合静态弯曲 | Gemini 原创数据驱动 SVG；全部曲线由 `notion/notebooks/ch05-vibration-modes.ipynb` 精确求解 $\cos(\beta L)\cosh(\beta L)=-1$ 导出 | 否（精确数值仿真解，已标明理想参数） | `B05 振动模态与低维形变表征` |
| 图 12 | `notion/figures/fig12-fem-convergence.svg` | 2 单元 Hermite 梁组装结构与均布载荷下网格加密 $O(h^4)$ 收敛曲线 | Gemini 原创 SVG；右图误差点全部由 `notion/notebooks/ch06-fem-minimal.ipynb` 实际求解导出 | 否（精确 FEM 数值解） | `B06 有限元最小例子` |
| 图 13 | `notion/figures/fig13-identifiability-ls.svg` | 未知刚度 5 点带噪最小二乘辨识与“噪声 × 历史点数”误差规律 | Gemini 原创数据驱动 SVG；全部散点与理论误差曲线由 `notion/notebooks/ch07-identifiability-force-history.ipynb` 导出 | 是（5 点手算例为教学合成带噪数据，误差曲线为精确解析标准差） | `B07 可辨识性：什么时候需要力“历史”` |
| 图 14 | `notion/figures/fig14-flow-matching-1d.svg` | 1D Flow Matching 真实训练结果：10 步欧拉流轨迹与双峰分布对比 MSE 坍缩 | Gemini 原创数据驱动 SVG；40 条轨迹与 1000 样本直方图由 `notion/notebooks/ch09-diffusion-flow-matching.ipynb` 纯 NumPy 真实训练导出 | 否（一维玩具分布真实训练输出，已标明目标分布） | `B09 扩散策略与 Flow Matching` |
