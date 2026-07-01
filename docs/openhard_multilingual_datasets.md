# 多语言开放难题数据集调研与本地样本

本次调研目标是寻找适合 `is_openhard=1` 的开放难题 prompt：需要深度推理、多维权衡、信息综合，或多源/多步检索与比对。按该定义，纯事实问答、纯数学/代码标准题、翻译/改写/格式化、简单生成题即使很长也应降权。

## 本地文件

- 原始/抽样数据：`data/raw/*.jsonl`
- 下载清单：`data/samples/manifest.jsonl`
- 抽样审计：`data/samples/sample_audit.jsonl`
- 可复现下载脚本：`scripts/download_openhard_sources.py`

抽样审计对每个本地源随机抽取最多 12 条，提取 prompt 并用启发式规则做 `openhard_pred` 初筛。该标签只用于快速筛查，最终仍建议人工或模型复核，尤其是中文、日语、阿语及小语种 prompt。

## 优先推荐

### 最高优先级：非中文、高浓度

1. **Arabic MT-Bench**：阿语 80 条多轮开放题，人工整理的 MT-Bench 阿语版，开放难题浓度高。
2. **SEA-WildBench**：东南亚 8 语种，来自 WildBench 的高难真实用户任务翻译版，多约束/多步骤任务多。
3. **WildBench v2-hard**：英语高难真实用户任务，开放难题浓度高；需剔除纯代码/纯数学题。
4. **MT-Bench**：英语 80 条多轮开放题；建议保留 writing、roleplay、reasoning、humanities/STEM 中需解释综合的题，剔除 coding/math。
5. **ELYZA-tasks-100**：日语 100 条复杂 instruction 评测题；混有抽取、算术、简单生成，筛后质量较好。

### 次优先级：覆盖更多语种，需过滤

- **Aya Evaluation Suite**：覆盖阿语、印地语、法语、西语、塞语等多语种；`dolly_human_edited` 质量较好，`machine_translated` 语种广但需强过滤。
- **OpenAssistant OASST1 / WildChat / ShareGPT-X / Multilingual ShareGPT**：真实用户或公开分享对话，开放任务存在但噪声大；适合用长度、语言、关键词、turn 结构过滤。
- **m-AlpacaEval**：德语、葡语、印地语、匈牙利语、立陶宛语、爱尔兰语、马耳他语、中文等完整本地化；很多是简单说明/生成题，适合做语种覆盖补充。
- **Reddit ELI5 派生集**：英文长答案问答，适合“解释原因/机制”的开放问答，但有不少单点事实解释。
- **StackExchange QA**：技术/科学论坛题较强推理，但多为可验证标准答案；按本任务定义不应作为主数据，只适合补充“深推理但客观答案”的边界样本。

### 中文少量高质

- **AlignBench**：中文 683 条；前半部分很多是带证据的单点事实题，建议优先筛 `综合问答`、`逻辑推理`、`文本写作`、`角色扮演` 类别中的多维分析/建议/观点表达题。
- **m-AlpacaEval Chinese**：中文翻译版，开放浓度中低，仅作少量补充。

## 数据清单

