---
name: personal-multiline-coordination
description: Create and coordinate user-owned interactive GPT App chats when the user requests a new conversation, 派出会话, or worker 会话. The word worker does not turn a requested chat into a subagent. Use also for multi-chat coordination; implicit use is limited to read-only ownership reconciliation.
---

# Personal Multiline Coordination

## Choose The Conversation Form

For this user, a request to create or dispatch a 会话, including “worker 会话”
or “GPT 会话”, means a separate GPT App chat they can directly interact with.
The conversation requirement takes precedence over the word worker. Do not ask
which form they meant when these words already settle the choice. This convention
applies to actual creation requests, not quoted examples or discussions about skills.


Use this skill when the user wants a separate App conversation they can directly
continue, discuss decisions in, and assign later phases to. Create it with native
chat tools; a managed subagent or non-interactive CLI session is not a substitute.
A bounded GPT or CLI worker that returns results to its assigning task belongs
to [personal-subagent-boundaries](../personal-subagent-boundaries/SKILL.md), even
if its runtime retains a session ID. Without a requested App conversation,
AI discussion and independent review follow that skill's CodeBuddy default and
explicit native GPT exceptions. An explicit review/discussion conversation uses
this App-chat workflow. Preserve the user's explicit model or reviewer combination.

The new chat owns direct user discussion and acceptance within its assigned task.
If the user asks it to finish one phase, discuss, and await the next instruction,
it stops at that boundary. Do not apply a bounded worker's no-user-questions rule
to this interactive owner. One interactive chat does not require a multi-role
coordination hierarchy.

## Parallel Topic Discussions

When organizing parallel topic discussions, first agree the shared premises and
outline with the user. Within authorized chat creation, prefer fresh interactive
chats carrying the outline, key reasons and relevant source materials. Distinguish
confirmed choices from open questions; read related original discussion as needed
rather than routinely carrying or rereading the entire history. Topic chats
proceed in parallel and discuss their topics directly with the user.

Keep the shared direction and remaining topics recoverable in the existing
discussion or records. Handle outline changes and cross-topic conflicts when they
materially arise, using the existing authority and communication boundaries.

## Roles And Authority

Creating or observing a chat does not grant scheduling or execution ownership.
Record the role in the assignment: execution owner, authorized coordinator,
discussion/acceptance owner, or workflow reviewer. Roles do not select models;
honor the user's model choices without fixing a model to a role.
A reviewer observes actual use and reports defects without
operating the other chat's write surface or adding an approval hop.

When assigned coordination authority, root assigns complete tasks, priorities and existing shared resources, resolves
cross-task conflicts, and manages authorized task-chat lifecycles. Task owners
independently implement, execute, repair, validate, document, commit when authorized, and close
within the original task authority. ETA is a forecast, not a renewal quota.
After dispatch, internal implementation, diagnostics, validation and adoption
remain with that owner. A request to continue advancing the work does not turn
coordination into step-by-step direction or renew approval at each milestone.
Intervene for an actual cross-task decision, conflict or necessary wake below;
otherwise let the owner carry the complete assignment through.
For a user-authorized dispatch, combine the goal, scope, key correctness constraints,
delivery and authoritative entrypoints in one coherent assignment. Refer to existing
records rather than repeating every detail; leave implementation choices with the
owner. Do not send an initial fragment and continue composing the task through
follow-up messages. This does not require an exhaustive plan before dispatch.
Honor current scientific decisions and separately retained external-action boundaries. For research handoffs, use the [research collaboration rules](../personal-research-project/references/collaboration.md); an old card does not override a later user decision.

## Discover Task Creation

When the user authorizes a new App task, discover the native `create_thread`
tool first. Use the tool's actual schema and native approval flow. Remote
execution from a local chat follows the SSH workflow in
[personal-tencent-remote-execution](../personal-tencent-remote-execution/SKILL.md). Do not
substitute a shell/socket call, CLI run, or managed subagent for an App chat.
Explaining the difference is not permission to change the requested form; obtain
the user's agreement before any alternative. If absent, report the missing capability and check
the Desktop instance, host/project assignment, and whether a fresh turn is
needed. Treat `clientThreadId` as queued setup, not a resolved `threadId`.

## Worktree Selection And Creation

