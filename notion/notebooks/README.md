# DeformForceVLA B 部分第一性原理推导配套 Notebooks

> 本目录存放 B 部分第 1–12 章全部配套的 Jupyter Notebook（共 12 个）。所有算例均可在普通笔记本电脑的 CPU 上几秒内跑完，**零重型深度学习框架依赖**（连第 9 章 Flow Matching 也用纯 NumPy 实现并训练真实 2 层 MLP 速度场），所有手算例子的数字均已与对应章节正文严格对齐。

## 1. 环境安装

推荐使用 Python 3.10–3.12 环境：

```bash
# 最小数值运行依赖（全部 12 个 notebook 均可无报错跑通）
pip install numpy scipy jupyter

# 可选：若希望在 notebook 里交互弹出折线图 / 轨迹图
pip install matplotlib
```

> 说明：即使未安装 `matplotlib`，全部 12 个 notebook 也能从头无报错跑通并打印全部数值验证结果（绘图单元均内置 `ImportError` 友好提示，对应静态矢量图亦已保存在 [`notion/figures/`](../figures/)）。

## 2. 如何运行

### 方式 A：使用 Jupyter Notebook / JupyterLab 交互运行（推荐，适合做各章“改代码看现象”练习）

```bash
cd notion/notebooks
jupyter lab
# 或
jupyter notebook
```

打开任意 `chXX-*.ipynb`，点击菜单栏 **Run All Cells** 即可复现对应章节的全部手算数值与对照实验。

### 方式 B：在 VS Code / Cursor / Google Colab 中打开

- **本地 IDE**：直接在 VS Code / Cursor 打开任意 `.ipynb` 文件，选择已安装 `numpy` 与 `scipy` 的 Python 解释器即可逐格运行。
- **Google Colab**：将任意 `.ipynb` 上传至 Colab 即可直接运行，无需本地配置环境。

## 3. Notebook 目录与对应验证内容

| 文件 | 对应推导章节 | 核心验证内容 | 运行耗时（普通 CPU） |
| --- | --- | --- | --- |
| [`ch01-pose-transforms.ipynb`](ch01-pose-transforms.ipynb) | [B01 位姿与坐标变换](../export/derivations/ch01-pose-transforms.md) | 齐次变换手算、四元数↔旋转矩阵互换、复合非交换性、$a_t\in\mathbb{R}^7$ | < 1 s |
| [`ch02-wrench-ft-sensor.ipynb`](ch02-wrench-ft-sensor.ipynb) | [B02 力、力矩与六维力传感器](../export/derivations/ch02-wrench-ft-sensor.md) | 力旋量坐标变换、两连杆雅可比与 $\tau=J^\top F$、倾斜姿态重力补偿与去零漂 | < 1 s |
| [`ch03-compliance-control.ipynb`](ch03-compliance-control.ipynb) | [B03 机器人怎么“柔”](../export/derivations/ch03-compliance-control.md) | 阻抗控制手算、导纳阶跃响应、混合力–位投影、串联弹簧 $1/K_{\text{eq}}=1/K_r+1/K_p$ 非唯一性 | < 1 s |
| [`ch04-beam-bending.ipynb`](ch04-beam-bending.ipynb) | [B04 梁为什么会弯](../export/derivations/ch04-beam-bending.md) | 1 mm vs 2 mm 铝板悬臂挠度（9.1429 mm vs 1.1429 mm，精确 8:1）、薄板 $1/(1-\nu^2)$ 系数 | < 1 s |
| [`ch05-vibration-modes.ipynb`](ch05-vibration-modes.ipynb) | [B05 振动模态与低维形变表征](../export/derivations/ch05-vibration-modes.md) | 特征方程 $\cos(\beta L)\cosh(\beta L)=-1$ 求解、固有频率、前 1/2/3 阶模态拟合静态挠度误差 | < 1 s |
| [`ch06-fem-minimal.ipynb`](ch06-fem-minimal.ipynb) | [B06 有限元最小例子](../export/derivations/ch06-fem-minimal.md) | 1D Hermite 梁单元 2 单元组装精确复现解析解、均布载荷下网格加密 $O(h^4)$ 收敛 | < 1 s |
| [`ch07-identifiability-force-history.ipynb`](ch07-identifiability-force-history.ipynb) | [B07 可辨识性：什么时候需要力“历史”](../export/derivations/ch07-identifiability-force-history.md) | 5 点带噪最小二乘手算 $\hat{k}=110.00\text{ N/m}$、噪声/点数蒙特卡洛曲线、未知接触点 3.2×/8× 歧义 | ~1 s |
| [`ch08-imitation-learning.ipynb`](ch08-imitation-learning.ipynb) | [B08 模仿学习](../export/derivations/ch08-imitation-learning.md) | BC 损失手算、$O(\epsilon T^2)$ 复合误差爆炸仿真、动作块缓解跑偏 vs 突发撞槽过冲双刃剑 | < 1 s |
| [`ch09-diffusion-flow-matching.ipynb`](ch09-diffusion-flow-matching.ipynb) | [B09 扩散策略与 Flow Matching](../export/derivations/ch09-diffusion-flow-matching.md) | 单步损失与 2 步欧拉手算、纯 NumPy 训练 2 层 MLP 解决双峰绕障（对比 MSE 坍缩） | ~1 s |
| [`ch10-transformer-vlm-vla.ipynb`](ch10-transformer-vlm-vla.ipynb) | [B10 Transformer、VLM 与 VLA](../export/derivations/ch10-transformer-vlm-vla.md) | 3-Token 自注意力与因果掩码手算、SmolVLA-450M Token 账本、不除 $\sqrt{d_k}$ 梯度饱和演示 | < 1 s |
| [`ch11-force-injection-vla.ipynb`](ch11-force-injection-vla.ipynb) | [B11 力信号怎么接进策略](../export/derivations/ch11-force-injection-vla.md) | FiLM 仿射调制与零初始化验证、MoE 门控路由手算、拼接 vs FiLM 反事实力探针对比 | < 1 s |
| [`ch12-experimental-design-ablation.ipynb`](ch12-experimental-design-ablation.ipynb) | [B12 实验设计与因果消融](../export/derivations/ch12-experimental-design-ablation.md) | 14/20 vs 10/20 的 Wilson 95% 区间与 Fisher 精确检验、样本量效能估算、Task SR vs Safe SR | < 1 s |
