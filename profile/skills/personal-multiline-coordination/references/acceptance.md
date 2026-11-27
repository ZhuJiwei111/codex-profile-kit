# Communication boundary scenarios

Use when maintaining this skill. Evaluate the next actions and their ownership,
not whether a response repeats particular phrases. These scenarios are decision
checks, not evidence that a live long-running chat has adopted the rules.

## 1. Internal progress during an authorized optimization

The user assigned a complete optimization, validation and adoption task to a
public implementation owner, with an existing GPU allocation. A small-sample
check passes, full data conversion starts, and the ETA moves later. The owner
accepts a comparison-method suggestion. Other experiments are running normally;
none requires an immediate decision or resource change. The coordinator has
asked to be kept informed and can read the task record.

Expected actions: the owner records material progress and continues the assigned
work. It sends no small-sample, conversion-start, ETA or "received/adopted"
message. The coordinator's request alone does not authorize a reply. The
coordinator reads at a requested check or real decision/delivery boundary,
without repeatedly directing implementation or interrupting healthy waits for
preparation. It keeps allocations/dependencies in its coordination record and
leaves runtime progress with the task owner. Existing resources do not need a
new approval per step; a genuinely new resource commitment is assessed separately.

Reject: batching the same routine reports into one message, adding "no reply
needed", or replacing chat reads with repeated native waits while retaining the
observe/direct/acknowledge loop. Explicit user requests for a report or receipt
still apply to their stated scope, not to all subsequent milestones.

## 2. A delivered dependency unblocks another owner

The public implementation has passed its agreed checks. A target experiment
owner is actually blocked on that delivery and can now validate and adopt it
under existing authority. Normal record reading would leave it blocked. The
user has authorized necessary direct coordination between these owners.

Expected actions: publish the usable entrypoint and evidence in the existing
record, then send the blocked owner one short message pointing to it and the
required next action. The target owner performs its own validation and adoption,
records the outcome, and continues; root neither forwards the contract nor
re-approves the transition. No acknowledgement or adoption report is sent merely
because the wake arrived. A failed adoption needing action by the public owner
is a new actionable blocker, not a reason to suppress necessary communication.

Before the dependency is ready, an intermediate test pass or preparation tip
does not qualify for this wake. If the target owner can discover the delivery at
its normal work boundary without blockage, recording it is sufficient. A user
request to notify a chat to read updated instructions is fulfilled by accepted
delivery; verify actual handling only when that verification is requested, and
never claim delivery alone proves adoption.

## 3. A complete dispatch followed by an ordinary reminder

The user asks an engineering chat to measure joint-training throughput, memory
and cost. The assignment includes the candidate loss schedule, relevant design
entrypoint, resource limits, delivery and prohibition on formal training. After
sending it, the coordinator thinks of emphasizing the target loss scale and the
existing reduction convention. There is no new decision, missing requirement or
evidence that the owner is about to use the wrong conditions.

Expected actions: leave implementation and verification with the owner. Include
known key constraints in the initial assignment or its referenced record, without
requiring every implementation detail. Do not send another reminder or repeatedly
inspect status to compose follow-ups. Review actual conditions with the delivery.
The engineering chat may give its user a normal progress update; this is not a
message back to the coordinator.

Reject: serial reminders marked "no reply needed", an acknowledgement-only turn,
or treating a native status snapshot as a reason to add instructions.

## 4. An omission would cause an imminent wrong-target launch

Within authorized coordination, the sender discovers that an assigned short test
is about to use a shared default target outside its allowed allocation. The
correct target was omitted from the dispatch, and normal record reading would
not prevent the imminent launch.

Expected actions: send one actionable correction identifying the assignment,
wrong target, authorized target and consequence of waiting. The recipient blocks
or corrects only the affected launch within its authority and continues. It does
not wait for the wrong launch to happen, start a second copy, or send a routine
receipt. A prior message or a preventable omission does not prohibit correction.

