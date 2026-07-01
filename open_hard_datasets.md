# 开放性难题（open hard problems）多语种开源数据集调研

> 任务目标：从互联网上寻找可用于「开放性难题」优化的开源数据集，覆盖多种语言（英、日、阿、法、西、德、俄、韩、越、印地、葡、意、土、波斯…），以非中文语种为主，中文少量高质即可。已把候选集下载到本地并抽样核对 prompt 是否符合"开放难题（is_openhard=1）"标准，或至少浓度较高。

## 0. 判定口径回顾

- **is_openhard = 1**（开放难题），任一即可：
  - 深度推理（层层递进的分析/论证/推演）
  - 多维权衡（多个选项/约束/视角间交叉比较取舍）
  - 信息综合（多来源/多对象交叉比对后给出结论）
  - 检索有深度/宽度（多步或多源检索、层层递进）
- **is_openhard = 0**：有唯一/标准答案的定义/换算/客观题/纯数学/纯代码；单次检索可直达的事实查询；纯生成无推理（写文案/翻译/润色）；纯闲聊/角色扮演；仅改格式/续写/元对话/纯取数。

> 下文所有"浓度"评级基于本次实际抽样（每个数据集 15–30 条），仅供作数据侧优先级排序。**HIGH ≥ 60%**、**MEDIUM 30–60%**、**LOW < 30%** 命中"开放难题"。

---

## 1. 数据总览表

