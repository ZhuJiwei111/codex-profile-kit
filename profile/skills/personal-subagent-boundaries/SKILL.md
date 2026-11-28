---
name: personal-subagent-boundaries
description: Delegate bounded workers, including CodeBuddy AI discussion and independent analysis, DS execution workers, and explicitly requested native GPT review. Requests for 会话 or worker 会话 belong to personal-multiline-coordination. Not for ordinary main-chat discussion or recurring monitoring.
---

# Personal Subagent Boundaries

## Choose The Delegation Form

Use this skill when the assigning task owns user interaction and acceptance,
and a worker returns a bounded result. This includes managed GPT subagents and
non-interactive model CLI runs, local or remote. A CLI session ID or
resume capability does not make the worker a user-owned conversation.

## Route The User's Request

- “派出会话”, “新建会话”, and “worker 会话” mean a user-owned interactive GPT
  App chat. Route to [personal-multiline-coordination](../personal-multiline-coordination/SKILL.md).
  The conversation requirement takes precedence over worker; a persistent CLI
  session is not an App chat. Do not ask again when the request settles the form.
- “派出 subagent” or “让 worker 做完交回” without a requested conversation means
  a bounded assignment. For execution work, prefer DS workers through the platform-configured CLI; native
  GPT subagents are also available when suited to the task and authorized tools.
- “和 AI 讨论”, “让 AI 独立分析/审阅” and requests for several independent AI
  reviewers use CodeBuddy CLI workers. Unless the user specifies models or a
  count, read the enabled members from the [shared model registry](references/model-registry.md),
  each in an independent context. The platform registry owns model IDs and default panel
  membership; do not infer a fixed count or restore disabled members to fill it.
  Honor explicit models, combinations and counts; select unnamed participants
  from enabled rows to suit the task. This default applies only to the user's AI
  discussion or review request. Independently initiated delegation within existing
  authority uses the fewest suitable workers, not the default panel.
- Naming GPT as a requested worker model selects native GPT, not CodeBuddy,
  including the GPT member of a mixed-model assignment. “原生 subagent” also
  selects native GPT subagents; an App conversation request still follows the
  App-chat route. Generic “独立” alone does not select native GPT.
  Ordinary “我们讨论一下” or “你分析一下” stays with the main task;
  quoting or maintaining these rules does not launch a panel.
- Honor the user's explicit tool/model combination and do not add reviewers to
  it. Choose local or remote execution from the authoritative workspace, required
  tools and project conventions. Use that host's existing entrypoint; authentication
  and model configuration belong to the platform. Do not hardcode model versions
  or silently switch models, hosts or worker forms after failure. Diagnose and
  recover the authorized route where possible; report a remaining limitation
  without substituting native GPT or presenting a partial panel as complete.

Delegate only when requested or when an independent bounded line materially
improves speed, isolation, or review quality within existing delegation authority.

## Assignment And Acceptance

Perform small mechanical work directly. The scope and evidence boundaries below
apply to every worker form selected through the routing rules above; selection
adds no trial, approval or reporting step.