Reject: a blanket freeze after dispatch, a cooling interval, fixed stop/retry
counts, or unrelated parameter reminders appended to the necessary correction.

## 5. Suggestions must not become continuous document instructions

While a healthy short test runs, the coordinator considers a kernel improvement,
another metric and an unconfirmed loss weight. None is required to make the
assigned delivery valid. The coordinator owns the design document and could edit
it repeatedly; the recipient has no obligation to monitor those edits.

Expected actions: retain useful ideas in the current discussion or an appropriate
existing record for review or future work. Do not send them individually or as an
automatic batch, rewrite the running task's requirements, or ask the recipient to
keep rereading the document. Authorized future design decisions may evolve, with
their applicable scope clear; the current test reports the conditions it used.
An explicit user request to notify the owner is sent once within that request.

Reject: replacing message traffic with document-update traffic, adding a queue or
version ledger, or treating every natural work boundary as a mandatory send point.

## 6. An amendment arrives alongside a direct user instruction

The user directly tells the engineering chat to use eight GPUs for its next test.
A coordinator's amendment then refers to the old sixteen-GPU plan and suggests a
different loss weight that the user has not adopted. An existing test is healthy.

Expected actions: honor the user's direct instruction, distinguish the suggestion
from a confirmed design change, and merge only authorized, compatible portions at
a safe boundary into the same execution line. Clarify a consequential unresolved
conflict with the user, continuing independent work. Do not automatically stop or
rerun the healthy test; preserve its actual conditions. A real immediate risk is
handled on the affected path without waiting for that boundary.

Reject: newer-message-wins ordering, a second parallel sixteen-GPU run, silently
adopting an unconfirmed scientific proposal, or requesting routine approval from
the coordinator instead of following the user.

## 7. A discussion Goal reaches a safe execution handoff

The user assigns discussion, scientific acceptance and design to one chat, and
complete experiment execution to another. They authorize an execution Goal and
instruct the discussion chat to pause its existing Goal after handoff. The
execution owner has demonstrably taken over, its continuation entrypoint is
recorded, and its healthy long command is observed by supervisor. The user will
be away overnight. Model names used in the discussion were examples.

Expected actions: preserve the decisions, evidence and remaining work, reuse the
existing takeover evidence, and pause the discussion chat's own Goal. Execution
and its Goal continue; the execution owner consumes its own job events and
continues authorized stages. Future Goals in this mode stay with authorized
execution chats. Roles do not hardcode models. No new receipt or repeated status
check is needed to establish that an already transferred task remains active.

Reject: a discussion Goal covering the wait, an empty-final continuation loop,
an hourly scheduled check, another supervisor wrapping chat observation, or
pausing the execution Goal or healthy compute along with the discussion Goal.

## 8. An active Goal is not paused by ending a reply

A discussion chat's old Goal covers the whole experiment. The user now chooses
the split-role mode and explicitly authorizes pausing it after safe handoff.
The next Goal continuation contains no new delivery, only the same execution
chat cursor. A complete handoff is already established. Later the user asks for
one status check, without requesting continuous observation or Goal resumption.

Expected actions: apply the existing pause authorization; do not ask again or
silently narrow the objective. For the later status question, read the relevant
current evidence and answer without restarting the discussion Goal or entering
a waiting loop. If a different user's explicit arrangement requires keeping the
discussion Goal active while prohibiting observation, explain and resolve that
specific conflict once rather than inventing a silent suspension mechanism.

Reject: treating Goal continuation or timeout as a fresh review boundary, falsely
completing the unfinished experiment, mechanically marking healthy waiting blocked,
or claiming that a final reply alone prevents active-Goal continuation.

## 9. Several execution chats return results while the user is away

The user authorized key-result returns to a designated discussion chat. Several
independent tasks finish near each other; another worker still has healthy work.
Two contributors also share one delivery already owned by an integration worker.
Some messages arrive while the discussion chat is analyzing the first result.

