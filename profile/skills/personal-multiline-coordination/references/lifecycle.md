# Waiting And Lifecycle

Read for requested observation, Goal handoff, succession or archival. Waiting
does not end ownership, grant replacement-chat authority or turn a reviewer into
an execution owner.

## Goals In The Discussion/Execution Split

In this split-role workflow, enable Goals only in execution chats and only with
the user's Goal authorization. Discussion/acceptance chats remain interactive
without a Goal, including when results return. The user's standing instruction
for this mode is to pause an existing discussion Goal after safe handoff: save
settled decisions, evidence and remaining work, establish that the execution owner
has taken over with a usable continuation entrypoint, then pause that discussion
chat's own Goal. Execution Goals and healthy jobs continue. Reuse existing takeover
evidence without demanding another receipt or monitoring the whole execution.
Only a later explicit user choice changes this arrangement; resolve a real conflict
once. A rule maintainer cannot change another chat's Goal or jobs.

An active Goal can continue after a final reply; ending the turn does not pause it.
Do not shrink unfinished objectives, falsely complete them or mark healthy waiting
blocked to stop continuation. A Goal continuation, unchanged cursor or elapsed
timeout is not a new review boundary. A result or one-time status question does
not resume the discussion Goal or authorize continuous observation.

## Observe Through The Actual Owner

For requested App-chat observation, use native `wait_threads` events and retain
cursors. Read relevant turns/artifacts at a requested check or real decision/review
boundary, not in a repeated observe/direct/receipt loop. Ordinary preparation that
can wait for a normal work boundary does not justify interrupting a wait. Do not
wrap chat observation in a supervised process, add periodic scheduled checks or
create a resident observer to keep an otherwise inactive discussion chat running.

Use the installed `personal-long-job-supervisor:supervise-long-jobs` contract for
authorized non-interactive long commands: supervise the actual execution command,
not a loop querying progress. It owns launch, waits, acknowledgments, reconnection
and cleanup. Scientific and maintenance owners consume their own job events;
root owns only assigned global work and its directly delegated finite workers,
not event forwarding for every task. Keep native execution/evidence pointers in
the existing owner record. Runtime events grant no retry or orchestration authority.

Preserve healthy execution when clients or observation change. Common protection
and observation remain with their assigned maintenance owner, without creating a
watchdog or automatic AI successor. Schedules cover user-authorized future duties,
not polling current work. A reply awaiting the user is a discussion boundary,
not completion of future phases; do not claim observation continues after the turn.
For a necessary message during a wait, use the
[communication handling rule](communication.md#delivery-handling-and-receipts).

## Succession And Archival

Related stages and repairs retain their owner. For authorized succession, save
the outcome, settled decisions, evidence, unfinished work, authority limits and
one next action in the existing record/message; a separate handoff document is
optional. Let the successor take remaining ownership before archival, preserving
healthy jobs and evidence.

Owners complete the authorized scope, including negative results. An authorized
coordinator arranges follow-on work/resources and archival without repeating
acceptance. Discussion/review chats are not automatically enrolled or archived as
execution owners. Use [personal-task-archive](../../personal-task-archive/SKILL.md)
for authorized bulk archival and [personal-temporary-work](../../personal-temporary-work/SKILL.md)
for filesystem scratch; these are separate lifecycles.