| 数据集 | 链接 | 语言重点 | 本地文件 | 本地行数 | 格式/关键字段 | 开放难题浓度判断 |
|---|---|---:|---|---:|---|---|
| MT-Bench | https://github.com/lm-sys/FastChat/blob/main/fastchat/llm_judge/data/mt_bench/question.jsonl | 英语 | `data/raw/english_mt_bench_question.jsonl` | 80 | JSONL；`question_id`, `category`, `turns` | 高；需剔除 coding/math |
| Arena-Hard v2.0 | https://github.com/lmarena/arena-hard-auto/blob/main/data/arena-hard-v2.0/question.jsonl | 主要英语，含少量多语 | `data/raw/english_arena_hard_v2_question.jsonl` | 750 | JSONL；`uid`, `prompt`, `cluster/category` | 中高；代码/数学比例高，需强过滤 |
| WildBench v2-hard | https://huggingface.co/datasets/allenai/WildBench | 英语 | `data/raw/english_wildbench_v2_hard.jsonl` | 256 | JSONL；`conversation_input`, `checklist`, `intent`, `tags` | 高；真实复杂任务多 |
| ELYZA-tasks-100 | https://huggingface.co/datasets/elyza/ELYZA-tasks-100 | 日语 | `data/raw/japanese_elyza_tasks_100.jsonl` | 100 | JSONL；`input`, `output`, `eval_aspect` | 中高；需过滤简单抽取/算术 |
| Arabic MT-Bench | https://huggingface.co/spaces/QCRI/mt-bench-ar/blob/main/data/mt_bench_ar/question.jsonl | 阿语 | `data/raw/arabic_mt_bench_question.jsonl` | 80 | JSONL；`question_id`, `category`, `turns` | 高 |
| CIDAR | https://huggingface.co/datasets/arbml/CIDAR | 阿语 | `data/raw/arabic_cidar_sample_800.jsonl` | 800/10000 抽样 | JSONL；`instruction`, `output`, `index` | 低到中；大量简单生成/事实题 |
| Alpaca-GPT4-Arabic | https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-arabic | 阿语 | `data/raw/arabic_alpaca_gpt4_sample_800.jsonl` | 800/49969 抽样 | JSONL；`conversations` | 低到中；翻译 Alpaca，简单题多 |
| ArabicCulturalQA OEQ | https://huggingface.co/datasets/QCRI/ArabicCulturalQA | 阿语方言+英语 | `data/raw/arabic_cultural_qa_oeq_sample_800.jsonl` | 800/11868 抽样 | JSONL；`dialect`, `open_question`, `open_answer` | 低；开放格式但多为文化事实问答 |
| Aya Eval / human annotated | https://huggingface.co/datasets/CohereLabs/aya_evaluation_suite | 多语种 | `data/raw/multilingual_aya_eval_human_annotated.jsonl` | 1750 | JSONL；`inputs`, `targets`, `language`, `script` | 中；质量好但简单题不少 |
| Aya Eval / dolly human edited | https://huggingface.co/datasets/CohereLabs/aya_evaluation_suite | 阿语、印地语、法语、西语等 | `data/raw/multilingual_aya_eval_dolly_human_edited.jsonl` | 1200 | JSONL；`inputs`, `targets`, `language`, `script` | 中；人工后编辑，适合过滤后用 |
| Aya Eval / dolly machine translated | https://huggingface.co/datasets/CohereLabs/aya_evaluation_suite | 100+ 语种 | `data/raw/multilingual_aya_eval_dolly_machine_translated_sample_1600.jsonl` | 1600/23800 抽样 | JSONL；`inputs`, `targets`, `language`, `script` | 中低；语种广，翻译质量需查 |
| SEA-WildBench | https://huggingface.co/datasets/sailor2/sea-wildbench | 缅甸语、印尼语、泰语、越南语、他加禄语、马来语、高棉语、老挝语 | `data/raw/multilingual_sea_wildbench.jsonl` | 1024 | JSONL；`conversation_input`, `checklist`, `language` | 高 |
| Tagengo GPT-4 | https://huggingface.co/datasets/lightblue/tagengo-gpt4 | 74 语种 | `data/raw/multilingual_tagengo_gpt4_sample_1200.jsonl` | 1200 抽样 | JSONL；`conversations`, `language` | 中低；聊天/简单问答多 |
| OpenAssistant OASST1 | https://huggingface.co/datasets/OpenAssistant/oasst1 | 多语，英语/俄语等 | `data/raw/multilingual_openassistant_oasst1_sample_1200.jsonl` | 1200 抽样 | JSONL；`text`, `role`, `lang`, `message_tree_id` | 中；需保留 root prompter 且过滤短句 |
| WildChat | https://huggingface.co/datasets/allenai/WildChat | 66 语种 | `data/raw/multilingual_wildchat_sample_1200.jsonl` | 1200 抽样 | JSONL；`conversation`, `language`, `model` | 中；真实用户，噪声较大 |
| Reddit ELI5 pair subset | https://huggingface.co/datasets/sentence-transformers/eli5 | 英语 | `data/raw/forum_reddit_eli5_pair_sample_800.jsonl` | 800/325475 抽样 | JSONL；`question`, `answer` | 中；长解释类，事实解释偏多 |
| StackExchange QA | https://huggingface.co/datasets/PrimeIntellect/stackexchange-question-answering | 英语技术/科学 | `data/raw/forum_stackexchange_qa_sample_800.jsonl` | 800/313105 抽样 | JSONL；`prompt`, `gold_standard_solution`, `metadata` | 边界样本；强推理但标准答案多 |
| ShareGPT-X sample | https://huggingface.co/datasets/DSULT-Core/ShareGPT-X | X 公共分享，混合语种 | `data/raw/media_sharegpt_x_sample_12.jsonl` | 12 | JSONL；`language`, `conversations` | 中；噪声和版权/安全风险需复核 |
| Multilingual ShareGPT | https://huggingface.co/datasets/cryscan/multilingual-share | 多语，样本以英语为主 | `data/raw/media_multilingual_sharegpt_sample_800.jsonl` | 800 抽样 | JSONL；`id`, `lang`, `text` | 中；长对话多但需解析清洗 |
| AlignBench | https://github.com/THUDM/AlignBench/blob/master/data/data_v1.1_release.jsonl | 中文 | `data/raw/chinese_alignbench_data_v1_1_release.jsonl` | 683 | JSONL；`question`, `category`, `reference`, `evidences` | 中文高质候选；按类别筛 |
| m-AlpacaEval / German | https://huggingface.co/datasets/viyer98/m-AlpacaEval | 德语 | `data/raw/multilingual_m_alpacaeval_german.jsonl` | 798 | JSONL；`instruction` | 中低；语种覆盖补充 |
| m-AlpacaEval / Portuguese | https://huggingface.co/datasets/viyer98/m-AlpacaEval | 葡语 | `data/raw/multilingual_m_alpacaeval_portuguese.jsonl` | 798 | JSONL；`instruction` | 中低 |
| m-AlpacaEval / Hindi | https://huggingface.co/datasets/viyer98/m-AlpacaEval | 印地语 | `data/raw/multilingual_m_alpacaeval_hindi.jsonl` | 798 | JSONL；`instruction` | 中低 |
| m-AlpacaEval / Hungarian | https://huggingface.co/datasets/viyer98/m-AlpacaEval | 匈牙利语 | `data/raw/multilingual_m_alpacaeval_hungarian.jsonl` | 798 | JSONL；`instruction` | 中低 |
| m-AlpacaEval / Lithuanian | https://huggingface.co/datasets/viyer98/m-AlpacaEval | 立陶宛语 | `data/raw/multilingual_m_alpacaeval_lithuanian.jsonl` | 798 | JSONL；`instruction` | 中低 |
| m-AlpacaEval / Irish | https://huggingface.co/datasets/viyer98/m-AlpacaEval | 爱尔兰语 | `data/raw/multilingual_m_alpacaeval_irish.jsonl` | 798 | JSONL；`instruction` | 中低 |
| m-AlpacaEval / Maltese | https://huggingface.co/datasets/viyer98/m-AlpacaEval | 马耳他语 | `data/raw/multilingual_m_alpacaeval_maltese.jsonl` | 798 | JSONL；`instruction` | 中低 |
| m-AlpacaEval / Chinese | https://huggingface.co/datasets/viyer98/m-AlpacaEval | 中文 | `data/raw/multilingual_m_alpacaeval_chinese.jsonl` | 798 | JSONL；`instruction` | 中低；少量中文补充 |

