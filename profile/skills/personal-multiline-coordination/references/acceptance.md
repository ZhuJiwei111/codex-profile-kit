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