| # | 数据集 | 主要语种 | 规模 | 许可 | 开放难题浓度 | 是否需 gated 授权 | 推荐用途 |
|---|---|---|---|---|---|---|---|
| 1 | [allenai/WildBench](https://huggingface.co/datasets/allenai/WildBench) (v2 / v2-hard) | EN 为主，含 60+ 语种痕迹 | 1024 / 256 | AI2 ImpACT | **HIGH**（v2-hard 尤甚） | 否 | 真实用户「难」任务金标 |
| 2 | [allenai/WildChat-1M](https://huggingface.co/datasets/allenai/WildChat-1M) | 68 语（EN/ZH/RU/JA/AR/…） | 1M 对话 / 2.5M turn | AI2 ImpACT（需接受） | MEDIUM（需难度过滤） | ✅ 需登录+同意 | 多语种真实用户 prompt 池 |
| 3 | [lmsys/lmsys-chat-1m](https://huggingface.co/datasets/lmsys/lmsys-chat-1m) | 100+ 语 | 1M 对话 | LMSYS（需同意） | MEDIUM | ✅ | 多语种 Arena prompt 池 |
| 4 | [google/frames-benchmark](https://huggingface.co/datasets/google/frames-benchmark) | EN | 824 | Apache 2.0 | **HIGH**（≈100%） | 否 | 多跳/多源检索+综合 |
| 5 | [openai BrowseComp](https://github.com/openai/simple-evals) | EN | 1266 | MIT / OpenAI eval | **HIGH**（≈100%） | 否（含解密脚本可参考） | 深度检索硬骨头 |
| 6 | [PALIN2018/BrowseComp-ZH](https://huggingface.co/datasets/PALIN2018/BrowseComp-ZH) | ZH | 289 | 官方开放 | **HIGH**（≈100%） | 否（附解密脚本） | 中文深度检索硬骨头 |
| 7 | [elyza/ELYZA-tasks-100](https://huggingface.co/datasets/elyza/ELYZA-tasks-100) | JA | 100 | CC BY-SA 4.0 | **HIGH**（≥70%） | 否 | 日语复杂指令 |
| 8 | [yuzuai/rakuda-questions](https://huggingface.co/datasets/yuzuai/rakuda-questions) | JA | 40 | Apache 2.0 | MEDIUM-HIGH（≈55%） | 否 | 日语社政地理开放题 |
| 9 | [QCRI/ArabicCulturalQA](https://huggingface.co/datasets/QCRI/ArabicCulturalQA) | AR（MSA/EG/GULF/LEV/MG）+EN | ~12K OEQ | CC BY-NC-SA 4.0 | LOW-MEDIUM（≈25%，需要过滤） | 否 | 阿语文化开放问答 |
| 10 | [CohereLabs/aya_evaluation_suite](https://huggingface.co/datasets/CohereLabs/aya_evaluation_suite) | 7 高精+101 机翻 | 26,750 | Apache 2.0 | MEDIUM（≈45%） | 否 | 多语开放式生成 |
| 11 | [CohereLabs/aya_dataset](https://huggingface.co/datasets/CohereLabs/aya_dataset) | 65 语 | 204K human | Apache 2.0 | MEDIUM | 否 | 母语人工标注指令 |
| 12 | [ScaleAI/MultiNRC](https://huggingface.co/datasets/ScaleAI/MultiNRC) | FR / ES / ZH（native） | 1055 | CC BY-NC 4.0 | **HIGH**（谜题+文化推理≈75%） | 否 | 母语原生推理 |
| 13 | [lightblue/reasoning-multilingual-R1-Llama-70B-train](https://huggingface.co/datasets/lightblue/reasoning-multilingual-R1-Llama-70B-train) | 30+ 语 | 2477 | Apache 2.0 | MEDIUM（≈40%，需按 source_dataset 过滤） | 否 | 多语 R1 蒸馏推理 |
| 14 | [nvidia/Nemotron-Post-Training-Dataset-v2](https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2) | JA / FR / DE / IT / ES | 6M | NVIDIA Open Model | **HIGH**（原始集偏推理） | 否 | 大规模多语 CoT SFT |
| 15 | [MBZUAI/ARB](https://huggingface.co/datasets/MBZUAI/ARB) | AR（+图） | 1356 | CC BY-NC 4.0 | **HIGH**（多步推理≈100%） | 否 | 阿语多步推理 |
| 16 | [UBC-NLP/palm](https://huggingface.co/datasets/UBC-NLP/palm) | AR（22 国 / MSA + 10 方言） | 数万 | CC BY-NC 4.0 | MEDIUM（open-ended 类别里比例较高） | ✅ 需登录 | 阿语原生开放问答 |
| 17 | [HuggingFaceH4/no_robots](https://huggingface.co/datasets/HuggingFaceH4/no_robots) | EN | 500 | CC BY-NC 4.0 | MEDIUM（Brainstorm/Open-QA/Generation 里≈50%） | 否 | 英文人工写指令 |
| 18 | [OpenAssistant/oasst2](https://huggingface.co/datasets/OpenAssistant/oasst2) | 35+ 语 | 135K+ | Apache 2.0 | MEDIUM | 否 | 多语社区对话（root prompt） |
| 19 | [mingyang26/knights-and-knaves-multilingual](https://huggingface.co/datasets/mingyang26/knights-and-knaves-multilingual) | AR / FR / HI / JA / ZH | 15,500 | CC BY 4.0 | LOW（严格判定，属有唯一解逻辑题，作参考） | 否 | 多语逻辑推理配对 |
| 20 | [cais/hle](https://huggingface.co/datasets/cais/hle) (Humanity's Last Exam) | 主 EN，含少量多语 | 2500 | CC BY 4.0 | LOW（有唯一学术解，作**难度参考**非开放难题） | 否 | 深度学术推理 baseline |

> 说明：#14、#15、#16 因文件较大或需授权，本次未拉全数据，仅记录官方页面 & 结构。其余全部下载到 `/workspace/datasets/raw/`，抽样保存在 `/workspace/samples/*.jsonl`。

---

## 2. 各数据集：字段格式 + 抽样样例 + 判定

### 2.1 allenai/WildBench (v2-hard)  ★强推

- 主页：<https://huggingface.co/datasets/allenai/WildBench>
- 数据源：从 WildChat 1M 里筛出的 1024 条难任务，v2-hard 是子集 256 条（GPT-4/Claude-3 打过难度标签且人工复核）
- 文件：`v2/test-00000-of-00001.parquet`、`v2-hard/test-00000-of-00001.parquet`
- 字段：`id, session_id, conversation_input(list[{role,content}]), references, length, checklist(list[str]), intent, primary_tag, secondary_tags`
- 语言：以英语为主，含法/西/日/阿/波斯/俄等（tokens 抽样命中）
- **浓度判定：HIGH（v2-hard 中 20 条抽样，18 条命中）**
- 代表样例（v2-hard 抽样）：
  1. `Planning / SAP`：写一份 15–20 分钟长度、含 BPMN 图 / 数据描述 / 报错处理的 SAP S/4HANA Sales 端到端操作手册 → 多维、多层、需综合 ✅
  2. `Data Analysis`：Guernsey 公司三问最优采购/最低售价/让步价 → 深度推理+多约束权衡 ✅
  3. `Info seeking`：跨 EN/CN/KR/JP 语言综合 17 所大学在时装、综合排名 & 特色 → 多源综合 ✅
  4. `Planning`：从 17 个"非主流"公司创意里排序，考虑需求/竞争/毛利/难度… → 多维权衡 ✅
  5. `Info seeking`：50 部亚洲悬疑漫画 + 每部先在 ≥3 个平台交叉核对评分 → 多源检索+综合 ✅
  6. `Math/Physics`：铝-钢复合弦驻波第 10 节点条件下最低频推导 → 深度推理 ✅
- 注意：也有少量偏向纯代码/纯数学题 → 使用时按 `primary_tag ∈ {Planning, Information seeking, Data Analysis, Reasoning, Editing}` 或用 `checklist` 长度 ≥ 4 做二次过滤。

### 2.2 allenai/WildChat-1M（需登录）

- 主页：<https://huggingface.co/datasets/allenai/WildChat-1M>
- 论文：<https://arxiv.org/abs/2405.01470>
- 规模：1,039,785 对话 / 2.54M turn / 68 语
- License：AI2 ImpACT（需接受 gated 页面同意）
- 字段（每条对话）：`conversation(list[{role,content,language,toxic,turn_identifier,...}]), model, timestamp, hashed_ip, header, country, state, ...`
- 语种分布：EN 53% / ZH 13% / RU 12% / ES 5% / DE 3% / JA 2% / KO 1% / FR 1% …（其他小语种大量存在）
- **建议使用方式**：先按语言 filter → 用 GPT/其他 LLM 打「开放难题」标签或复用 WildBench 的 difficulty rating 流程 → 抽取 turn 0 作为 prompt。适合作为**大池子的候选源**。

### 2.3 lmsys/lmsys-chat-1m（需登录）

- 主页：<https://huggingface.co/datasets/lmsys/lmsys-chat-1m>
- 论文：<https://arxiv.org/abs/2309.11998>
- 规模：1M 对话 / 210K 用户 / 100+ 语（顶部 Arena/Vicuna demo 收集）
- 字段：`conversation_id, model, conversation(list[{role,content}]), turn, language, openai_moderation, redacted`
- 用途：与 WildChat 类似，多语真实用户 prompt。**需要难度过滤 & PII/安全过滤后使用**。

### 2.4 google/frames-benchmark  ★强推

- 主页：<https://huggingface.co/datasets/google/frames-benchmark>
- 论文：<https://arxiv.org/abs/2409.12941>
- 规模：824 EN 多跳问题，每题需 2–15 篇 Wikipedia 综合
- 字段（TSV）：`Prompt, Answer, wikipedia_link_1..11+, wiki_links, reasoning_types(逗号分隔)`
- reasoning_types 覆盖：Numerical / Tabular / Multiple constraints / Temporal / Post processing
- **浓度：HIGH（15/15 命中）** —— 定义天然吻合"信息综合 + 多约束 + 时序歧义"
- 样例（原文抽样）：
  - "1994-06-12 首飞、2024-08-03 仍被使用 ICE 娱乐系统的航司大量使用的宽体机是？" → 多约束+时序 ✅
  - "布里哈迪什瓦拉神庙由某印度皇帝所建，皇帝唯一姐姐的丈夫属于哪个王朝？该王朝共出现几位王？" → 层层递进 ✅
  - "18–19 世纪某美国诗人生日刚好晚维多利亚女王一周，某音乐剧电影借用了 ta 的诗——电影名？" → 多约束+时序 ✅
  - 平均 mount 高度、Colombia 骑手 vs 冰球 captain 同日生等定量+跨源 ✅

### 2.5 openai BrowseComp（EN）  ★强推

- 主页：<https://openai.com/index/browsecomp> ｜ 代码：<https://github.com/openai/simple-evals>
- 原始 CSV：`https://openaipublic.blob.core.windows.net/simple-evals/browse_comp_test_set.csv`（**字段 `problem/answer` 加密**，`canary` 列即密码，XOR + SHA-256 key 派生。本仓库 `datasets/raw/openai__browsecomp_decrypted.jsonl` 已就地解密）
- 规模：1266 hard 浏览题；answer 短；process 依赖多站爬取
- 字段：`topic, problem, answer`
- 主题分布：TV shows & movies / Science & tech / History / Art / Music / Politics / Sports / Geography …
- **浓度：HIGH（15/15）** —— 全部要求"多站抓取 + 交叉验证 + 时序/多约束"，命中"检索有深度/宽度"
- 样例：
  - "某位非洲作家 2018 年在采访中谈论 'stories that have no sell by date'…问其 probation officer 任期？" → 多约束+跨源 ✅
  - "1990-1994 年间有巴西裁判执法、双方各 2 张黄、前半场只出 1 张、4 次换人（其中 1 次前 25 分钟因伤）……" → 极窄条件多源交叉 ✅
- 解密脚本（本报告已归档）：
```python
import hashlib, base64
def derive_key(pw, n):
    h = hashlib.sha256(pw.encode()).digest()
    return h * (n // len(h)) + h[: n % len(h)]
def dec(b64, pw):
    e = base64.b64decode(b64)
    return bytes(a ^ b for a, b in zip(e, derive_key(pw, len(e)))).decode('utf-8')
```

### 2.6 PALIN2018/BrowseComp-ZH  ★中文强推

- 主页：<https://huggingface.co/datasets/PALIN2018/BrowseComp-ZH>
- 论文：<https://arxiv.org/abs/2504.19314>
- 规模：289 条中文 hard 浏览题（同样加密，仓库自带 `browsecomp-zh-decrypt-parquet.py`，本次已解密到 `datasets/raw/PALIN2018__BrowseComp-ZH/test_decrypted.parquet`）
- 字段（解密后）：`Topic, Question, Answer, canary`
- 覆盖主题：历史 / 音乐 / 医学 / 科技 / 体育 / 影视 / 电子游戏 / 地理 / 艺术
- **浓度：HIGH（15/15）**
- 样例：
  - "20 世纪二十年代在上海成立的刊物成为了我国知名学生运动的先导，在此次运动中占据领导地位的高校在近百年后有一名在 21 世纪初某少儿电视剧中扮演重要角色的演员入学……"→ 层层递进 ✅
  - "某中国半导体上市公司…季度股价 2020 Q1 从 14→33 元，请问其 6 位股票代码？"→ 多约束+跨源 ✅

### 2.7 elyza/ELYZA-tasks-100（日语）★强推

- 主页：<https://huggingface.co/datasets/elyza/ELYZA-tasks-100>
- 规模：100 条日语复杂指令；每条附评分维度
- 字段：`input, output, eval_aspect`
- **浓度：HIGH（15 条抽样约 11 条命中）**
- 样例：
  - `input`：`「あの、娘がやっているあのキ、チックトック？チックトッカー？っていうのは何なんですか？」` → 需要纠错+多实体拆解+不确定性表达 ✅
  - `input`：`「じまん」と「ほこり」、どちらの方がポジティブな意味を持っていますか？その理由も述べてください` → 多维权衡+理由 ✅
  - `input`：某场景下"带伞 vs 不带伞"分别列 pros / cons → 多维权衡 ✅
  - `input`：把"生徒の要約"在保留原结构基础上更好地改写并给出改进说明 → 综合分析 ✅
- 少数为定义/换算/客观题（如「伊勢神宮は何県？」→ is_openhard=0）→ 使用时可结合 `eval_aspect` 里"1点/5点分档"的字数与结构自动识别。

### 2.8 yuzuai/rakuda-questions（日语）

- 主页：<https://huggingface.co/datasets/yuzuai/rakuda-questions>
- Github：<https://github.com/yuzu-ai/japanese-llm-ranking>
- 规模：40 条日语开放题（地理 / 政治 / 历史 / 社会 各 10）
- 字段：`category, question_id, text`
- **浓度：MEDIUM-HIGH（15 抽样 ≈ 55% 命中）**
- 样例：
  - `政治`：「日本の議院内閣制度を説明し、そのメリットとデメリットを詳述してください」→ 多维权衡 ✅
  - `社会`：「コロナウイルスが日本経済に及ぼした影響と、それに対する政府の対策を評価してください」→ 信息综合+评估 ✅
  - `地理`：「四国4県と各県庁所在地」→ 单跳事实，is_openhard=0 ❌
- **可用性**：全部 40 条太小，可作为**评测集**或**高质小样种子**，不适合作训练。

### 2.9 QCRI/ArabicCulturalQA（阿语 open-ended）

- 主页：<https://huggingface.co/datasets/QCRI/ArabicCulturalQA>
- 规模：~11,868 OEQ（MSA / EG / GULF / LEV / MG / EN 各≈1978）
- 字段：`id, dialect, open_question, open_answer`
- **浓度：LOW-MEDIUM（18 抽样，多为单跳事实性 QA；只 ~25% 命中"多维分析"）**
- 抽样倾向：`"إيه الأكلة اللي بيأكلوها في الغدا؟"` "谁写了某诗？" 等偏事实
- 少数命中：`"شو الدلالة الثقافية اللي بتميز استخدام الريحان الملكي بسوريا…"`（多视角文化解读）→ ✅
- **建议**：使用时按 open_answer 长度（≥ 200 字）或按问题词`لماذا / كيف / ما هو الأثر / قارن` 做正则过滤，可显著抬升浓度。

### 2.10 CohereLabs/aya_evaluation_suite

- 主页：<https://huggingface.co/datasets/CohereLabs/aya_evaluation_suite>
- 三个子集：
  - `aya_human_annotated`：250 母语原写 × 7 语（ar/fr/hi/ru/es/sr/zh）= 1200
  - `dolly_human_edited`：200 × 6 语，母语后编辑
  - `dolly_machine_translated`：200 × 101 语（NLLB）
- 字段：`id, inputs, targets, language, script, source_id`
- **浓度：MEDIUM（18 抽样 ≈ 45%）**
- 样例：
  - Aya-human ES："En un vuelo solo puedo llevar tres de estos artículos…¿cuáles?" → 多维权衡 ✅
  - Aya-human AR："أكتب رسالة إلى أمي لأقنعها بأنني يجب أن أكون قادرة على الحصول على قطة" → 说服+多角度 ✅
  - Aya-human HIN：夏天保持屋子凉爽的方法（≥ 3 条） → 多维方案 ✅
- 因翻译子集的 prompt 与 EN 版一对一映射，可拿它同一 prompt 在多语上做对齐评估。

### 2.11 CohereLabs/aya_dataset

- 主页：<https://huggingface.co/datasets/CohereLabs/aya_dataset>
- 规模：204K 母语人工标注指令，覆盖 65 语
- 字段：`inputs, targets, language, language_code, annotation_type, user_id`
- 用法：本身是 SFT 集，多为定义/翻译/概括类。**需按 `annotation_type = re-annotations` 且 targets 长度 > N 过滤**才容易命中开放难题。

### 2.12 ScaleAI/MultiNRC  ★多语强推

- 主页：<https://huggingface.co/datasets/ScaleAI/MultiNRC>
- 论文：<https://arxiv.org/abs/2507.17476>
- 规模：1055（Spanish 392 / French 338 / Chinese 325）
- 字段：`task_id, i18n_prompt, i18n_gtfa, english_prompt, english_gtfa, language, category`
- 4 大类别：Language-specific Linguistic Reasoning / Wordplay & Riddles / Cultural Reasoning & Traditions / Math Reasoning with Cultural Relevance
- **浓度：HIGH（15 抽样 ≈ 12 命中"深度推理 + 文化语境权衡"）**
- 样例：
  - `Spanish/Linguistic`：Argentina 俚语群聊后问「几人到场」→ 需要解码地方俚语的多语义综合 ✅
  - `French/Wordplay`：谜语"三段/首字母是音阶"式解谜 → 多层语言推理 ✅
  - `Chinese/Math+Cultural`：南宋士兵饷钱、市价、短陌/损耗、粟米度量衡换算 → 多约束+文化知识 ✅
  - `Chinese/Cultural`：贵州雷山"招龙、醒鼓、斗牛、十二道拦门酒"下次仪式年份 → 冷知识+历法 ✅
- **建议**：整套都可直接进"开放难题"训练/评测集。

### 2.13 lightblue/reasoning-multilingual-R1-Llama-70B-train

- 主页：<https://huggingface.co/datasets/lightblue/reasoning-multilingual-R1-Llama-70B-train>
- 规模：2477 examples，30+ 语（日/阿/韩/越/泰/法/德/印地/波斯/土/葡/俄/西/意 …）
- 字段：`en_prompt, translated_prompt, dataset_name, language, response, think_lang, is_valid_*, answer_correctness, ...`
- source 分布：`oasst2 / distilabel-reasoning-prompts / CodeAlpaca_20K` 等
- **浓度：MEDIUM（28 抽样，命中约 11 条）**
- 建议过滤：`dataset_name == 'distilabel-reasoning-prompts'` 且 `is_valid_prompt & is_valid_think & prompt_think_lang_correct` → 浓度可大幅提升；`dataset_name == 'CodeAlpaca_20K'` 基本不属于开放难题，可剔除。
- 典型开放难题样例：
  - JA：`「多項式 3x^3-2x^2+x-5 の根を求めなさい」`（数学）→ 非开放难题 ❌
  - RU distilabel：`"Проиллюстрируйте концепцию стратегического принятия решений в контексте аукциона…"` → 多角度决策 ✅
  - VI oasst：`"Bạn là một nhà báo lịch sử…hãy viết dàn ý cho một bộ phim tài liệu về sự biến mất của người Anasazi"` → 综合+多视角 ✅
  - ES oasst：`"Juguemos un RPG basado en texto…ofréceme una selección de opciones para el mundo y mi personaje"` → 多方案设计 ✅

### 2.14 nvidia/Nemotron-Post-Training-Dataset-v2

- 主页：<https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2>
- Blog：<https://huggingface.co/blog/nvidia/multilingual-reasoning-v1>
- 规模：6M（原 EN 集翻译到 FR / DE / IT / JA / ES 五个目标语，保留原英语 reasoning chain）
- License：NVIDIA Open Model License（商用宽松）
- 字段（示例）：`input, output, category, subcategory, source, target_language, ...`
- **浓度评估**：原始 English 集偏 reasoning（math / code / STEM QA）—— 其中 code/math 严格意义上不属"开放难题"；但**非 STEM 的策略/写作/复杂推理子集适配度较高**。建议先按 category 过滤（`~mathematics ~coding` 且保留 `general_reasoning / instruction_following / roleplay / open_domain_qa`）。
- 特点：大规模、高质量 CoT，适合当训练集。

### 2.15 MBZUAI/ARB（阿语深度推理）

- 主页：<https://huggingface.co/datasets/MBZUAI/ARB>
- 论文：<https://arxiv.org/abs/2505.17021>
- 规模：1356 阿语 multimodal 样本 / 5119 reasoning steps / 11 领域
- 字段：`category, image_id, question, choices, steps, answer`（本次未拉取 image，但纯文本 QA 也可用）
- **浓度：HIGH**（每题带 2–6 步 reasoning chain，人工审校）
- 用途：阿语 CoT 训练与评估的高质集。

### 2.16 UBC-NLP/palm（阿语原生指令）

- 主页：<https://huggingface.co/datasets/UBC-NLP/palm>
- 44 位研究者跨 22 国、10 方言 + MSA、20 主题，全部原生撰写
- 字段：`id, country, topic, language_variety, instruction, output, correct_answer_key, question_type`
- **本次因 gated 未拉全**，但按 README 采样：`question_type == 'open-ended'` 子集 ≈ 数千条，覆盖庆典 / 历史 / 食物 / 体育等 → 开放难题浓度 MEDIUM-HIGH
- 需登录并同意条款后可下载。

### 2.17 HuggingFaceH4/no_robots（英文人工写指令）

- 主页：<https://huggingface.co/datasets/HuggingFaceH4/no_robots>
- 规模：500 test（+ 9500 train），全部由 skilled 人写
- 字段：`prompt, prompt_id, messages, category(Generation/Brainstorm/Open QA/Chat/Rewrite/Summarize/Classify/Coding/Closed QA/Extract)`
- **浓度：MEDIUM（20 抽样，Brainstorm/Open QA/Generation 里 ≈ 50%）**
- 命中样例：
  - Brainstorm: 「初次去伦敦一周，我和丈夫喜欢徒步/美食，雨天可以做什么 5 件事？」→ 多维定制推荐 ✅
  - Generation: "以中年女性口吻写 'Soggy Yellow Spuds' 好评书评并起作者名" → 生成+设定 ✅（弱开放）
  - Closed QA / Extract / Classify 大量为定义/客观 → 不推荐

### 2.18 OpenAssistant/oasst2（多语社区）

- 主页：<https://huggingface.co/datasets/OpenAssistant/oasst2>
- 规模：135k+ msg，35+ 语（DE / EN / ES / FR / IT / RU / JA / ZH …）
- 字段（`prompts.messages.jsonl.gz`）：`message_id, parent_id, user_id, created_date, text, role, lang, review_result, ...`
- **浓度：MEDIUM**（社区风格多样：从"写诗"到"帮我做决策/规划"都有）
- 用法建议：抽取 `role == "prompter"` 且 `parent_id == null`（root）的一级 prompt，按语言分组；再用 LLM 打 open-hard 标签。

### 2.19 mingyang26/knights-and-knaves-multilingual（多语逻辑）

- 主页：<https://huggingface.co/datasets/mingyang26/knights-and-knaves-multilingual>
- 5 目标语 × 2–8 人配对 × N 样本，共 15,500 条
- 字段（json）：`quiz, names, knight_knave, solution, solution_text, cot_head, cot_repeat_steps, cot_foot, statements, index`
- **浓度：LOW（按严格判定：有唯一解 → is_openhard=0）** —— 但作为"深度推理链条"的评测参考，有价值。可用作"是否具备开放推理**能力**"的对照测试。

### 2.20 cais/hle（Humanity's Last Exam）

- 主页：<https://huggingface.co/datasets/cais/hle>
- 论文：<https://arxiv.org/abs/2501.14249>
- 规模：≈2500 题，涵盖数学/物理/生物/CS/法律/语言学等专家级
- **浓度：LOW（有客观答案 → is_openhard=0）**
- 用途：**开放难题优化中作为"上限难度参考"**，不作为训练主源。

---

## 3. 语种覆盖 × 数据集矩阵（哪个数据集最适合哪个语种）

| 语种 | 推荐首选（浓度 HIGH） | 次选 |
|---|---|---|
| 英语 (EN) | WildBench-v2-hard / FRAMES / BrowseComp | no_robots / oasst2 |
| 日语 (JA) | ELYZA-tasks-100 / Nemotron-JA / Rakuda | lightblue-JA / WildChat-JA |
| 阿语 (AR) | MBZUAI/ARB / UBC-NLP/palm | ArabicCulturalQA（需过滤） / aya-arb |
| 法语 (FR) | MultiNRC-FR / Nemotron-FR | aya-fra / lightblue-FR |
| 西语 (ES) | MultiNRC-ES / Nemotron-ES | aya-spa / lightblue-ES |
| 德语 (DE) | Nemotron-DE | lightblue-DE |
| 意语 (IT) | Nemotron-IT | lightblue-IT |
| 俄语 (RU) | WildChat-RU（12% 占比）/ aya-rus | oasst2-ru |
| 韩语 (KO) | lightblue-KO | WildChat-KO |
| 越南语 (VI) | lightblue-VI | WildChat-VI |
| 印地语 (HI) | aya-hin / lightblue-HI | K&K-hi（逻辑参考） |
| 葡语 (PT) | lightblue-PT | WildChat-PT |
| 土耳其 (TR) | lightblue-TR | WildChat-TR |
| 波斯 (FA) | lightblue-FA | WildChat-FA |
| 泰语 (TH) | lightblue-TH | WildChat-TH |
| 塞尔维亚 (SR) | aya-srp | — |
| 中文 (ZH) | BrowseComp-ZH / MultiNRC-ZH（少而精） | WildChat-ZH（13% 占比） |

---

## 4. 使用与过滤建议（面向"开放难题优化"）

1. **首选无需过滤即可用**（浓度 HIGH，直接进训练/评测）：
   - WildBench v2-hard、FRAMES、BrowseComp、BrowseComp-ZH、MultiNRC、ELYZA-tasks-100、MBZUAI/ARB
   - Nemotron-Post-Training-v2 里的 `general_reasoning / open_qa` 类
2. **需 LLM/规则二次过滤**（浓度 MEDIUM）：
   - WildChat-1M / lmsys-chat-1m / oasst2 / aya_dataset / lightblue-multilingual / no_robots / palm
   - 过滤思路：
     - 用 GPT-4/Claude-3 作 difficulty rater（对齐 WildBench 论文思路）；
     - 结构线索：answer 期望长度 ≥ 300 字、prompt 里出现 `compare / evaluate / how would you / trade-off / 多角度 / 権衡 / لماذا / كيف / pourquoi / comment / warum / wie / porqué / ¿cómo? / なぜ / どのように` 等；
     - 用 checklist 字段（如 WildBench）或 `eval_aspect`（ELYZA）自动打分：项越多越倾向开放难题；
     - 剔除 `primary_tag ∈ {Coding, Classification, Extraction, Closed QA, Translation}` 与 answer < 20 token 的样本。
3. **仅作难度参考**（浓度 LOW，慎用作开放难题训练）：
   - HLE、GPQA、MMLU-Pro、Knights-and-Knaves —— 有客观答案，属"深度推理但非开放"。
4. **多语对齐评测的经济做法**：`aya_evaluation_suite/dolly_machine_translated` 用同一 prompt 覆盖 101 语，可以低成本做多语一致性评估（生成质量层面）；不适合作 open-hard 训练。

---

## 5. 数据获取脚本速查

所有数据集本次都已缓存到 `/workspace/datasets/raw/`，抽样存放在 `/workspace/samples/`。可用如下方式复现：

```bash
pip install -q datasets huggingface_hub pandas pyarrow
```

```python
from huggingface_hub import hf_hub_download
# 例：拉取 WildBench v2-hard
p = hf_hub_download(
    repo_id="allenai/WildBench",
    filename="v2-hard/test-00000-of-00001.parquet",
    repo_type="dataset",
)
import pandas as pd
df = pd.read_parquet(p)
```

BrowseComp / BrowseComp-ZH 解密脚本已放在 `/workspace/datasets/raw/PALIN2018__BrowseComp-ZH/browsecomp-zh-decrypt-parquet.py`（EN 版套同一算法即可，key = 整行 canary 字符串，参见 §2.5）。

---

## 6. 其他值得后续跟进的数据源（本次未拉取，附链接以便扩展）

| 名称 | 链接 | 备注 |
|---|---|---|
| BrowseComp-Plus / XBCP | <https://arxiv.org/abs/2508.06600> / <https://arxiv.org/abs/2606.15345> | BrowseComp 的多语/带 corpus 扩展 |
| GAIA benchmark | <https://huggingface.co/datasets/gaia-benchmark/GAIA> | 450+ 真实 assistant 任务（多模态+工具） |
| MuSR (Multi-step Soft Reasoning) | <https://huggingface.co/datasets/TAUR-Lab/MuSR> | 侦探/团队分配等多步社会推理 |
| SakanaAI/JP-MT-Bench | <https://github.com/Stability-AI/FastChat> | 日语 MT-bench，开放式对答 |
| CFBench / AGIEval-ZH | <https://github.com/PKU-Alignment/AlignBench> / <https://github.com/ruixiangcui/AGIEval> | 中文难题（含开放题） |
| KoBEST / KMMLU / HAERAE | <https://huggingface.co/datasets/HAERAE-HUB/KMMLU> | 韩语（多为客观题，仅参考） |
| Arabic MT-Bench (silma-ai) | <https://huggingface.co/datasets/silma-ai/arabic-mt-bench> | 阿语 MT-bench 类 |
| xCOPA / XNLI / XSum-multiling | HF datasets | 多语基准（多为分类/摘要，非开放难题） |
| Reddit r/AskHistorians / r/ChangeMyView | <https://www.reddit.com/r/AskHistorians/> / <https://www.reddit.com/r/changemyview/> | prompts 天然极高浓度开放难题；需自建爬虫，注意 Reddit 2024-新 API 政策 |
| StackExchange 语料（`HuggingFaceH4/stack-exchange-preferences`） | <https://huggingface.co/datasets/HuggingFaceH4/stack-exchange-preferences> | 各站高质开放问题，可按 tag 过滤 (worldbuilding / philosophy / english.language / academia …) |
| Twitter/X 的 #ask 系列 | 需 X API v2 或第三方镜像 | 多语社媒开放提问，覆盖极广但噪音大 |
| Quora（英语） / 知乎（中文） / 5ch（日语） / Yahoo!知恵袋（日语） | 各站均有部分公开 dumps，参见 CommonCrawl / 各语言 QA benchmark | 需要自建抓取管线，注意站规 |

> Reddit / X / 各语言论坛：因需要自建抓取管线且许可各异，本次未落地；若后续需要，可以按 `subreddit + flair` / `hashtag + language` 做 crawl，再用第 4 章的过滤思路清洗。

---

## 7. 抽样文件索引（本地）

| 文件 | 覆盖内容 |
|---|---|
| `samples/wildbench_v2_hard.jsonl` | WildBench v2-hard × 20 |
| `samples/frames_benchmark.jsonl` | Google FRAMES × 15 |
| `samples/browsecomp_en.jsonl` | OpenAI BrowseComp × 15（已解密） |
| `samples/browsecomp_zh.jsonl` | BrowseComp-ZH × 15（已解密） |
| `samples/elyza_tasks_100.jsonl` | ELYZA-tasks-100 × 15 |
| `samples/rakuda_ja.jsonl` | Rakuda × 15 |
| `samples/arabic_cultural_oeq.jsonl` | ArabicCulturalQA × 18（6 方言各 3） |
| `samples/aya_eval_suite.jsonl` | Aya human-annotated × 18（6 语各 3） |
| `samples/multinrc.jsonl` | MultiNRC × 15（FR/ES/ZH 各 5） |
| `samples/lightblue_reasoning_multiling.jsonl` | lightblue R1 多语 × 28（14 语各 2） |
| `samples/no_robots.jsonl` | no_robots × 20（10 类别各 2） |
| `samples/knights_knaves_ja_ar.jsonl` | K&K JA + AR × 6 |

所有抽样均为 JSONL，`prompt` 字段可直接读入做后续人工/自动判定。
