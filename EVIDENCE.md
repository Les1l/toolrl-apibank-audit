# 数据核对清单｜ToolRL 公开权重外测

## 证据定位与复算范围

以科研归档根目录为起点。下文 E 代表 `toolrl-study/evidence/author1220/`，A 代表 `toolrl-study/author_eval/`，S 代表 E 下的 `scores/summary.json`。行号从 1 起，含空行。花括号表示分别读取两臂文件。原始档案留在本地，外部读者可用随包的 CSV 和 Python 脚本复算计数。文章、README 和面试稿共享以下台账。

- R54 为 `54_ToolRL作者权重配对外测与主线判断.md`，R58 为 `58_ToolRL协同交接.md`，R59 为 `59_双代理战略辩论_ToolRL终裁.md`。R59 第 7、9、13、17 行用于核对解释，计数回到原文与逐题标签。
- E 下 `results/files.sha` 第 1–16 行和 `scores/score.sha` 第 1–15 行所列文件逐个 SHA-256 校验通过。清单本身摘要分别为 `42cebd64b6132bcf8bb0084178f50ffcf59b2746a6742211cf15b02d940a8815`、`1655414bd88309e33bb17d98ae2472345117cd14ad00cbd039b769ab929687ed`，对应 E 的 `supplement/api_sequence.json` 第 4–5 行。
- API-Bank 两臂已核输入摘要、索引、文本摘要，使用归档评分逻辑重判并逐字段比对。另从原文重读调用，复核首条、任一、单条及完整序列相等性。BFCL 已核原文与映射文本、行序、题号并汇总 valid，未重跑 BFCL 判分。区间取历史归档，未重抽。
- 包内 `pairs.csv` 第 2–598、599–1195、1196–1792 行依次对应 API、原提示、显式必填。各条件 line 对应原始 JSONL 物理行。CSV 只含类别、参考工具名、位置、匿名组号、布尔标记与计数。无原文和参数值。

## 设置、主表和边界

