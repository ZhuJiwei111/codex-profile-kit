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
