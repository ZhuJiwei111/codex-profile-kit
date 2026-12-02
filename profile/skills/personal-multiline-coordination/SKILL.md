---
name: personal-multiline-coordination
description: Create and coordinate user-owned interactive GPT App chats when the user requests a new conversation, 派出会话, or worker 会话. The word worker does not turn a requested chat into a subagent. Use also for multi-chat coordination; implicit use is limited to read-only ownership reconciliation.
---

# Personal Multiline Coordination

## Choose The Conversation Form

An actual request to create or dispatch a 会话, including “worker 会话” or
“GPT 会话”, means a separate GPT App chat the user can directly continue.
Use native chat tools; do not ask which form they meant or substitute a managed
subagent or non-interactive CLI session. Quoted examples and skill discussions
do not request creation. An explicit review/discussion conversation also uses
this workflow, preserving the user's model or reviewer choices.

A bounded GPT or CLI worker returning to its assigning task belongs to
[personal-subagent-boundaries](../personal-subagent-boundaries/SKILL.md), even
if its runtime retains a session ID. Without a requested App conversation,
AI discussion and independent review follow that skill's model/tool routing.

The new chat owns direct user discussion and acceptance within its assignment.
Respect an explicit phase boundary requiring discussion and the next instruction;
do not apply a bounded worker's no-user-questions rule. One interactive chat does
not require a multi-role coordination hierarchy.

## Roles And Authority

Record the assigned role: execution owner, authorized coordinator,
discussion/acceptance owner, or workflow reviewer. Roles do not select models.
Creating, observing or messaging a chat neither changes its authority nor enrolls
it in coordination. Only the user can change its role.

An authorized coordinator assigns complete tasks, priorities and existing shared
resources, resolves cross-task conflicts, and manages authorized task lifecycles.
Task owners independently implement, repair, validate, document, commit when
authorized, and close within their assignment. Internal milestones, ETA changes
and requests to keep advancing do not require renewed approval or step-by-step
direction. Intervene for an actual cross-task decision, conflict or necessary wake.

Keep infrastructure and container intake with their assigned maintenance owner;
scientific jobs, continuation and job events remain with their task owners.
Scientific discussion owns analysis/design and concrete experiment requests,
not scheduling or reminders. Reviewers and rule maintainers may inspect and
report within scope; their authorized edits or isolated checks do not grant
runtime, resource, claim or monitoring takeover or add an approval hop.

## Dispatch A Complete Task

Combine the goal, scope, key correctness constraints, delivery, assigned role and
authoritative entrypoints in one coherent assignment. Refer to existing records;
leave implementation choices with the owner rather than composing the task through
serial follow-ups. An exhaustive plan is unnecessary. For research handoffs, use
the [research collaboration rules](../personal-research-project/references/collaboration.md):
current user decisions override old cards, and external-action limits remain.

### Parallel Topic Discussions

For parallel topic discussions, first agree the shared premises and outline with
the user. Within authorized creation, prefer fresh chats with the outline, key
reasons and relevant source materials. Mark confirmed choices and open questions;
read original discussions as needed, not the entire history by default. Topic
chats discuss directly with the user. Keep shared direction and remaining topics
recoverable in existing records; handle real cross-topic conflicts when they arise.

### Native Creation

Discover `create_thread` and use its actual schema and approval flow. Remote work
from a local chat follows [Tencent execution](../personal-tencent-remote-execution/SKILL.md).
If native creation is unavailable, report the gap and check the Desktop instance,
host/project assignment and whether a fresh turn is needed. Obtain the user's
agreement before substituting another form; do not use shell/socket calls or a
CLI as a chat replacement. A returned `clientThreadId` is queued setup, not a
resolved `threadId`.

## Worktree Selection And Creation

Chat creation does not authorize a new worktree. Prefer a suitable existing
directory. If a new worktree is needed, obtain confirmation of both creation and
the proposed full path, explaining its purpose and repository. Reuse confirmation
only for that same worktree; ask only for a missing choice, not both again.

Inspect native creation/attachment schemas and ensure the target chat can use
the confirmed location before setup. `create_worktree` attaches to the calling
chat and changes its working directory; `create_thread`'s environment selector
alone cannot bind an arbitrary existing path. Use a supported target-chat
operation when available. If the tools cannot honor the location, explain the
limitation before creating anything. A suitable existing project directory may
be used directly.

## Records And Communication

Keep allocations, dependencies and cross-task decisions with the coordinator;
authority, execution facts, delivery and native pointers with the task owner;
continuing actions in the unified TODO; history in the journal; schedules in their
actual automation settings. Do not mirror progress into a second coordinator
ledger or require messages to keep it current. Read relevant changes at normal
work boundaries, without document-synchronization polling.

Messages inherit user authorization. Ordinary progress, completion, failure,
ETA, diagnostics and Git updates stay with their state owner and do not trigger
automatic messages or receipts. Explicit user notifications, necessary action
wakes and authorized key-delivery returns have distinct conditions below.

- Before arranging cross-chat returns or sending/handling notifications,
  amendments or receipts, read [communication](references/communication.md).
- For requested waiting, Goal handoff, succession or archival, read
  [waiting and lifecycle](references/lifecycle.md).

Save latest authority and unfinished requirements before compaction; resume from
current records. For an out-of-role request, the sender retains its pending action
and selects the correct owner; the recipient does not expand its work or start a
forwarding/approval loop.

## Resources, Acceptance And Adoption

Use the allocation owner's existing resource record. For Tencent availability
estimates and handback, use [resource management](../personal-tencent-remote-execution/SKILL.md#资源利用与保护).
Owners carry out agreed handoffs under existing authority; the coordinator resolves
competing requests or priority changes. Bounded implementation/review follows
personal-subagent-boundaries with exclusive write surfaces, proportionate acceptance
and the platform's current configuration. Preserve healthy workers; this skill
maintains no separate CLI/model defaults.

Follow the user's acceptance roles and the
[research evidence rules](../personal-research-project/references/execution-and-evidence.md).
Execution owners verify conditions, runtime correctness and deliverable integrity.
An assigned scientific discussion/acceptance owner checks key original evidence,
recalculates where useful, interprets results and designs follow-up work. Reuse
valid checks; neither summary-only acceptance nor replaying the entire execution
is required. Coordination and this division add no routine scientific approval
gate to already-authorized stages.

Source changes do not prove runtime adoption. Execution owners record actual
entrypoints and adopted/pending scope in their existing cards and switch at natural
boundaries. Do not hot-edit healthy jobs, require every old job to upgrade together,
repeat scientific acceptance or turn reviewers into operators.

Shared writes need rereading, precise atomic replacement and short exclusion only
for actual concurrency; never hold locks across compute or remote waits. With
standing commit/ordinary push authority, save checked increments promptly on the
authorized branch without force-push or rewriting others' history. A busy index,
failed push or differing commit IDs defers Git only, not all document editing.

When maintaining this skill, use the [communication scenarios](references/acceptance.md)
to check behavior; they are not a routine project checklist. Read
[source notes](references/source-notes.md) only for provenance maintenance.