| 断言或复算结果 | 一手定位与检查 |
|---|---|
| Qwen2.5-7B-Instruct 与 GRPO cold，模型修订号、上游评分实现 | A 下 base_source.json 第 2–3 行、model_source.json 第 1 行，R58 第 9、19 行。链接沿用归档，未联网核验 |
| RTX 4090、BF16、vLLM 0.11.0、贪心、种子 1219、上下文 5,632、上限 1,024、批量 32 | E 下 results/{base,author}-start.json 第 3–27、30–37 行，A 下 evaluate.py 第 65–74 行。顺序及分进程见 R54 第 91 行 |
| 每条件 597 行，1,791 对，3,582 份首答 | E 下 results/{base,author}-{apibank,original,explicit}.jsonl 各第 1–597 行。两臂各三份，BFCL 复用开发题。R54 第 90 行，R58 第 9 行 |
| 原分 344→385，53 得 12 失，净 41，41/597 × 100 ≈ 6.87 个百分点 | S 第 3032–3043 行，E 下 scores/{base,author}-api.scores.jsonl 第 1–597 行 |
| 427 组、5,000 次、95% 描述区间 [4.25, 9.44] 个百分点 | S 第 10–15、3034、3046–3049 行，A 下 score_pair.py 第 62–90 行，R54 第 13–15、92 行 |
| L1 399 行 259→295，39/3；L2 67 行 28→39，12/1；L3 131 行 57→51，2/8 | S 第 3722–3733、3835–3846、3945–3956 行。原始配对行分别为 1–399、400–466、467–597。得减失为 +36、+11、−6 |
| 严格 9→359，350/0；补闭合后 70→359，292/3 | S 第 3055–3066、3078–3089 行。A 下 apibank/score.py 第 53–127 行定义原判、严格、仅在末尾补标签。净差 +350、+289 |
| 事后首条 381→384，19/16；任一 384→385，17/16；单条 289→359，78/8 | E 下 supplement/api_sequence.json 第 24–47 行。A 下 api_sequence.py 第 29–41、73–94 行。净差 +3、+1、+70。中文五行和 README 完整函数逐条对照首条标记 |
| 92→25，70 = 3 + 67；单条新增中 64/78 底座首条已对 | 首条减单条，即 381−289、384−359。E 下 supplement/api_mix.json 第 5348–5356 行，R59 第 7 行 |
| GetUserToken 104 行，原分 31→75，45/1，首条 71→75，单条 6→51 | E 下 supplement/api_mix.json 第 1699–1735 行。总表减该组得其余 493 行 313→310、310→309、283→308，R58 第 21–26 行 |
| 67 工具等权 −0.05、+6.53 个百分点 | E 下 supplement/api_mix.json 第 6–8、5241–5251、5281–5287 行。各工具净增除以该工具行数，再等权平均乘 100 |
| 原分新增中 36 行底座首条对，27 改单条，9 仍两条，4 序列相同 | E 下 supplement/api_mix.json 第 5318–5333 行，R54 第 61 行。CSV 筛 base_score=0、author_score=1、base_first=1，再查 author_count 和 same_calls |
| 实例之分块、参数及名称变化 | E 下 results/{base,author}-apibank.jsonl 与 scores/{base,author}-api.scores.jsonl 同取第 19、53、87 行。依次涉及 GetUserToken 和 QueryMeeting、AddAgenda、ModifyMeeting 与 GetUserToken。CSV 对应第 20、54、88 行 |
| L3 共 50 组，全步原分 4→1，单条 0→1 | E 下 supplement/chain_scored.json 第 2–8、22 行起的 paths，supplement/api_sequence.json 第 833–844、882–892 行。按每组所有行均通过复算。给定历史见 R54 第 70 行 |
| BFCL 负例 338，未解出调用 209→229、211→232，补集误调 129→109、127→106 | S 第 17–35、1524–1536 行。E 下 scores/{base,author}-{original,explicit}.scores.jsonl 第 1–597 行按题号对齐 toolrl-study/dev.jsonl 第 1–597 行，分类见 A 下 score_pair.py 第 92–118 行 |
| 正例 256，173→191、180→191；仅查调用 3，均 3→3 | S 第 232–244、1739–1751、552–564、2059–2071 行。分母 256+338+3=597 |
| 原提示去最大负例组余 210，未解析 138→140，误调 72→70；去最大正例组余 217，155→170 | S 第 53–64、268–279 行。338−210=128，误调净减贡献 (129−109)−(72−70)=18。R54 第 38–40 行 |
| 预定与事后、提示约束、未执行、开发集、检查点和训练边界 | R54 第 3、44–57、68、88–92 行，R58 第 9–19、28 行。工程建议与面试中的下一步均为提议 |

## 逐工具索引

下表行号对应 E 下 supplement/api_mix.json 的 by_target 各对象，从工具名到 single 指标结束。逐项对照 CSV 计算的样本量、原分、首条和单条两臂计数。顺序与中文附表一致。