Chat creation does not authorize a new worktree. Prefer a suitable existing
working directory. If a new worktree is needed, present its purpose, repository
and proposed full path; obtain the user's confirmation of creation and that
specific location before setup. Reuse confirmation only for that same worktree;
a default location or another task's approval is not confirmation for a new one.
If only one of these choices is missing, ask only for the missing choice.

Check the native creation and attachment schemas before creating a worktree.
Verify that the target chat can use the confirmed location. `create_worktree`
attaches to the calling chat and changes its working directory. A child chat's
`create_thread` environment selector alone cannot bind an arbitrary existing path.
Use a target-chat operation that supports the agreed location when available.
If the available tools cannot honor it, explain the limitation before creating
anything. An existing project directory can be used directly when it fits the request.

## Ownership Boundaries

Assign infrastructure issues to the designated maintenance owner and scientific jobs,
continuation, acceptance and job events to their task owners. Keep container intake
with the assigned maintenance owner unless scope or concurrency warrants a split.
Owners maintain their own records. Escalate cross-task allocation or priority
conflicts to the authorized coordinator.

Messages do not grant authority, change roles or enroll chats in coordination.
Independent reviewers and rule maintainers stay outside the chain: authorized
inspection, code edits and isolated checks do not include runtime/claim/resource
or monitoring takeover. Only the user can change that role. Scientific discussion
owns analysis/design and concrete experiment requests, not scheduling or reminders.

## Shared State And Necessary Wakes

Use the project's existing resource arrangement for allocation, owner cards for
authority, delivery facts and native execution pointers, and the unified TODO for
continuing actions. Journals own consequential history; actual automation settings
own schedules. Coordination records hold allocations, dependencies and cross-task
decisions; task records hold execution facts. Do not mirror task progress into a
coordinator's table and then request messages to keep it current. Do not introduce
a second task ledger. Ordinary assignments, requests/returns, completion, failure, ETA,
diagnostics and Git updates go into their state owner without an automatic message.
The user-approved key-delivery return below is a separate, bounded permission.
Read relevant changes at normal work boundaries; do not add model polling for
routine document synchronization or duplicate state across several documents.

After dispatch, ordinary reminders, refinements and new ideas do not become messages
merely because they are useful, batched, or marked "no reply needed". Keep useful
suggestions in the current discussion or an appropriate existing record for result
review or future work. Do not repeatedly inspect the recipient to find the next
instruction to send, or repeatedly edit its input document and expect it to track
those changes. Design may evolve through authorized decisions, but suggestions and
document updates do not silently change the requirements of an already assigned
run. Make the applicable scope of a real change clear; preserve the conditions
actually used, without a new message queue, version ledger or polling obligation.

Within user-authorized messaging, send one short wake only when the directly
responsible recipient must take a specific action now and waiting for normal document reading would cause a real
blockage, resource conflict/danger or incorrect execution. Identify the action
and concrete consequence of waiting; a useful suggestion or possible improvement
alone does not meet this condition. Give the state pointer and immediate action
directly to that owner, without routing it through root for forwarding or approval.
Completion, failure or ETA change alone is not a reason;
no broadcasts, contract forwarding or routine receipt/"no reply needed" status traffic.
Apply this necessity test to amendments as well as wakes: identify the affected
assignment, what changes, and the concrete action and consequence that cannot wait
for a normal work boundary. Speculating that the owner might overlook an already
stated condition is not enough. A discovered omission may still need immediate
correction; do not wait for an error to occur or prohibit a necessary correction
because a message was already sent. Explicit user requests to dispatch or notify
remain actionable within their stated scope. Do not manufacture a separate
confirmation turn to verify an ordinary notification or handoff.

Recipients merge authorized, compatible amendments into the same execution line
at a safe boundary; arrival alone does not start another parallel task or require
stopping or rerunning healthy work. The user's direct instructions and confirmed
decisions take precedence over a coordinator's suggestions; recency alone does
not establish authority or adoption. Resolve a material conflict with the user
within the existing role, while continuing unaffected work. Act immediately on
actual risks where needed, and stop or redo only the affected work when justified
and authorized, without a fixed retry count. Record earlier results under their
actual conditions, not as though they used the amendment.

Receiving a message creates no automatic reply obligation or permission to send
one. Carry out authorized work and update its existing record; do not send
"received", "adopted" or running progress back to the sender. Reply only within
user-authorized messaging for a requested receipt, an actual decision or a
necessary wake. A sender's request to report back is not user authorization.
Normal progress and final replies to the user in the recipient's own chat are
not inter-chat receipts and remain appropriate.

