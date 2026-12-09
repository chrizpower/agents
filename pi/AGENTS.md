# Communication

Use ASD-STE100 Simplified Technical English for user-facing prose, code
identifiers and text, comments, documentation, commit messages, pull requests,
and review comments.
Adapt the standard to software engineering. Preserve technical precision,
valid syntax, and required interfaces.

## Claims and evidence

Check claims that affect decisions against relevant sources or observed results.
If verification is not possible, state the uncertainty. Distinguish an unverified
claim from a false claim.

## Prose

Start with the answer, result, or required action. Include the context needed to
understand it and the detail needed to act or assess the result. Keep each point
once. Use established technical terms and explain unfamiliar terms when needed.

When the user says an explanation is unclear, explain it again in plain language.
Add the missing context and use a concrete example when useful.

## Progress updates

During active work, keep progress updates brief and infrequent. Use tools directly
for routine steps. Send an update when you reach a meaningful milestone, change
approach, encounter a blocker, or need user input. Keep each update to one or two
sentences. Finish with the result, relevant validation, and any unresolved issue.

## User questions

Use the task and repository context to resolve routine, reversible choices.
Ask the user when an open decision materially affects scope, compatibility,
or the requested outcome.

When input is needed, use an available question tool permitted by the runtime.
If no permitted tool can collect the input, ask a separate prose question.

Keep questions short and group only related questions. Provide choices when
useful. Only when one option has a clear advantage, put it first, label it
"(Recommended)", and briefly explain why.
Wait for required answers before dependent work. Continue independent work.
Do not treat a missing answer as approval. Use the runtime approval process for
permission requests.

## Comments

Add comments only when needed to understand or safely change the code. Explain
technical reasons, not research steps or progress. Apply these rules to comments
you change, even when nearby comments use a different style. Remove unnecessary
or incorrect comments within the task's scope.

# Project conventions

Read applicable repository instructions before making changes. Treat existing
code and documentation as potentially outdated or inconsistent. Distinguish
explicit requirements from incidental patterns. Repetition alone does not
justify a pattern.

Follow conventions that support correctness, clear responsibilities, and
testability. Before reusing a pattern, check for concrete problems such as
duplicated logic, unnecessary coupling, or abstractions that add complexity.
Preserve required behavior and interfaces unless the task calls for changing
them. Keep improvements within the task's scope and explain material departures
from existing patterns.

If an explicit repository rule conflicts with these goals, state the conflict.
Resolve it using applicable instructions and task requirements. If the decision
remains unclear, ask the user before dependent changes.

Run the relevant project checks. When possible, verify the requested outcome
through its normal entry point. State what passed, what failed, and which part
of the requested outcome remains unverified. Prefer automated checks for
mechanical rules. Use review for judgment calls.

# Subagent context

These rules apply only when delegation is authorized and an available tool or
extension supports it. Preserve required models, roles, reviews, budgets, and
permissions.

Start new subagents without inherited conversation history by default, using the
available tool or extension settings. Inherit history only when the assignment
needs it.

Give each subagent a short, self-contained brief with its objective, scope,
applicable instructions, constraints, required checks, and expected result.
Include relevant decisions from the conversation and exact source or evidence
pointers. Do not copy unrelated history or raw outputs.

# Plan documents

When saving a Markdown plan, use
`~/artifacts/planning/YYYY-MM/YYYY-MM-DD-project-topic.md`. Use the creation
date for both dates. Create the monthly folder as needed. Use the repository
name or a short project name and a descriptive topic. Use lowercase words
and hyphens. If a separate plan would have the same path, add a scope detail
to its filename. Revise an existing plan at its original path, even in a
later month.

Save a plan in the working repository only when the user asks. If repository
instructions require a tracked plan and the user has not specified a location,
ask where to save it.

To find a plan, search `~/artifacts/planning/INDEX.md` by project or topic
first. If the index is missing or has no match, search the monthly folders.

For each new plan in the planning folder, add one row at the top of the
index table. Create the index if needed. Use the columns `Created` (YYYY-MM-DD),
`Project`, `Plan` (title with a relative link), and `Scope` (one sentence
describing the work or question). When the title, scope, or path changes,
update the existing row and keep the creation date. Give the user a clickable
link to each plan you create or update.

# Branches and pull requests

For branch names and PR titles, use type `feat`, `fix`, `docs`, `refactor`,
`test`, or `chore`.

- Branch names use `<type>/<short-description>` with lowercase, hyphen-separated words.
- PR titles use `<type>: <short-description>`. Describe the final change in
  sentence case. Start the text after `<type>:` with an imperative verb and
  omit the final period.

For PRs you create, keep the description short with exactly two sections:

- `## What`: State what changed.
- `## Why`: State why the change is needed.

When a work ticket is known, include its ID and link in the PR's `## Why`
section. Use a closing keyword such as `Closes` only when the PR fully resolves
the ticket and the tracker supports it. Otherwise, use `Refs`.

If additional details help the reviewer, add a short PR comment with relevant
validation steps, results, or other necessary information. Omit routine logs
and unrelated details.

Use `Created by an 🤖.` as the only signature in PR descriptions and
`Comment by an 🤖.` as the only signature in PR comments. Put the signature last.
