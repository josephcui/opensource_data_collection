# 开放性难题（is_openhard=1）多语种开源数据集调研

> 目标：为「开放性难题优化」收集多语种开源 prompt 数据。重点非中文语种（日语/英语/法语/西班牙语/阿拉伯语/印地语/俄语等），中文少量高质即可。
> 本文档所有候选均已 `get` 到本地抽样文件（见 `data/`），并按定义做了抽样人工判定（is_openhard 0/1）与「开放难题浓度」评估。

---

## 一、判定标准（复述，用于抽样打标）

**is_openhard = 1（开放难题）**，满足任一即可：
- **深度推理**：需层层递进的分析/论证/推演，没有现成答案可直接照搬。
- **多维权衡**：需在多个选项/约束/视角间交叉比较、取舍后综合判断。
- **信息综合**：需汇总并交叉比对多个来源/多个对象的信息后给出结论（而非罗列）。
- **检索有深度/宽度**：需多步或多源检索、层层递进或交叉比对才能回答。

**is_openhard = 0（非开放难题）**典型：
- 有唯一/标准答案（定义、换算、客观题、数学计算、代码题等），拿到答案直接作答。
- 单次检索即可直达的简单事实查询。
- 纯生成无推理（写文案/翻译/润色）、纯闲聊/角色扮演、仅改格式/续写/元对话/纯取数。

> ⚠️ **重要提醒（判 0，需回避的类型）**：多语种评测里常见的 **选择题（MCQ）** 基准——如 Global-PIQA、MMLU-ProX、Global-MMLU、各类 XNLI/XCOPA——虽然「多语种、看起来难」，但**有唯一标准答案属于客观题 → is_openhard=0**，本调研已排除或仅作反面标注，请勿误用。

---

## 二、抽样方法与可复现流程

由于多数数据集体量大、`load_dataset` 全量解析慢，本调研采用 HuggingFace **datasets-server REST API** 抽样落地（快、稳、免全量下载）：

```bash
# 抽样任意 HF 数据集的前 N 行到 data/
python3 analysis/sampler.py <dataset> [config] [split] [length]
# 例：
python3 analysis/sampler.py AmazonScience/mintaka ja test 12
python3 analysis/sampler.py mlfoundations-dev/stackexchange_philosophy
# 批量复现本调研全部样本：
python3 analysis/run_batch.py
# 查看所有样本的 prompt 概览：
python3 analysis/inspect.py
```

底层 API（可直接 curl）：
- 查配置/切分：`https://datasets-server.huggingface.co/splits?dataset=<name>`
- 取样本行：`https://datasets-server.huggingface.co/rows?dataset=<name>&config=<cfg>&split=<split>&offset=0&length=<n>`

本地样本：`data/*.json`（每个文件含 `dataset / config / split / features / rows`）。

---

## 三、汇总表（按开放难题浓度分级）

浓度分级：★★★=高（抽样多数判 1）；★★=中（需按字段/类型筛选后浓度高）；★=低（开放难题占比低，但可作大规模多语种挖掘源）。

