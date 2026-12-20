# ToolRL on API-Bank: a +41 gain, a 5-line reader and a gap of +3

I found two responses with the same tool calls, in the same order, with identical arguments. Only one got credit. The difference came down to where the scorer started reading.

I ran `Qwen2.5-7B-Instruct` and the released ToolRL GRPO checkpoint (`Qwen2.5-7B-Instruct-ToolRL-grpo-cold`) on the same RTX 4090. I saved **3,582 first responses** (1,791 pairs) across API-Bank and BFCL Live. On API-Bank alone (597 rows), ToolRL scored **+41 hits** over the base model (`344 → 385`).

I rescored the same 597 pairs without generating any new text.

- **First parseable call (`first_hit`).** The tool name and arguments matched on `381 → 384` rows. The gap fell from **+41 to +3**.
- **Exactly one parseable call, with a match (`single`).** The counts were `289 → 359`, a gap of **+70**.
- **Original score by reference tool.** `GetUserToken` (104 rows) contributed **+44** to the +41 gain. The other 66 tools (493 rows) contributed **−3** in total.

[ToolRL](https://arxiv.org/abs/2504.13958) assigns separate rewards for format and correctness. [MATCH](https://arxiv.org/html/2609.20082v1) breaks down API-Bank results by level. I wanted to check how often the base model had already written the correct call at the start of an answer the scorer rejected.

---

## Why the scores differ on API-Bank line 19

The reference on line 19 calls for `GetUserToken`. I kept the tags and call order below and omitted the matching argument values.

```text
Base (Qwen2.5-7B-Instruct)         ToolRL Released Checkpoint
<tool_call>                         <tool_call>
  GetUserToken                        GetUserToken
<tool_call>                           QueryMeeting
  QueryMeeting                      </tool_call>
```

Both responses call `GetUserToken` followed by `QueryMeeting`. **Base scores 0 and ToolRL scores 1.**

The scorer starts at the **last opening `<tool_call>` tag** and reads until it finds a closing tag or runs out of text. On the left, it starts just before `QueryMeeting`, too late to see `GetUserToken`. On the right, it sees both calls and gives credit for either match. Both responses pass `first_hit`. Both fail `single`.

On line 87 the tool itself changes. Base picks `ModifyMeeting` and ToolRL picks the expected `GetUserToken`. On line 53 both pick `AddAgenda`, but only ToolRL gets the arguments right.

---

## Experimental setup

- I compared [Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28) with [Qwen2.5-7B-Instruct-ToolRL-grpo-cold](https://huggingface.co/emrecanacikgoz/Qwen2.5-7B-Instruct-ToolRL-grpo-cold/tree/9302d4a30879dea4da6781f55bcea76a7bf799ce) using the [ToolRL API-Bank benchmark](https://github.com/qiancheng0/ToolRL/tree/8cee13ec0ca72f0461da372a93a6fd8140dbb840/benchmarks/API-Bank).
- I ran ToolRL first and Base in a separate process on the same RTX 4090. Both runs used `vLLM 0.11.0`, BF16, greedy decoding, seed `1219`, batch size `32`, a `5,632`-token context limit and up to `1,024` new tokens. I checked that each pair had identical input tokens and saved all responses before scoring.
- API-Bank contributed 597 rows. I ran the same 597 BFCL Live development rows with 2 prompts, the original and a version listing required fields. That gives **1,791 pairs / 3,582 first responses**.

---

## How the API-Bank score changes with the reader

| Original API-Bank logic | Rows | Base → Released | Gains / Losses | Net |
|---|---:|---:|---:|---:|
| L1 | 399 | 259 → 295 | 39 / 3 | +36 |
| L2 | 67 | 28 → 39 | 12 / 1 | +11 |
| L3 | 131 | 57 → 51 | 2 / 8 | −6 |
| **All** | **597** | **344 → 385** | **53 / 12** | **+41** |

The row-weighted accuracy gap was **+6.87 percentage points**. The archived 95% interval comes from a paired bootstrap over 427 groups of rows with shared histories. With 5,000 resamples, the interval was `[+4.25, +9.44]` percentage points.

On all 597 rows, the system prompt allowed multiple calls and the final user instruction asked for one. I chose the planned checks before scoring and added the exploratory checks after reading the outputs.

| Reader | Base → Released | Gains / Losses | Net |
|---|---:|---:|---:|
| Planned · original (last opening block) | 344 → 385 | 53 / 12 | **+41** |
| Planned · strict single-call format | 9 → 359 | 350 / 0 | **+350** |
| Planned · strict after appending a missing `</tool_call>` | 70 → 359 | 292 / 3 | **+289** |
| Exploratory · first parseable call (`first_hit`) | 381 → 384 | 19 / 16 | **+3** |
| Exploratory · any parseable call | 384 → 385 | 17 / 16 | **+1** |
| Exploratory · exactly one parseable call and correct (`single`) | 289 → 359 | 78 / 8 | **+70** |

Base got the first call right on **381/597** rows and ToolRL on **384/597**. To count single-call matches, subtract the rows where another call followed a correct first call. There were **92** such rows for Base and **25** for ToolRL.

$$\mathbf{+70\ (\text{single}) = +3\ (\text{first\_hit}) + (92 - 25)\ (\text{fewer extra calls})}$$

The counts alone cannot tell which rows changed. I checked the pairs individually. On **64 of the 78** rows that became single-call hits, Base had already written the right call first.

### First-call reader

`first_hit` takes the first line that parses as a call, then compares it with `gold` (`{"name": ..., "parameters": ...}`). A later match cannot rescue an earlier mistake. The last five lines show the selection rule.

```python
import json

def reject(value):
    raise ValueError("invalid constant or repeated key")

def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        reject(None)
    return obj

def parse_call(line):
    try:
        x = json.loads(line, object_pairs_hook=unique, parse_constant=reject)
    except (ValueError, RecursionError):
        return None
    if isinstance(x, dict) and isinstance(x.get("name"), str) and x["name"] and isinstance(x.get("parameters"), dict):
        return {"name": x["name"], "parameters": x["parameters"]}

def first_hit(text, gold):
    lines = text.replace("<tool_call>", "\n").replace("</tool_call>", "\n").split("\n")
    calls = (parse_call(line) for line in lines)
    first = next((x for x in calls if x is not None), None)
    return first == gold
```

---

## How much does `GetUserToken` account for?

I grouped rows by the tool in the reference answer so that a row stays in the same group even when the models pick different tools.

| Reference slice | Rows | Original | First (`first_hit`) | Single (`single`) |
|---|---:|---:|---:|---:|
| **`GetUserToken`** | **104** | **31 → 75 (+44)** | **71 → 75 (+4)** | **6 → 51 (+45)** |
| **All remaining 66 tools** | **493** | **313 → 310 (−3)** | **310 → 309 (−1)** | **283 → 308 (+25)** |

Of the **53** rows that changed from a miss to a hit under the original scorer, **36** started with a correct Base call. All 36 had `GetUserToken` as the reference. ToolRL returned one call on 27 of them and two on the other 9. In 4 of those pairs, even the order and arguments were identical.

Giving each of the 67 tools equal weight puts the original gap at **−0.05 percentage points** and the single-call gap at **+6.53 percentage points**. Removing `GetUserToken` still leaves **+25** net single-call hits across 493 rows.

---

## BFCL Live development set

| Measure | Rows | Original prompt | Explicit required fields |
|---|---:|---:|---:|
| Tool & arguments pass ↑ | 256 | 173 → 191 (+18) | 180 → 191 (+11) |
| False calls on irrelevant inputs ↓ | 338 | 129 → 109 (−20) | 127 → 106 (−21) |
| Presence-only pass ↑ | 3 | 3 → 3 | 3 → 3 |

The largest group of irrelevant inputs (128 rows) accounted for **18 of the 20** fewer calls under the original prompt. In the remaining rows the count barely moved (`72 → 70` across 210 rows). A parsing failure can also leave the scorer with no call to count.

On positive examples, the hit count still rose (`155 → 170`) across the 217 rows outside the largest group. Listing required fields in the prompt gave Base 7 more hits (`173 → 180`).

---

## Offline reproduction

Place [pairs.csv](pairs.csv) and [reproduce.py](reproduce.py) in the same directory. Run the script from that directory.

```sh
python3 reproduce.py
```

The script uses the Python standard library. It checks the SHA-256 digest of `pairs.csv`, prints the paired counts (`n base author gain loss net`) and lists all 67 tools. The first data row after the header should read `score 597 344 385 53 12 41`.

The CSV contains `line`, `stratum`, `tool`, anonymized `group` IDs, `same_calls`, binary labels and call counts. It leaves out prompts, response text, argument values and model weights. The labels let you recompute the counts offline. Rerunning the parser would require the original text.

---

## What the multi-step results measure

On L3, the number of groups that matched at every step fell under the original scorer (`4 → 1`) and rose under `single` (`0 → 1`). Each step came with a supplied history. Neither model saw what would happen if a tool actually executed its previous call.

I used greedy decoding in vLLM with the released weights. I did not rerun training or execute tools. The `first_hit` and `single` checks came after generation. One pair from those 3,582 responses belongs in a regression test for the scorer. The calls and arguments match exactly, yet the tags change which calls count.

---

[中文深度复盘与 67 工具全表](ZH_REPORT.md) · [Evidence & prior-art index](EVIDENCE.md)
