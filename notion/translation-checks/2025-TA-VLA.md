# 译文校对记录：2025-TA-VLA

- **原论文标题**：TA-VLA: Elucidating the Design Space of Torque-aware Vision-Language-Action Models
- **官方原文链接**：https://arxiv.org/abs/2509.07962
- **核对版本**：arXiv:2509.07962v1
- **校对脚本**：`scripts/check_translation.py`（随机种子 `2758821792`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 93 段 vs 中文 93 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 255 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 12 个，显式编号 12 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 10 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 13 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 动作块 | 6 | 6 | ✅ |
| 流匹配 | 2 | 2 | ✅ |
| 扩散策略 | 1 | 1 | ✅ |
| 本体状态 | 11 | 11 | ✅ |
| 力旋量 | 5 | 5 | ✅ |
| 末端执行器 | 11 | 11 | ✅ |
| 模仿学习 | 1 | 1 | ✅ |
| 真值 | 1 | 1 | ✅ |
| 遥操作 | 1 | 1 | ✅ |
| 消融 | 2 | 2 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:6`）

> **[EN]** **Our first insight is that torque signals should be integrated into the decoder, not the encoder.** As validated through HSIC analysis  [9] and ablation (Sec. 4.1), decoder-side integration aligns torque with other proprioceptive signals (like joint angles) during action generation. This placement leverages the decoder’s higher sensitivity to fine-grained variations—critical in contact-rich scenarios (e.g., distinguishing a failed vs. successful plug in Figure 1(a)).

**[ZH]** **我们的第一项洞见是：力矩信号应当融入解码器，而非编码器。** 正如 HSIC 分析 [9] 与消融（ablation）实验（第 4.1 节）所验证的，解码器侧融合能够在动作生成阶段将力矩与其他本体状态信号（如关节角度）对齐。这一接入位置充分利用了解码器对细粒度变化的更高敏感度——这在富含接触的场景中至关重要（例如区分图 1(a) 中的插头插接失败与成功）。

- **人工逐句核对结论**：逐句核对全部 3 句语义、引用与术语，确认与原文一致。核对细节：① 引用编号 `[9]`、节号 `Sec. 4.1`（译“第 4.1 节”）与图号 `Figure 1(a)`（译“图 1(a)”）均完整保留；② 核心术语 `ablation` 首次出现按规范标注双语“消融（ablation）”，`proprioceptive` 统一译为“本体状态”，`decoder / encoder` 统一译为“解码器 / 编码器”；③ 复核修订：初稿将 “a failed vs. successful plug” 译为“插入失败与成功”，复核时修订为“插头插接失败与成功”，更贴合 `plug` 的物理指代且语义自然。

### 抽检段 2（原编号 `PAIR:10`）

> **[EN]** In summary, our contributions are: (1) We propose a systematic design space for torque-aware VLA modeling, spanning where and how torque is integrated (Figure 1(c)). (2) We find that decoder-side, single-token torque history yields the best proprioceptive alignment and performance. (3) We introduce a unified action–torque diffusion model that enables anticipatory learning through torque prediction. (4) We demonstrate significant performance gains on contact-rich manipulation tasks across models and embodiments.

**[ZH]** 综上所述，本文的贡献如下：(1) 我们提出了一套系统的力矩感知 VLA 建模设计空间，涵盖力矩融合的位置与方式（图 1(c)）。(2) 我们发现解码器侧的单词元力矩历史能够实现最佳的本体状态对齐与任务性能。(3) 我们引入了一种统一的动作–力矩扩散模型，通过力矩预测实现具备前瞻性的学习。(4) 我们在跨模型与跨本体的富含接触操作任务上均展现出显著的性能提升。

- **人工逐句核对结论**：逐句核对总括句及编号 `(1)`–`(4)` 四项贡献，确认无漏译、误译或擅自增删。核对细节：① 全部编号 `(1)`–`(4)` 与图号 `Figure 1(c)`（译“图 1(c)”）精确保留；② 术语 `single-token` 译为“单词元”、`proprioceptive alignment` 译为“本体状态对齐”、`embodiments` 译为“本体”，与《17 术语表》及全文保持完全一致；③ `anticipatory learning` 译为“具备前瞻性的学习”，准确传达结合未来力矩预测的语义。无需修订。

### 抽检段 3（原编号 `PAIR:60`）

> **[EN]** For a revolute joint $j$ with axis $\hat{\boldsymbol{z}}_{j}$ and origin $\boldsymbol{p}_{j}$ (in the base frame):

**[ZH]** 对于旋转关节 $j$，设其在基座坐标系下的旋转轴单位向量为 $\hat{\boldsymbol{z}}_{j}$、关节原点位置为 $\boldsymbol{p}_{j}$，则有：

- **人工逐句核对结论**：逐句核对单句数学定义，确认行内 LaTeX 公式 `$j$`、`$\hat{\boldsymbol{z}}_{j}$`、`$\boldsymbol{p}_{j}$` 均 100% 原样保留；`base frame` 译为“基座坐标系”，与 B00 符号表中 $\{B\}$ 定义一致；`revolute joint` 译为“旋转关节”，`axis` 结合帽号 `\hat` 译为“旋转轴单位向量”，数学物理含义精确无歧义。无需修订。

### 抽检段 4（原编号 `PAIR:66`）

> **[EN]** **Arm columns 1:6.** Each column is computed using the revolute formula above. For clarity we show the symbolic structure:

**[ZH]** **机械臂第 1:6 列。** 每一列均按上述旋转关节公式计算。为清晰起见，下面给出其符号结构：

- **人工逐句核对结论**：逐句核对加粗小标题及后续两句，确认索引区间 `1:6`、`revolute formula`（旋转关节公式）、`symbolic structure`（符号结构）均准确对应，与上下文式 (5) 及式 (10) 衔接顺畅，无漏译或错译。无需修订。

### 抽检段 5（原编号 `PAIR:78`）

> **[EN]** To enable the model to simultaneously output future effort (torque) for supervision alongside action predictions, we expanded the dimension of the action input and output projection linear layer of the original model (Figure 5). When loading the pre-trained weights, we initialized the portion of the modified weight matrix corresponding to the original action output dimensions with the pre-trained values. The remaining weights, which correspond to the newly added dimensions for future effort prediction, were initialized using smaller values. This initialization strategy is designed to minimally affect the original pre-trained behavior initially, allowing the model to gradually learn the new prediction task during the finetuning process. The predicted future effort sequence has a length $H=50$ steps, matching the action chunk length. Figure 6 shows an example inference from the model trained on the Button Pushing task. The figure plots the model’s predicted future effort per frame against the corresponding ground truth for three selected axes, using an observation frame sampled from the task’s validation data as input.

**[ZH]** 为使模型在预测动作的同时输出未来力矩（effort）以施加监督，我们扩展了原始模型动作输入与输出线性投影层的维度（图 5）。在加载预训练权重时，修改后的权重矩阵中对应原始动作输出维度的部分直接使用预训练参数初始化，而对应新增未来力矩预测维度的其余权重则以较小数值初始化。这一初始化策略旨在训练初期尽可能小地扰动原始预训练行为，使模型能够在微调过程中逐步学会新的预测任务。预测的未来力矩序列长度为 $H=50$ 步，与动作块长度保持一致。图 6 展示了在按按钮任务上训练所得模型的一次推理示例：该图以任务验证集中采样的一帧观测作为输入，绘制了所选三个轴向上模型逐帧预测的未来力矩与对应真值（ground truth）的对比曲线。

- **人工逐句核对结论**：逐句核对全部 7 句实现细节，确认权重扩展与分块初始化逻辑准确无误。核对细节：① 数值与公式 `Figure 5`（图 5）、`$H=50$`、`Figure 6`（图 6）及“三个轴向”（three selected axes）全部完整保留；② 核心术语 `action chunk` 译为“动作块”、`ground truth` 首次以空格形式出现并标注双语“真值（ground truth）”，与《17 术语表》完全一致；③ `effort (torque)` 译为“力矩（effort）”，准确保留了工程接口中 `effort` 字段与物理力矩的对应关系。无需修订。