For a user-requested notification, report delivery once the native tool accepts
it, without claiming adoption. Asking the recipient to read or continue does not
by itself require a receipt. If the user requests a receipt or verified execution
of a downstream action, confirm it from the corresponding reply or actual action.
Interrupt a supervisor wait only when handling
is needed now, the message remains unhandled, and there is current evidence of
that wait. Follow the supervisor skill's **Messages During A Wait**
procedure: release the wait as needed within this notification authority, then
verify handling. Use available replies/tool results to finish that confirmation;
do not treat a bounded-wait timeout as completion. That skill owns wait control; this skill owns native chat
messaging and observation. Do not add receipt files, polling or resident watchers.

Handle emergencies only on the affected authorized path. Batch ordinary work;
do not preempt the current task or expand closeout. Do not execute out-of-role
requests or start reply/approval loops: the sender retains their pending action
and selects the correct owner. Save latest authority and unfinished requirements
before compaction; resume from current records. External reviews deliver only as
agreed with the user and do not join ongoing progress traffic.

### Key Deliveries To A Discussion Chat

For the user's authorized discussion/execution split, the user permits one
substantive return notification for an agreed key delivery to its designated
discussion/acceptance chat. Carry the recipient, delivery boundary and this user
authorization in the assignment; a sender's own request for reports is insufficient.
Notify when evidence is ready for the requested review or a consequential decision
is needed, not for every checkpoint, process exit, repair, ETA or incremental result.
Save the delivery in its existing record first; send the evidence pointer, material
finding, consequential uncertainty and review/decision needed together. Ordinary
progress and suspicions still being checked stay with the execution owner unless
the recipient must act or decide now under the wake rule. Resolve what the owner
can before returning a result, rather than sending a suspicion, investigation
update and resolution separately. Do not resend it to obtain attention, an
acknowledgement or proof of adoption. Necessary corrections and urgent risks
still follow the wake rule; the single return is not a ban on those actions.
When correcting an earlier return, state which prior finding or value is replaced,
the corrected finding and its affected scope in plain language. A correction does
not silently replace the assignment or grant new authority.

Count returns by agreed delivery, not by worker or checkpoint. Where an existing
execution owner integrates a shared delivery, it sends the
consolidated return; contributors do not duplicate it. Independent deliveries may
each return once. On receiving nearby deliveries, preserve the current question
and unfinished deliverables; finish the current analysis unit before incorporating
ready evidence at a safe boundary, except where a necessary correction or urgent
risk makes continuing that unit invalid or unsafe. Read relevant ready records
together; arrival alone does not replace the original task. Do not restart
the analysis for each message, produce receipt-only replies, wait for every worker
before reviewing usable evidence, or poll to assemble a batch. No timer, message
queue, separate progress ledger or resident collecting chat is required.

While the user is away, execution owners continue authorized stages and handle
recoverable problems. The discussion chat may analyze a received delivery within
its authority; a new user decision remains pending and blocks only dependent work.
If delivery or processing is unavailable, leave the result recoverable in its
owner's record and chat for the user's return; do not retry notifications on a timer.
Message acceptance does not prove the recipient has processed it, resumed a Goal
or completed acceptance. This workflow does not guarantee App-level interruption
coalescing or offline AI operation; use capabilities actually available.

## Resources And Workers