| 参考工具 | 归档行号 | CSV 复算 |
|---|---:|---|
| GetUserToken | 1699–1735 | 一致 |
| RecordHealthData | 3454–3490 | 一致 |
| EmergencyKnowledge | 1309–1345 | 一致 |
| DeleteAccount | 724–760 | 一致 |
| QueryRegistration | 3194–3230 | 一致 |
| QueryStock | 3389–3425 | 一致 |
| AddAgenda | 74–110 | 一致 |
| Calculator | 464–500 | 一致 |
| LikeCount | 1959–1995 | 一致 |
| ModifyRegistration | 2284–2320 | 一致 |
| OpenBankAccount | 2544–2580 | 一致 |
| CancelRegistration | 529–565 | 一致 |
| QueryBalance | 2934–2970 | 一致 |
| AppointmentRegistration | 334–370 | 一致 |
| SymptomSearch | 3779–3815 | 一致 |
| QueryHistoryToday | 3064–3100 | 一致 |
| TravelStatus | 4039–4075 | 一致 |
| AddMeeting | 204–240 | 一致 |
| Geocoding | 1504–1540 | 一致 |
| GetWeatherForCoordinates | 1764–1800 | 一致 |
| QueryMeeting | 3129–3165 | 一致 |
| ModifyReminder | 2349–2385 | 一致 |
| BookHotel | 399–435 | 一致 |
| DocumentQA | 1179–1215 | 一致 |
| ForgotPassword | 1439–1475 | 一致 |
| DeleteAgenda | 789–825 | 一致 |
| GetToday | 1634–1670 | 一致 |
| RegisterUser | 3519–3555 | 一致 |
| AddReminder | 269–305 | 一致 |
| EmailReminder | 1244–1280 | 一致 |
| ModifyAlarm | 2089–2125 | 一致 |
| ModifyMeeting | 2154–2190 | 一致 |
| ModifyPassword | 2219–2255 | 一致 |
| QueryHealthData | 2999–3035 | 一致 |
| AccountInfo | 9–45 | 一致 |
| AddAlarm | 139–175 | 一致 |
| CancelTimedSwitch | 594–630 | 一致 |
| ClothingRecommendation | 659–695 | 一致 |
| DeleteAlarm | 854–890 | 一致 |
| Dictionary | 1114–1150 | 一致 |
| FlightSearch | 1374–1410 | 一致 |
| GetOccupationSalary | 1569–1605 | 一致 |
| HotelAvailability | 1829–1865 | 一致 |
| MovieRecommendations | 2414–2450 | 一致 |
| NearbyRestaurants | 2479–2515 | 一致 |
| OrganizationMembers | 2609–2645 | 一致 |
| PersonalInfoUpdate | 2674–2710 | 一致 |
| QueryScene | 3324–3360 | 一致 |
| TaxCalculator | 3844–3880 | 一致 |
| UserMoviePreferences | 4104–4140 | 一致 |
| UserPosts | 4169–4205 | 一致 |
| UserWatchedMovies | 4234–4270 | 一致 |
| QueryReminder | 3259–3295 | 一致 |
| Translate | 3974–4010 | 一致 |
| DeleteMeeting | 919–955 | 一致 |
| DeleteScene | 1049–1085 | 一致 |
| ModifyAgenda | 2024–2060 | 一致 |
| PlayMusic | 2739–2775 | 一致 |
| TimedSwitch | 3909–3945 | 一致 |
| DeleteReminder | 984–1020 | 一致 |
| QueryAlarm | 2869–2905 | 一致 |
| ImageCaption | 1894–1930 | 一致 |
| QueryAgenda | 2804–2840 | 一致 |
| SearchEngine | 3584–3620 | 一致 |
| SendEmail | 3649–3685 | 一致 |
| SpeechRecognition | 3714–3750 | 一致 |
| Wiki | 4299–4335 | 一致 |

## 查新确认（是否已被抢先）

**检索日期为 2026-12-20。** 本节为 T1B 联网补查。前文“未联网核验”指 T1A 的本地核数阶段。以下将能从公开代码读出的规则、前人做过的评测和本次配对观察分开判断。

**结论**　在本轮能核验的公开材料中，未找到先前报告同一组 ToolRL 7B 公开权重配对结果的来源。已有明确先例讨论格式与正确性的区别、API-Bank 复现设置、解析失败及分层表现。不能声称首创这些概念或首次发现评分器的读取规则。也不能从检索未命中推出全球首发。

### 具体查了什么

- 官方仓库用 GitHub REST API 拉取全状态 Issues、评论与 PR，扫描标题、正文和评论，重点回读相关线程。检索词包括 `API-Bank`、`API Bank`、`GetUserToken`、`first call`、`first tool call`、`last tool call`、`multiple calls`、`parser`、`parsing`、`tool frequency`、`多次调用`、`首条`、`偏斜`、`提取`。另查 `"ToolRL" "API-Bank" "last" evaluation extraction multiple calls site:github.com`。
- 学术与社区检索包括 `"ToolRL" "GetUserToken" API-Bank`、`"ToolRL" API-Bank "first call" parser evaluation multiple tool calls`、`site:arxiv.org "ToolRL" "API-Bank" reproduction MATCH`、`"ToolRL" "API-Bank" parser first tool call evaluation bias GetUserToken frequency multiple calls`、`"eOLdGbXT6t" reviews weaknesses ToolRL review comments`、`site:huggingface.co ToolRL grpo cold discussions API-Bank`、`"ToolRL" API-Bank replication parser site:reddit.com`。审稿归档另查 `XML-tag`、`format reward`、`single tool call`、`API-Bank level` 等。
- 中文检索包括 `site:zhihu.com ToolRL 复现 API-Bank 评测`、`site:zhuanlan.zhihu.com "ToolRL" 奖励设计`、`site:blog.csdn.net ToolRL 复现 API-Bank 评分`、`site:juejin.cn "ToolRL" 工具调用`、`"ToolRL" "API-Bank" 复现 评测 脚本 多次调用`、`"ToolRL" "GetUserToken" 评分 偏斜 首条 site:zhihu.com OR site:csdn.net OR site:juejin.cn`。