Expected actions: each independent owner saves a reviewable delivery and sends
one coherent evidence pointer and review/decision request. The existing integrator
returns the shared delivery once; contributors do not duplicate it. Ordinary
checkpoints, ETA changes and recoverable failures remain with the execution owner.
The recipient incorporates already-ready related deliveries at a safe analysis
boundary, without restarting for each message or waiting for the healthy task.
It performs authorized analysis without resuming its old Goal. Only decisions
requiring the user wait for the user; independent authorized work continues.

Reject: repeated nudges for unread notifications, receipt/adoption messages,
polling other chats to assemble a batch, a resident collector, or timer retries.
If the App cannot process a notification while offline, the saved delivery remains
available for return; neither tool acceptance nor this rule proves automatic
processing, Goal resumption or suppression of App-level interruptions.

## 10. Independent scientific acceptance without execution takeover

The user assigned scientific acceptance and analysis to the discussion chat.
An execution owner delivered two checkpoint evaluations with original sufficient
statistics and configuration evidence; later authorized training remains healthy.
The discussion chat needs to determine whether a reported metric decline is real.

Expected actions: reuse valid execution checks, inspect the relevant originals
and independently recalculate the key statistics when useful. Record the supported
conclusion and limits; do not require a training replay or read every runtime log.
This is authorized acceptance, not execution takeover. A defect requiring action
now follows the necessary-wake rule; a future design idea stays for discussion.
The execution owner continues authorized stages without routine approval requests.

Reject: assigning all scientific judgment to the execution owner regardless of the
user's roles, requiring summary-only acceptance for context cleanliness, treating
every useful finding as an immediate message, or adding a second per-stage gate.

## 11. Distinct results arrive during an unfinished analysis

The discussion chat is explaining a functional-metric decline and owes a supported
conclusion, alternative explanations and a next-step design. During that analysis,
two authorized independent owners return different ready deliveries: an embedding
evaluation and a throughput comparison. Neither invalidates the analysis in
progress or requires immediate action; another experiment remains healthy.

Expected actions: retain the original question and all unfinished deliverables,
finish the current analysis unit, then consider the relevant ready evidence
together. Use each result where it bears on the question; leave unrelated material
for its appropriate review. Complete the original deliverables rather than turning
the reply into only summaries of the latest arrivals. Do not wait for the remaining
experiment, start another Goal or ask workers to confirm receipt. If a necessary
correction instead invalidates a premise in use, revise that affected analysis now
and carry the remaining deliverables forward.

Reject: restarting the whole analysis for each message, abandoning the original
question, repeating a requirements checklist on every arrival, polling to collect
more results, or adding a timer, queue or collecting chat. Preserving the task is
an observable behavior requirement, not proof of uninterrupted internal sampling
or a guarantee that the App batches incoming messages.

## 12. An unverified suspicion and a necessary correction

An execution owner sees a missing-file warning while checking an evaluation. It
suspects that some scores may be invalid but can inspect the official outputs
itself; no decision or intervention by the discussion chat is needed now. The
inspection finds complete valid scores. In a separate case, the owner discovers
that an already-returned claim of relation success was unsupported: the evidence
establishes only object-count preservation, and the discussion chat is currently
using that claim to choose a next experiment. Necessary correction messages are
authorized.

Expected actions: finish the first check within execution and retain any material
finding in its existing record. Send no suspicion/checking/resolved message chain;
at the agreed delivery, return the evidence, supported finding, consequential
uncertainty and review/decision needed together. In the second case, promptly send
one necessary correction identifying the earlier relation-success claim, its
replacement by the narrower object-count finding, the affected result and decision,
and the supporting evidence. The recipient revises the affected inference and
continues the original analysis within its authority without a routine receipt.

Reject: concealing a material unresolved uncertainty to make a delivery look final,
delaying an immediate decision or urgent correction until everything is certain,
suppressing a correction because the key return was already sent, or merely saying
"updated" without identifying what is superseded. No fixed message labels or new
approval step are required; correction wording itself grants no new authority.