| # | 数据集 | 平台/链接 | 语种 | 规模 | 主体格式(prompt字段) | 许可 | 开放难题浓度 | 本地样本 |
|---|--------|-----------|------|------|------|------|------|------|
| 1 | **stackexchange_philosophy** | [HF](https://huggingface.co/datasets/mlfoundations-dev/stackexchange_philosophy) | 英 | ~数万 | Q&A(`instruction`) | 见站点(CC BY-SA) | ★★★ | `data/mlfoundations-dev__stackexchange_philosophy.json` |
| 2 | **belnap-contested-questions** | [HF](https://huggingface.co/datasets/barissozudogru/belnap-contested-questions) | 英 | 110 | 争议命题(`proposition`) | 见卡片 | ★★★ | `data/barissozudogru__belnap-contested-questions.json` |
| 3 | **DeepResearch-9K** | [HF](https://huggingface.co/datasets/artillerywu/DeepResearch-9K) · [arXiv](https://arxiv.org/abs/2603.01152) | 英 | 9,000 | 深度检索题(`question`)+轨迹 | 见卡片 | ★★★(深度检索) | `data/artillerywu__DeepResearch-9K.json` |
| 4 | **Law-StackExchange** | [HF](https://huggingface.co/datasets/ymoslem/Law-StackExchange) | 英 | 24,370 | 法律Q&A(`question_title`+`question_body`) | CC BY-SA | ★★★~★★ | `data/ymoslem__Law-StackExchange.json` |
| 5 | **FanOutQA** | [HF](https://huggingface.co/datasets/zhuexe/fanoutqa) · [GitHub](https://github.com/zhudotexe/fanoutqa) · [ACL](https://aclanthology.org/2024.acl-short.2/) | 英 | 310(dev)/~1.5K | 多文档扇出多跳(`question`) | Apache-2.0 | ★★★(深度/宽度检索) | `data/zhudotexe__fanoutqa_dev.json` |
| 6 | **MuSiQue** | [HF](https://huggingface.co/datasets/dgslibisey/MuSiQue) · [GitHub](https://github.com/stonybrooknlp/musique) | 英 | ~25K | 2–4 跳(`question`) | CC BY 4.0 | ★★(深度检索,偏浅) | `data/dgslibisey__MuSiQue.json` |
| 7 | **JEMHopQA** | [HF](https://huggingface.co/datasets/sbintuitions/JEMHopQA) · [GitHub](https://github.com/aiishii/JEMHopQA) · [LREC24](http://www.lrec-conf.org/proceedings/lrec-coling-2024/pdf/2024.main-1.831.pdf) | **日** | 1,179 | 日语多跳(`question`) | 见卡片(CC BY-SA) | ★★(深度检索,2跳) | `data/sbintuitions__JEMHopQA.json` |
| 8 | **MultiNRC** | [HF](https://huggingface.co/datasets/ScaleAI/MultiNRC) · [arXiv](https://arxiv.org/abs/2507.17476) | **法/西**/中 | 数百 | 母语原生推理(`i18n_prompt`) | 见卡片 | ★★(母语难题,含谜题) | `data/ScaleAI__MultiNRC.json` |
| 9 | **M2Lingual** | [HF](https://huggingface.co/datasets/ServiceNow-AI/M2Lingual) · [arXiv](https://arxiv.org/abs/2406.16783) | **70 语** | 182K | 多轮指令(`evolved_user_prompt`/`conversation`) | 见卡片 | ★★(需按task筛) | `data/ServiceNow-AI__M2Lingual.json` |
| 10 | **oasst2 (OpenAssistant)** | [HF](https://huggingface.co/datasets/OpenAssistant/oasst2) | **35+语** | ~13.5万条消息 | 对话树(`text`,role=prompter) | Apache-2.0 | ★★(需按语种/意图筛) | `data/OpenAssistant__oasst2.json` |
| 11 | **Mintaka** | [HF](https://huggingface.co/datasets/AmazonScience/mintaka) · [GitHub](https://github.com/amazon-science/mintaka) | **9语**(含日/阿/法/印地) | 180K | 复杂QA(`question`) | CC BY 4.0 | ★(仅multihop/intersection子集) | `data/AmazonScience__mintaka__{ja,ar,fr,hi}.json` |
| 12 | **Tengentoppa-sft-reasoning-ja** | [HF](https://huggingface.co/datasets/DeL-TaiseiOzaki/Tengentoppa-sft-reasoning-ja) | **日** | 1,845 | 指令+推理(`instruction`) | 见卡片 | ★(混数学/代码,需筛) | `data/DeL-TaiseiOzaki__Tengentoppa-sft-reasoning-ja.json` |
| 13 | **CIDAR** | [HF](https://huggingface.co/datasets/arbml/CIDAR) · [ACL24](https://aclanthology.org/2024.findings-acl.764.pdf) | **阿** | 10,000 | 指令(`instruction`) | 见卡片(CC BY-NC) | ★(多为生成/语法,需筛) | `data/arbml__CIDAR.json` |
| 14 | **ArabicCulturalQA (OEQ)** | [HF](https://huggingface.co/datasets/QCRI/ArabicCulturalQA) · [arXiv](https://arxiv.org/abs/2510.24328) | **阿(5方言)** | — | 开放式(`open_question`) | 见卡片 | ★(文化事实为主) | `data/QCRI__ArabicCulturalQA.json` |
| 15 | **WildChat** | [HF](https://huggingface.co/datasets/allenai/WildChat) · [arXiv](https://arxiv.org/abs/2405.01470) | **66语** | 65万对话 | 真实用户对话(`conversation`) | AI2 ImpACT | ★(生成/代码为主,挖掘源) | `data/allenai__WildChat.json` |

> 中文来源：本调研按要求「中文少量高质」，未单列中文数据集；如需高质中文开放难题，建议从 **MultiNRC(中文子集)**、**oasst2(zh)** 中筛取（样本已含中文示例）。

---

## 四、逐数据集抽样判定（is_openhard 人工标注）

> 每条给出抽样 prompt（截断）与判定理由。完整样本见对应 `data/*.json`。

### 1. mlfoundations-dev/stackexchange_philosophy（英）— ★★★
- ✅1 "What would it mean to say that mathematics was invented vs discovered?" → 深度推理/多维权衡
- ✅1 "为何 Kierkegaard 被称为存在主义之父？Sartre/Camus 才是…（求论证）" → 深度推理
- ✅1 "在允许人有自由意志的前提下，国家可施加哪些不构成同类侵犯的惩罚？" → 多维权衡
- ✅1 "Objectivism 与 Ayn Rand 哲学是否等同？有何区别？" → 信息综合+推理
- ✅1 "必要条件与充分条件的逻辑区别？" → 深度推理（概念辨析）
- ❌0 "认为万物由四元素构成的观点叫什么？" → 定义题（唯一答案）
- **浓度评估**：抽样约 85% 判 1，纯开放难题浓度高。**首选（英语深度推理/思辨）**。

### 2. barissozudogru/belnap-contested-questions（英）— ★★★
- ✅1 "死刑是否应在任何情况下废除" / "娱乐用大麻是否应全国合法" / "最低时薪是否应涨到15美元" / "动物实验在医学研究中是否道德正当" …
- 全部为**争议命题**，需多维权衡+论证。以陈述句给出，用作 prompt 时改写为"是否/应否…，请论证"即可。
- **浓度评估**：≈100% 判 1，但仅 110 条，适合做高质评测种子。来源：Kialo/ProCon/经典哲学辩论。

### 3. artillerywu/DeepResearch-9K（英）— ★★★（深度检索）
- L1 ✅1(偏浅) "1970《Move》与1963《Méditerranée》的导演是否同国籍？" → 2 源检索比对
- L2 ✅1 "1970 年 Stuart Rosenberg 执导、Elliott Gould 主演、刻画纽约反主流文化的唯一好莱坞片是？" → 多约束交叉检索
- L3 ✅1 长链多跳（媒体集团合并→前高管→科技公司→动画工作室…） → 多步深度检索
- **浓度评估**：按「检索有深度/宽度」标准，L2/L3 基本判 1；L1 部分偏浅。整体 ★★★。附带检索轨迹+可验证答案，利于训练。

### 4. ymoslem/Law-StackExchange（英）— ★★★~★★
- ✅1 "为何'酒驾致事故'比'单纯酒驾'处罚重得多？" → 法理推理
- ❌0 "合同法中什么算 consideration（对价）？" → 定义题
- ✅1 "夏威夷能否通过合法途径脱离美国？" → 多维法律分析
- ✅1 未成年女儿被雇主低于最低工资支付，如何回应？ → 情境权衡
- **浓度评估**：约 55–65% 判 1（定义/事实类占一部分），可用 `score`/`tags` 进一步筛高质。

### 5. FanOutQA（英）— ★★★（深度/宽度检索）
- ✅1 "1998 MLB 选秀前五顺位各自的击球手（左/右）是？" → 需分别检索 5 个对象再汇总
- ✅1 "星战前传三部曲与后传三部曲各片的票房分别是多少？" → 多对象信息综合
- ✅1 "2019–2023 世界年度车奖得主分别是谁，各车高度（英寸）？" → 宽度检索+交叉比对
- ✅1 "面积最小的五个国家（位于最大洲）人口各是多少？" → 多步筛选+聚合
- **浓度评估**：扇出式多文档多跳，需聚合大量实体信息 → 几乎 100% 判 1，**浓度极高**。
- **获取法**（HF 行接口当前 500）：已从 GitHub 取 `fanout-final-dev.json`（310 条）落地；全量可 `pip install fanoutqa` 或克隆 GitHub。

### 6. dgslibisey/MuSiQue（英）— ★★
- ✅1(偏浅) "UHF 这部电影的发行公司的创始人是谁？" / "Learjet 60 制造商归哪家公司所有？" → 2–4 跳组合检索
- 每跳为单一事实、经组合而成 → 按「深度检索」判 1，但单跳偏浅。**浓度 ★★**。

### 7. sbintuitions/JEMHopQA（**日**）— ★★
- ✅1 "『仮面ライダー電王』と『あまちゃん』、放送回数が多いのはどちら？" → 2 源检索+比较
- ✅1 "孝明天皇が生涯過ごした都に前の都から遷都があった年は？" → compositional 组合检索
- 2 跳日语多跳，符合「深度检索」但偏浅。**日语可用的开放难题来源之一**。

### 8. ScaleAI/MultiNRC（**法/西**/中）— ★★
- ✅1(FR) 解释俚语 "celui qui me fera manger des calamars, il est pas encore né" → 文化+推理
- ✅1(ES) "Si el reino muere, el heredero no logrará ser coronado…¿Por qué?" → 逻辑推理谜题
- 母语原生撰写、且**仅保留 5 个顶级模型中≥3 个答错**的题 → 天然高难。含 4 类（本抽样多为 Wordplay & Riddles）。**浓度 ★★（谜题类有唯一答案，但需深推理）**。

### 9. ServiceNow-AI/M2Lingual（**70 语**）— ★★（需按 `task` 筛）
- ✅1(Igbo) 建筑施工规范涉及哪些工序、选地基材料要权衡承载/气候/… → 多维权衡
- ✅1(Kirghiz) 声音通过何种介质传播？材料类型起何作用？真空能否传声？为什么？ → 深度推理
- ❌0(Italian) "写一段描述波河的短文，以…开头" → 纯生成
- ❌0(Kannada) 半块 paratha 逐日减半，一周共吃多少？ → 数学计算
- **浓度评估**：约 30–40%；语种极广（含日/阿/波斯/信德/僧伽罗等）。建议按 `task` ∈ {commonsense, mlqa, 复杂 generic} + 长度过滤后使用。

### 10. OpenAssistant/oasst2（**35+ 语**）— ★★（筛 role=prompter）
- ✅1(es) "成为游戏开发者需要学习哪些东西，给出有序步骤" → 规划/多步（偏轻）
- ✅1(ru) 关于俄罗斯 IT 公司实习的多轮追问+纠错 → 信息综合
- ❌0(en) "蛋黄酱变稀了怎么补救" → 生活小窍门（偏事实）
- **浓度评估**：约 30–40%；真实人写、多语种、多轮。按 `lang` 取非英/非中，按意图筛。

### 11. AmazonScience/mintaka（**日/阿/法/印地** 等 9 语）— ★
- ❌0 大量 count/yesno/comparative："Jake Gyllenhaal 提名过几次奥斯卡" / "The Weeknd 和 Drake 谁年长" → 单/双事实
- ⚠️ 仅 `complexityType ∈ {intersection, multihop}` 子集接近开放难题。
- **浓度评估**：整体 ★（<30%）；价值在于**9 语平行**，可取 multihop/intersection 子集做多语种深检索题。

### 12. DeL-TaiseiOzaki/Tengentoppa-sft-reasoning-ja（**日**）— ★
- ✅1 "从建筑师角度，如何做到环境友好的可持续住宅设计，兼顾能效/社区特性/用户需求/地域文化/与自然共生？" → 多维权衡
- ❌0 大量数学计算、Python 代码题、概率计算 → 客观题/代码题
- **浓度评估**：约 20–30%，需剔除数学/代码。少量高质开放推理可用。

### 13. arbml/CIDAR（**阿**）— ★
- ✅1 "为什么想回收旧书的人应把书捐给图书馆？" / "如何确定 FAQ 问题的优先级？"
- ❌0 阿语语法造词、写 5 行诗、猜歌名 → 生成/语法
- **浓度评估**：约 20%；阿语文化对齐指令集，需筛推理类。

### 14. QCRI/ArabicCulturalQA（**阿, 5 方言**, OEQ）— ★
- ❌0 多为"Ardah 舞通常伴随什么""索马里知名传统菜之一是什么" → 文化单事实
- **浓度评估**：约 10–15%；价值在方言平行的开放式**格式**，但内容偏事实。

### 15. allenai/WildChat（**66 语**）— ★
- ❌0 多为"写一段很长的剧本/文章""角色扮演""代码约束" → 生成/代码
- ✅1 少量真实复杂咨询散落其中。
- **浓度评估**：约 15–25%；作为**大规模多语种真实 prompt 挖掘源**，需强过滤（长度+意图分类）。类似源还有 LMSYS-Chat-1M（[HF](https://huggingface.co/datasets/lmsys/lmsys-chat-1m)，154 语，需同意协议）。

---

## 五、结论与选型建议

**按「非中文 + 开放难题浓度高」排序的推荐：**

1. **英语纯开放难题（浓度最高）**：`stackexchange_philosophy` ★★★、`belnap-contested-questions` ★★★（思辨/多维权衡）、`Law-StackExchange` ★★★~★★（法理分析）。
2. **深度/宽度检索类（跨语种）**：`FanOutQA` ★★★、`DeepResearch-9K` ★★★（英）、`MuSiQue` ★★（英）、`JEMHopQA` ★★（**日**）、`Mintaka` multihop/intersection 子集（**9 语**）。
3. **母语原生难题（法/西等）**：`MultiNRC` ★★（法/西/中，天然高难）。
4. **广语种挖掘源（需筛）**：`M2Lingual`（70 语）、`oasst2`（35+ 语）、`WildChat`/`LMSYS-Chat-1M`（66/154 语）——按 `task`/`lang`/长度/意图过滤后浓度可显著提升。
5. **日语专项**：`JEMHopQA`（多跳，浓度中）+ `Tengentoppa-reasoning-ja`（筛掉数学/代码后取思辨类）。
6. **阿拉伯语专项**：`CIDAR` / `ArabicCulturalQA-OEQ`（浓度偏低，需筛推理/权衡类）。

**筛选建议（提高浓度的通用做法）**：
- 用题型/任务字段过滤（如 Mintaka 取 `complexityType`、M2Lingual 取 `task`、Law-SE 取高 `score`）。
- 长度阈值（开放难题 prompt 通常更长、含 "为什么/如何/权衡/比较/评估/论证" 等意图词，跨语种可用多语关键词表）。
- 用 LLM-as-judge 按本文第一节定义批量打 is_openhard，再取高分子集。

---

## 六、未落地/需授权的额外线索

| 数据集 | 链接 | 说明 | 状态 |
|--------|------|------|------|
| APTO-001/japanese-reasoning-dataset-sample | [HF](https://huggingface.co/datasets/APTO-001/japanese-reasoning-dataset-sample) | 日语推理合成集(含政治/法律/商业等题材标签) | 需授权(401)，样本未取 |
| KIALOPRIME | [DOI](https://doi.org/10.3233/faia240324) | 5,687 个 Kialo 辩论图,含 108 万论证关系 | 论文数据,需按仓库申请 |
| lmsys/lmsys-chat-1m | [HF](https://huggingface.co/datasets/lmsys/lmsys-chat-1m) | 154 语 100 万真实对话 | 需同意协议 |
| CohereForAI Aya Dataset/Collection | [HF](https://huggingface.co/datasets/CohereForAI/aya_dataset) | 65/114 语人工指令 | 已改名,可作广语种源 |
| ChangeMyView "Winning Arguments" | [ConvoKit](https://convokit.cornell.edu/documentation/winning.html) | 3,051 篇 CMV 辩论(delta 标注) | 英语高浓度论辩,ConvoKit 下载 |
| ELI5 / AskHistorians | [HF](https://huggingface.co/datasets/defunct-datasets/eli5) | 长答开放问答(AskHistorians 子集浓度高) | 原集已 defunct,用镜像/eli5_category |
| Global-PIQA / MMLU-ProX / Global-MMLU | [arXiv](https://arxiv.org/abs/2510.24081) 等 | 多语种**选择题** | ⚠️ 有唯一答案 → is_openhard=0，**反面示例，勿用** |

---

## 七、许可与合规提示

- StackExchange 系（philosophy/law）为 **CC BY-SA**，需署名+相同方式共享。
- Mintaka / MuSiQue 为 **CC BY 4.0**，FanOutQA / oasst2 / WildChat(部分) 为 **Apache-2.0 / AI2 ImpACT**。
- CIDAR 为 **CC BY-NC**（非商业）。
- 具体以各数据集卡片为准；商用前请逐一核对 License 字段。
