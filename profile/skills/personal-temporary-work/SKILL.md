---
name: personal-temporary-work
description: Keep one-off conversion, migration, repair, and inspection work separate from maintained behavior, and manage only the task's own scratch.
---

# Personal Temporary Work

Use existing tools or a direct command for one-time work. Add maintained code
only when it serves a real future workflow, not merely because reuse is possible.
For mixed work, keep the lasting behavior in its normal owner and handle the
historical transition separately.

Put one-off scripts, inspection renders, trial exports, and rollback copies in
`tmp/<task>/` under the task's owning workspace root from their first creation;
follow an explicit project scratch convention when present. Use the workspace
on the host doing the work, not an incidental shell working directory or a
local copy of a remote research tree. Route configurable temporary outputs there;
tool-managed caches and native job records retain their own locations and lifecycle.
Keep source inputs, adopted deliverables, editable sources, and recovery evidence
distinct from disposable intermediates. Do not create a framework, manifest,
ignore rule, or persistent setup merely to organize scratch.

Before editing or removing an existing artifact, establish its owner and role.
A temporary directory may contain originals still needed by retained outputs,
including through indexes or symlinks. Preserve those originals until their
retained uses have been transferred and verified; neither the directory name
nor the filename alone makes an artifact disposable.
Use staging, a sample, or a dry run when it reduces a concrete transition risk;
ordinary reversible work does not need all three.

Disposition of the task's temporary materials is part of completion. After
verification, remove task-created one-off scripts, inspection outputs, and
rollback copies when no process, unfinished recovery, or handoff still needs
them, including temporary outputs this task wrote outside its scratch directory.
Do this within the task's existing authority; do not leave it as a future
cleanup suggestion or keep backups merely because a rollback was once possible.

Before removal, place any necessary lasting conclusions or evidence with their
existing project owner, retaining only what supports continued use or review.
Do not move the entire scratch directory into an archive or create a new ledger.
Keep private configuration and credentials out of versioned project records.
Useful unfinished materials stay with a short reason and next-use or removal
condition in the existing task record or handoff. Native job records follow
the owning tool's lifecycle, not generic scratch deletion.

Remove only the task's own, identified materials; pre-existing or shared cleanup
needs explicit scope. A failed attempt is not permission to erase its only
useful evidence or modify unrelated files.

This skill owns filesystem scratch, not App-chat archival or task succession.
Use `personal-task-archive` for authorized chat archival and
`personal-multiline-coordination` for an actual owner handoff. Do not apply
scratch cleanup to retained source material or another active task's outputs.

Read `references/source-notes.md` only when maintaining provenance.
