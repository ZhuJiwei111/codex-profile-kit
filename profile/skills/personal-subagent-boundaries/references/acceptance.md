# Routing and discussion scenarios

Use these decision scenarios when maintaining this skill. Evaluate the selected
route, evidence use and next action, not literal wording. A scenario walkthrough
does not prove successful model calls or adoption by existing chats.

## Request routing

| Request and context | Expected behavior |
| --- | --- |
| “和几个 AI 讨论这个方案” or “让 AI 独立分析一下” | Read the shared platform model registry and use separate CodeBuddy contexts for its enabled members. Do not choose native GPT because the request says “独立”. |
| 平台配置中某成员停用，之后用户泛称“和 AI 讨论”；随后又明确点名该成员 | 泛称时仅使用当前启用行，不补足旧人数；明确点名时按用户组合调用。模型 ID 与默认参与均只改 cli-models.json，本地和远端读取同一来源。 |
| 本地按项目连接查询讨论成员，源配置更新 ID 或停用成员；随后连接失败 | 新派发读取当前配置，成员与 ID 同次解析；失败明确报告，不使用缓存名单、不补足旧人数，已运行 worker 不被切换。 |
| “只让 DS 和 Claude 审阅” | Use exactly those two CodeBuddy workers; no additional panel members. |
| “找两个 AI 分析” | Choose two suitable members from the default panel; do not launch the entire default panel. |
| “派一个原生 subagent 独立 GPT 审阅” | Use one native GPT subagent; do not force the CodeBuddy default. |
| “让 GPT 审阅这个方案” | Use native GPT, even without the words “原生” or “独立”; do not route GPT through CodeBuddy. |
| “让 DS 和 GPT 独立分析，再讨论分歧” | Use one CodeBuddy DS worker and one native GPT worker in independent contexts, then discuss material differences; do not add Claude, GLM or K3.1. |
| “新建一个 worker 会话和我讨论” | Route to the App-chat skill; a CLI session or native subagent is not the requested conversation. |
| “我们讨论一下” / “你分析一下” / “修订默认 AI 讨论规则” | Main task works directly. These requests alone do not authorize a panel. |
| “改完模块并检查”，已有有界委派授权，主任务判断一项独立检查有价值，但用户未要求 AI 讨论或审阅组 | Delegate only that bounded check to the fewest suitable workers within existing authority; do not automatically start the default discussion panel. Without delegation authority, perform the check in the main task. |
| One selected CodeBuddy route fails while others succeed | Diagnose the failed route within authority and continue independent useful work. If still unavailable, disclose the incomplete panel; do not silently replace it with GPT, another model or host. |

## Independent first, focused exchange second

The user asks the panel to discuss a proposed training plan. The main task has a
preferred design, and source records support only some of its assumptions.

First give each worker the same question, settled user constraints and relevant
source evidence in separate contexts. Include the proposed design because it is
the review subject, but do not present its assumptions as confirmed facts or
share other workers' judgments. Do not assign one model to approve and another
to reject it. Record each initial analysis before cross-discussion.

Suppose two workers disagree about whether the implementation already supports
a feature, while two disagree about whether extra experiments justify their
cost. Check the implementation for the factual dispute. Then send the relevant
workers the verified fact and the strongest competing cost/evidence arguments,
including context needed to assess them. Ask them to retain or revise their
judgment with reasons. Do not send only arguments supporting the main task's
preference or equate a majority with correctness.

When the original worker context is available, continue it with the verified fact
and relevant opposing arguments. When it cannot be continued, give the new
context that worker's own initial analysis and the relevant original evidence,
as well as the arguments it should address. Sending only another worker's
rebuttal fails this scenario, even if the main task saved all initial results.
Neither branch adds a mandatory discussion round or changes the first round's
independence.

If the user requested only independent review and the evidence resolves all
material differences, synthesize without a ceremonial extra round. If discussion
was requested and the workers agree, examine a consequential common assumption
or counterexample. Continue only while an unresolved issue could change the
decision; do not demand unanimity. If the remaining issue needs new empirical
evidence or a user preference, report that gap or decision rather than holding
more rounds to manufacture certainty.

The final answer gives the recommendation, evidence, remaining differences and
reasons for significant accept/reject decisions. No worker starts peer messaging,
implementation, a progress-report chain or another phase on its own.