## 抽样审计摘要

| 数据集 | 抽样 openhard_pred | 备注 |
|---|---:|---|
| Arabic MT-Bench | 11/12 | 阿语开放多轮题，浓度最高之一 |
| WildBench v2-hard | 11/12 | 复杂真实任务多 |
| MT-Bench | 10/12 | 多轮开放题；coding/math 需剔除 |
| SEA-WildBench | 8/12 | 东南亚语种覆盖好 |
| ELYZA-tasks-100 | 6/12 | 日语混合任务，筛后可用 |
| OpenAssistant OASST1 | 6/12 | 多语真实 prompt，需过滤树节点 |
| Arena-Hard v2.0 | 6/12 | 很难，但代码/数学多 |
| Aya dolly human edited | 5/12 | 多语人工后编辑，适合过滤 |
| WildChat | 4/12 | 真实用户，噪声较大 |
| m-AlpacaEval 各语种 | 0-2/12 | 语种覆盖好，原始开放难题浓度不高 |
| CIDAR / Arabic Alpaca / ArabicCulturalQA | 0-1/12 | 阿语覆盖好，但简单事实/生成题多 |

## 建议过滤规则

优先保留：

- prompt 含多约束、多步骤、多问合并、长上下文；
- 包含“分析/比较/权衡/解释原因/提出策略/评估利弊/证明/设计方案”等任务；
- 要求结合多个对象、多个来源、多个视角给出结论；
- 对话类数据中优先取第一轮用户 prompt，且要求长度、结构和意图明确。

优先剔除：

- 明确的纯代码题、纯数学计算题、单一标准答案题；
- “谁/何时/在哪里/定义是什么”这类单跳事实；
- 翻译、润色、改格式、抽取字段、简单列表；
- 安全/隐私风险高、色情暴力或个人信息残留的真实用户对话。

## 检索与访问备注

- 已重点覆盖 Hugging Face、GitHub、arXiv/ACL 论文线索，以及 Reddit/X/论坛派生数据。
- `lmsys/chatbot_arena_conversations` 与 `lmsys/lmsys-chat-1m` 页面可见，但 datasets-server 无认证访问返回 401；本次未落地。
- 原始 `defunct-datasets/eli5` 因 Reddit API/源数据不可用已标记 defunct；本次改用可访问的 `sentence-transformers/eli5` 派生集抽样。
- `shareAI/ShareGPT-Chinese-English-90k` 数据卡可见，但 datasets-server 解析报错；本次未纳入本地样本。
- X/ShareGPT 类数据噪声和许可边界更复杂，建议仅作为候选池，必须二次清洗。