### 官方仓库与社区核查

| 公开来源 | 看到的内容及与本文的关系 |
|---|---|
| [全部 Issues](https://api.github.com/repos/qiancheng0/ToolRL/issues?state=all&per_page=100)、[评论第一页](https://api.github.com/repos/qiancheng0/ToolRL/issues/comments?per_page=100&page=1)、[第二页](https://api.github.com/repos/qiancheng0/ToolRL/issues/comments?per_page=100&page=2) | 本次快照 53 个 Issue、123 条评论。未命中 GetUserToken 集中度或首条与末块配对翻转报告。计数会随仓库更新变化。 |
| [全部 PR](https://api.github.com/repos/qiancheng0/ToolRL/pulls?state=all&per_page=100)、[仓库元数据](https://api.github.com/repos/qiancheng0/ToolRL)、[Discussions](https://github.com/qiancheng0/ToolRL/discussions) | PR 返回空列表。has_discussions 为 false，讨论接口返回 410。只能确认当时未启用，无法推断历史。 |
| [generate.py 第 91–99 行](https://github.com/qiancheng0/ToolRL/blob/8cee13ec0ca72f0461da372a93a6fd8140dbb840/benchmarks/API-Bank/generate.py#L91-L99)、[evaluate.py 第 47–68 行](https://github.com/qiancheng0/ToolRL/blob/8cee13ec0ca72f0461da372a93a6fd8140dbb840/benchmarks/API-Bank/evaluate.py#L47-L68) | 直接核对固定提交。取最后一个开标签后的片段、按行读候选、匹配即停止，这些规则已公开。代码本身没有报告规则在本轮两臂造成多少翻转。 |
| [#10 输出格式](https://github.com/qiancheng0/ToolRL/issues/10#issuecomment-2895204374)、[#15 API-Bank 提示](https://github.com/qiancheng0/ToolRL/issues/15#issuecomment-2960214691)、[#27 评测脚本](https://github.com/qiancheng0/ToolRL/issues/27#issuecomment-3093183478) | 分别涉及训练生成中的 EOS 解析、处理后的数据与训练模板、公开评测入口。 |
| [#31 温度](https://github.com/qiancheng0/ToolRL/issues/31#issuecomment-3151683499)、[#44 调用与终态](https://github.com/qiancheng0/ToolRL/issues/44#issuecomment-3411551541)、[#45 复现与选点](https://github.com/qiancheng0/ToolRL/issues/45#issuecomment-3398387228)、[#50 BFCL 基线](https://github.com/qiancheng0/ToolRL/issues/50) | 已讨论评测温度、逐步参数正确与最终答案的区别、验证集选点和基线差异。#45 的提问针对 3B，不能直接用来解释本轮 7B 的分差。 |
| [Hugging Face 模型讨论](https://huggingface.co/emrecanacikgoz/Qwen2.5-7B-Instruct-ToolRL-grpo-cold/discussions)、[讨论接口](https://huggingface.co/api/models/emrecanacikgoz/Qwen2.5-7B-Instruct-ToolRL-grpo-cold/discussions)、[论文社区](https://huggingface.co/papers/2504.13958) | 该权重讨论接口返回 0 个主题。论文社区可见作者发布代码与模型入口、自动推荐等，未定位到同项拆解。 |
| [Datawhale 中文复现](https://datawhalechina.github.io/agentic-rl-lab/experiments/toolrl/)、[英文版](https://datawhalechina.github.io/agentic-rl-lab/en/experiments/toolrl/) | 最接近的中文教学材料。介绍格式奖励与细粒度正确性，复现实验使用自留测试和 BFCL v4 Non-Live，未给出本文 API-Bank 逐工具配对表。中英文按同一工作计。 |
| 知乎、CSDN、掘金、Reddit | 上列站点限定检索未定位能核实同项发现的原帖。中文站点结果混有无关页面，不把无关链接列为先例。站内未索引、登录可见及已删除内容不在覆盖范围。 |

### 审稿与论文的重叠程度

- [ToolRL 正式版表 2](https://proceedings.neurips.cc/paper_files/paper/2025/file/97c5b2707228e7e3fb67e4ecc2e0e607-Paper-Conference.pdf#page=6)已经呈现总体与 L3 方向不同，原文也区分格式与正确性奖励。两点都应归于已有工作。
- [OpenReview 论坛](https://openreview.net/forum?id=eOLdGbXT6t)直接读取遇到浏览器验证。经[公开 NeurIPS 审稿归档](https://huggingface.co/datasets/Alina0796/neurips-2025-reviews/tree/main/data/full)核对 metadata.zip 中的标题和论坛 ID，再检索 review.zip 内 `review/review/eOLdGbXT6t_review.json`。共 17 条记录，含正式审稿 [GVnGwBXybr](https://openreview.net/forum?id=eOLdGbXT6t&noteId=GVnGwBXybr)、[MlmxA8aDG4](https://openreview.net/forum?id=eOLdGbXT6t&noteId=MlmxA8aDG4)、[l2KSE6jPke](https://openreview.net/forum?id=eOLdGbXT6t&noteId=l2KSE6jPke)、[116fGkS1CS](https://openreview.net/forum?id=eOLdGbXT6t&noteId=116fGkS1CS)。这些深链按归档 rid 构造，未直接验证论坛页面。
- 作者答辩中，[模板比较](https://openreview.net/forum?id=eOLdGbXT6t&noteId=pB2gz1QhFe)与[显式调用机制](https://openreview.net/forum?id=eOLdGbXT6t&noteId=o7NwYS00BB)讨论原生工具调用和 XML 模板，[格式奖励与解析一致性](https://openreview.net/forum?id=eOLdGbXT6t&noteId=2yKpif2QjW)涉及正确解析的前提。归档未检出 GetUserToken 偏斜或固定输出首条、末块、单条的配对比较。归档快照可能遗漏后续回复。
- **同一基准最接近的复现**为 [MATCH 表 1、表 2 和表 5](https://arxiv.org/html/2609.20082v1)。有 ToolRL 的 API-Bank 分层结果、奖励消融和跨底座比较。未见在同一批作者公开权重输出上按参考工具和读取规则交叉统计翻转。
- **诊断方法最接近的工作**为 [AgentRobustBench 的早期版本，附录 I 与案例](https://arxiv.org/html/2605.11928v1)。它比较解析方式，区分没有可读调用与调用内容错误，案例也出现 GetUserToken。该工具在案例中出现不能证明它主导 ToolRL 原分净增。另见[更新版本入口](https://arxiv.org/abs/2605.11928)。
- [BACAM](https://arxiv.org/html/2610.04966v1)使用 ToolRL 作为工具专家，研究多轮交互中的模型合并。已有外部使用 ToolRL 的先例，不能将使用公开模型本身当作贡献。

### 本文可以主张的增量

1. **同批回答换判据。** 在相同的 597 行输入上保留原分 +41，并列事后首条 +3、恰好单条 +70。区分原始结果和探索性重读，给出得失方向。
2. **逐工具核对净增。** GetUserToken 贡献 +44，其余 493 行合计 −3。去掉该工具后，单条命中仍为 +25。这个组合同时限制了“全是选工具能力提升”和“全部由高频工具解释”两种推断。
3. **用配对反例限制解释。** 原评分 53 个新增命中里，36 个底座首条已对，4 个连调用顺序和参数都相同。结合第 19 行结构示意与脱敏逐行标签，读者可以复算计数。原文未发布，外部读者无法仅用标签重新验证参数内容。

以上数字沿用本清单前半部的一手核对结果。适合将文章定位为公开权重的配对评测复盘。查新只覆盖本次检索和可访问版本，未对所有引用论文、论坛历史版本或未索引内容做穷尽审查。