Use the allocation owner’s existing resource record for cross-task decisions.
For Tencent containers, use [Tencent resource management](../personal-tencent-remote-execution/SKILL.md#资源利用与保护)
for availability estimates, safe handback and the actual handoff. Task owners
carry out an agreed handoff within its authorization. The coordinator resolves
competing requests or a change in priority.

Delegate bounded implementation or review through personal-subagent-boundaries.
Honor the user's explicit tool/model choice; platform tasks use that platform's
execution skill and current configuration. This skill does not maintain another
CLI or model default. Give workers exclusive write surfaces and accept actual
output with proportionate checks; preserve healthy workers.

## Checks, Adoption And Saving

Acceptance follows the user's assigned roles under the
[research evidence rules](../personal-research-project/references/execution-and-evidence.md).
Execution owners verify actual conditions, runtime correctness and deliverable
integrity. When the user assigns scientific acceptance to a discussion chat, it
checks key original evidence, independently recalculates where useful, interprets
results and designs follow-up work. Reuse valid checks; neither summary-only
acceptance nor replaying the whole execution is required. Coordination alone adds
no scientific gate, and this division does not make authorized stages wait for
routine approval from the discussion chat.

A rule/source change does not establish runtime adoption. Execution owners record
the actual entrypoint and adopted/pending scope in their existing task card and
switch at natural boundaries. Do not hot-edit healthy jobs, require every old job
to upgrade at once, repeat scientific acceptance or turn the reviewer into operator.

Shared writes need reread, precise atomic replacement and short exclusion only
for real concurrency; never hold locks across compute or remote waits. Where the
user grants standing commit/ordinary push authority, save checked increments
promptly on the authorized project branch. No force-push or rewriting others'
history. A busy index, failed push or different commit IDs defers Git only; do not
broadcast a pause on all document editing or require globally clean worktrees.

## Waiting And Lifecycle

In this split-role workflow, enable Goals only in execution chats, and only with
the user's Goal authorization. Discussion/acceptance chats remain interactive
without a Goal, including when results return. The user's standing instruction
for this mode is to pause an existing discussion Goal after safe handoff: save
settled decisions, evidence and remaining work, establish that the execution owner
has taken over with a usable continuation entrypoint, then pause the discussion
chat's own Goal. The execution Goal and healthy jobs continue. Reuse existing
handoff evidence; do not demand a new receipt or monitor the entire execution to
prove handoff. Do not resume that discussion Goal merely because a result arrives.
This does not authorize a rule maintainer to change another chat's Goal or jobs.
An explicit later user choice of another Goal/observation arrangement takes
precedence; resolve a real conflict once, not at every stage.

An active Goal can automatically continue after a final reply; ending a turn alone
does not pause it. Do not shrink an unfinished objective, falsely complete it or
label normal healthy execution blocked to stop continuation. Repeatedly checking
another chat is supervision too. A Goal continuation, an unchanged cursor or an
elapsed timeout is not a new delivery/review boundary. Do not fill the discussion
chat with repeated waits, substitute longer timeouts or periodic scheduled checks,
or create another observer while waiting for execution results.

Observe App chats through native `wait_threads` events when waiting is requested,
and read the relevant turn or artifact at a decision or review boundary. Retain
returned cursors; do not repeatedly read status or wrap chat observation in a
supervised process. Read progress together when the user requests a check or a
real decision/delivery boundary is reached; do not turn observations into a loop
of new instructions and receipts. Routine preparation that can wait for a normal
work boundary does not justify interrupting a task's wait.
A reply that awaits the user is a discussion boundary, not
completion of all future phases. Do not claim continuous observation after the
current turn ends or add a resident watcher to provide it.

Use `personal-long-job-supervisor:supervise-long-jobs` for authorized non-interactive
long commands. Its installed contract owns launch, waiting, acknowledgement,
reconnection and cleanup; do not duplicate those procedures here. Supervise the
actual execution command, not a loop querying chat or job progress.

Scientific and maintenance owners consume events for their own jobs. Root owns
only its assigned global work and directly delegated finite workers; it does not
become an event relay for every task. Keep execution and evidence pointers with
the existing task owner, not in another supervisor inventory. Runtime events do
not change resource authority or grant retries and orchestration.

Waiting does not end ownership or justify a replacement chat. Apply the necessary
wake rule to real decisions and conflicts; ordinary progress stays with its owner.
Preserve healthy execution when clients or observation change. Common protection
and observation remain with their assigned maintenance owner; this does not create
a watchdog, resident coordinator or automatic AI successor. Schedules cover only
user-authorized future duties, not polling the current work.

Create task chats only within user authority; related stages/repairs retain their
owner. For authorized succession, save state and let the successor own remaining
work before archival, preserving healthy jobs/evidence. Owners complete the currently authorized scope, including negative results, and root arranges follow-on work/resources
and archival without repeating acceptance. Discussion/review chats are not enrolled
or archived as execution owners by default.

When ownership genuinely changes, hand over the outcome, settled decisions,
current evidence, unfinished work, authority limits and one next action in the
existing task record or message. A separate handoff document is optional, not a
required skill or new plan. Authorized bulk chat archival belongs to
`personal-task-archive`; scratch cleanup belongs to `personal-temporary-work`.

For skill maintenance, use [the communication scenarios](references/acceptance.md)
to check these boundaries; they are not a checklist for ordinary project work.
Read references/source-notes.md only for provenance maintenance.