Give the worker the smallest useful context: goal, concrete deliverable, actual
`cwd`, stable input or revision, read boundary, exclusive write boundary, stop
condition, and expected evidence. Use the minimum useful `fork_turns` or a
curated packet. Independent reviewers start with their own context and necessary
source materials, without another reviewer's verdict or the main task's preferred
conclusion. When an existing design is the review subject, provide it and its
relevant rationale as claims to examine, not premises the reviewer must accept.
For research assignments, use the [research handoff rules](../personal-research-project/references/collaboration.md) to distinguish current decisions from historical reference configurations. For cleanup assignments, pass the actual retention and deletion authority. Use
[personal-temporary-work](../personal-temporary-work/SKILL.md) only for task-created
scratch; existing project materials follow the assigned project scope. For
research workspace cleanup, use the
[directory organization rules](../personal-research-project/references/project-layout.md#整理已有目录). Unclear
deletion does not block other independently authorized work.

Use one writer for intersecting mutation surfaces. A worker returns unresolved choices or authority gaps to the assigning task;
it does not ask the user independently, expand authority, touch another surface,
perform unassigned Git or external actions, or start an unassigned later phase.
A blocked part does not stop independent work that remains within the assignment. User-authorized remote write surfaces
explicitly included in the assignment remain within scope; they do not authorize
publication, messages, credentials or unrelated remote operations. Persistent App tasks and monitoring belong to their separate workflows.
Worktree creation inherits the global creation-and-location confirmation rule;
worker dispatch does not supply that confirmation. Pass the confirmed working
directory to the worker; missing worktree decisions return to the assigning task.
For App-chat worktree setup, use the
[coordination workflow](../personal-multiline-coordination/SKILL.md#worktree-selection-and-creation).

The main task owns scope, decisions, user interaction, intake, synthesis, and
the final verdict. Evaluate worker evidence; do not vote by worker count or
repeat the entire assignment after a sufficient handoff.

For an authorized review, choose evidence and any division of work around the
unresolved questions, with access to the relevant actual artifacts or original
records. Agreement on a shared summary does not independently verify its facts;
resolve a material evidence gap at its source rather than by adding reviewers.
When a judgment depends on inspecting an image, rendered page, or runnable
artifact, establish what the reviewer actually inspected or ran. A supplied
path or available tool alone does not establish that evidence; limit acceptance
to the supported claims and resolve any consequential gap through a capable route.

At the stop condition, require the result, changed paths, checks or source
anchors, omissions, and uncertainty. Unexpected overlap or missing authority
returns to the main task. Delivering the result does not authorize deleting its
evidence or archiving user-owned App chats. Runtime handles, task-created scratch
and persistent conversation lifecycle are separate cleanup scopes.

## Independent Analysis And Focused Discussion

For a requested panel, first obtain independent analyses using the same core
question, user constraints and necessary original evidence. Do not share other
workers' answers before they form their initial judgments or preassign who must
support or oppose the proposal. Preserve those initial results; complementary
specialist questions can follow without replacing independent judgment.

The main task checks the evidence and separates factual discrepancies, reasoning
disagreements and preference/resource tradeoffs. Resolve discoverable facts at
their source before turning them into debate. A shared summary or repeated model
agreement is not independent verification of the underlying facts.

For “独立分析/审阅”, synthesize the independent results and follow up on material
disagreements when needed. For “讨论/辩论/充分论证”, also test the consequential
arguments: give the relevant workers the strongest conflicting reasoning and
supporting evidence, with enough context to avoid selective quotation. Ask what
they retain or revise and why. For that exchange, continue each involved worker's
original context, or provide its own initial analysis and relevant original
evidence when starting a new context; saving the initial result alone does not
make it available to the worker. If they agree, examine a consequential shared
assumption or counterexample rather than manufacturing disagreement. Usually
start with one focused exchange; continue only for unresolved issues that could
change the decision, not to obtain unanimity or meet a round quota.

Synthesize a recommendation, evidence, material remaining differences and reasons
for accepting or rejecting proposals. Do not vote by model count or concatenate
reports. Missing evidence remains a gap; choices of goals, preferences or major
investment that require the user return to the user. The main task organizes
these bounded exchanges and closes them; workers do not start peer messaging,
ongoing progress reports or an autonomous discussion loop. Discussion does not
authorize implementation or expand the current task.

## Execution And Observation

Managed subagents use their native result and wait tools. Authorized
non-interactive CLI commands long enough to need detached observation use
`personal-long-job-supervisor:supervise-long-jobs`; supervise the actual command,
not a loop watching a chat. The assigning task consumes the result and accepts
actual artifacts. Completion events and exit codes do not establish acceptance.
Platform skills own connection, environment and CLI adaptation; the supervisor
owns command observation. This skill owns the bounded assignment and handoff.

When maintaining routing or discussion behavior, use the
[acceptance scenarios](references/acceptance.md); they are not a routine task checklist.
Read `references/source-notes.md` only when maintaining provenance.
