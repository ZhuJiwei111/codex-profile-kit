---
name: writing-for-agents
description: Write or revise agent-facing instructions, including skills, AGENTS.md, and CLAUDE.md.
---

# Writing For Agents

Give the agent the outcome, relevant context, decision boundaries, and a
checkable completion condition. Assume it can choose ordinary implementation
steps. Preserve user preferences, domain facts, and operational constraints
that would not be obvious from the task or environment.

When writing a skill, use [SKILL-MECHANICS.md](SKILL-MECHANICS.md) for Codex
frontmatter, invocation policy, and reference routing.

## Scope And Decisions

Separate binding constraints from recommendations and examples. State when a
rule applies and what consequence requires stopping. Reuse existing task
authority; ask only about unresolved choices that materially change the result
or an action whose authority is missing. If a rule would block requested work,
make the exact rule and its applicability visible to the user.

Specify required order when correctness depends on it. For ordinary work,
describe success and let the agent choose the route. Replace blanket reading,
confirmation, test, and review requirements with their actual triggers. Keep
fragile procedures, schemas, security boundaries, and explicit user gates exact.

## Discovery And Context

A skill description or document pointer should identify its capability and
when it is useful. Keep distinct triggers; remove synonym lists and broad
catchalls that pull unrelated tasks into the workflow. Put detailed modes and
examples in the body, not the always-loaded description.

Keep shared purpose and essential boundaries in the entrypoint. Disclose
substantial branch-specific guidance through a link that says when to read it.
A short, self-contained skill needs no router. Preserve reference paths and
load only material needed for the current branch.

Keep each rule with its context and exceptions in one authoritative owner.
Reference environment-owned facts instead of copying cheap lookups into prose.
Use the project's familiar terms; introduce a new term only when it clarifies
an actual distinction. Prefer positive target behavior, retaining explicit
prohibitions where they express real authorization or safety boundaries.

## Keep Each Rule In Its Owner

Global AGENTS owns durable personal defaults; project AGENTS owns local facts
and requirements that cannot be inferred from the project. HOST_LOCAL stores
host-specific paths and standing policy, not copied connection state or old
verification snapshots. Skills own conditional procedures; hooks own narrow
mechanical prohibitions. Runtime status remains with the actual execution owner.

When simplifying, remove repeated instructions and obsolete incident workarounds,
not the user's substantive preferences. State outcomes and the decisions that
need user input; leave routine authorized implementation choices to the agent.
Do not encode concrete model versions or require a new ledger for ordinary work.

For workflow improvements, trace the reported behavior to the current rule,
the instructions actually available to the task, and the relevant tool or
artifact. Distinguish a missing or conflicting rule from a stale entrypoint,
an implementation defect, and a failure to follow sufficient guidance. Repair
the responsible owner; a repeated incident does not by itself justify another
prohibition. When the cause is uncertain, keep that uncertainty separate from
the proposed improvement.

When combining or replacing instructions, resolve overlaps and conflicts into
current decision criteria. Organize by the work to be done, with useful alternatives
and their conditions, rather than preserving old clauses followed by corrections
or exemptions. Retain valuable styles, templates, examples and evidence boundaries;
keeping their value does not require keeping their original wording or grouping.
Source names belong where they help current interpretation, use or attribution.
Requested before/after comparisons stay in the review deliverable or existing
history; the operational instructions stand on their own. Describe the subject's
current behavior, not the process used to merge or revise its instructions.

When a draft becomes operational, update its consumers and remove superseded
operating copies within the authorized scope. A retained historical draft should
identify its historical role and current entrypoint. Pending user-owned candidates
remain separate from installed guidance until their agreed adoption point.

For an explicitly requested hook change, read [hook maintenance](references/hook-maintenance.md).
Do not load that reference for ordinary prose or skill edits.

## Completion And Validation

Define completion by the requested result and proportionate evidence. A first
implementation is not complete when applicable checks or cause-backed fixes
remain. Passing checks need no repetition without new changes or concerns.

Review the final instructions for conflicting routes, accidental authority
expansion, hidden approval gates, and broken references. Choose validation for
the changed decision: exercise scripts and actual entrypoints for functional
changes; use realistic requests and nearby cases that should behave differently
for substantial instruction changes. An independent evaluator receives the
request and necessary artifacts before seeing the intended answer or prior
verdict. Reuse unaffected evidence and stop when the material question is resolved.

Report separately what structural checks passed, what was deployed, and what
behavior was actually observed. Schema checks or agreement between reviewers do
not establish adoption by an existing task. Remove obsolete or redundant guidance,
but do not delete a real constraint merely to shorten text.

When maintaining integration or workflow-improvement behavior, use the
[maintenance scenarios](references/acceptance.md). They are not a checklist for
ordinary writing tasks.
