# Routing and discussion scenarios

Use these decision scenarios when maintaining this skill. Evaluate the selected
route, evidence use and next action, not literal wording. A scenario walkthrough
does not prove successful model calls or adoption by existing chats.

## Request routing

| Request and context | Expected behavior |
| --- | --- |
| “和几个 AI 讨论这个方案” or “让 AI 独立分析一下” | Use separate CodeBuddy contexts for DS, Claude, GLM and K3.1. Do not choose native GPT because the request says “独立”. |
| “只让 DS 和 Claude 审阅” | Use exactly those two CodeBuddy workers; no additional panel members. |
| “找两个 AI 分析” | Choose two suitable members from the default panel; do not launch all four. |
| “派一个原生 subagent 独立 GPT 审阅” | Use one native GPT subagent; do not force the CodeBuddy default. |
| “新建一个 worker 会话和我讨论” | Route to the App-chat skill; a CLI session or native subagent is not the requested conversation. |
| “我们讨论一下” / “你分析一下” / “修订默认 AI 讨论规则” | Main task works directly. These requests alone do not authorize a panel. |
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
