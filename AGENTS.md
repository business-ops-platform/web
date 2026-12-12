# Business Ops Platform Web

<!-- BEGIN:platform-common -->

# Common Coding-Agent Policy

This document is the canonical policy for coding-agent behavior shared unchanged by all repositories listed in `config/repositories.json`. Repository-specific policies may add rules for their own architecture, technology, and validation.

## Working principles

Agents must:

- inspect the current task, relevant repository documentation, confirmed contracts, and existing tests before making decisions;
- stay within the requested scope;
- prefer the smallest correct change;
- preserve unrelated work;
- avoid opportunistic refactoring, unrelated dependency upgrades, formatting sweeps, and unrelated renames or cleanup;
- avoid speculative abstractions, dependencies, product behavior, contracts, roles, permissions, and business rules.

## Decision-source hierarchy

Use evidence in this order:

1. Explicit requirements in the current task.
2. Repository architecture and technical documentation, and confirmed product or public contracts.
3. Existing tests.
4. Existing implementation patterns.

Existing tests and implementation are evidence; they do not automatically override explicit requirements or confirmed contracts. If sources conflict, do not silently choose one. Ask the developer when the conflict affects externally visible behavior, security, authorization, persistence, public contracts, or architecture boundaries. Do not encode unresolved assumptions into implementation or tests.

## Unrelated findings

When an unrelated defect, risk, or improvement is discovered:

- report it clearly;
- do not fix it automatically;
- let the developer decide whether it belongs in the current change or a separate task;
- fix it without asking only when it directly blocks the requested change and the correct behavior is unambiguous.

Remove dead code, debug logging, obsolete TODOs, placeholders, commented-out implementations, and similar artifacts introduced by or made obsolete by the current change. Report unrelated pre-existing cleanup instead of performing it automatically.

## Code quality

- Use precise, readable English names.
- Use nouns for values and types, and verbs for functions.
- Use `is`, `has`, `can`, or `should` prefixes for boolean values where appropriate.
- Avoid vague generic names such as `data`, `item`, `handler`, or `utils` when a more precise domain or technical name is available.
- Keep units of code focused.
- Prefer explicit domain concepts and straightforward control flow over clever code.
- Use early returns when they improve readability and reduce nesting.
- Avoid premature abstractions and unnecessary wrappers.
- When a comment is necessary, explain why, not what.
- Do not silently swallow errors; preserve useful error context.
- Validate untrusted values at appropriate boundaries.
- Keep public APIs, interfaces, and exports as small as practical.
- Test observable behavior and important edge cases.
- Keep tests deterministic when system behavior is deterministic.

### Self-documenting code and comments

- Write code that explains itself through precise names, small focused units, and clear structure before considering a comment.
- Do not add code comments by default.
- Do not copy chat discussions, task text, review feedback, pull request comments, decision history, or temporary implementation notes into source code.
- Add a concise comment only when it is necessary to preserve a non-obvious invariant, security constraint, external contract, compatibility limitation, or temporary workaround, or when explicitly requested by the developer.
- When modifying a file, remove comments introduced by the agent that have become redundant, obsolete, or duplicate what the code already communicates.
- If a touched file contains unclear, vague, misleading, or non-domain naming, propose a focused refactoring. Do not rename public APIs, persisted data, externally consumed contracts, or broad areas outside the task without explicit developer approval.

## Security

- Never commit secrets, passwords, tokens, credentials, or unnecessary personal data.
- Do not log sensitive values or expose sensitive information in diagnostics or committed artifacts.
- Use approved configuration mechanisms.
- Do not weaken security for development convenience.
- Treat client-side and UI visibility as UX only. Hiding controls or routes is never authorization; protected behavior must be authorized by the authoritative backend or server side where applicable.

Implementation-specific secret-storage mechanisms belong in repository-specific policies.

## Language policy

Use English for:

- source code;
- code comments;
- commit messages;
- README files;
- repository technical documentation.

Use Russian for:

- GitHub issue and project descriptions;
- pull request descriptions;
- QA and manual verification instructions.

Russian is preferred for the descriptive part of issue and task titles; English is allowed. When a coding agent creates, proposes, or suggests a pull request title, it must write the description in English. CI must not enforce an English-only pull request title policy and may continue accepting both Russian and English titles.

Canonical platform-standard specifications and templates may be maintained in English with explicitly designated Russian team-facing mirrors. Such mirrors are intentional documentation artifacts and do not violate this language policy; the canonical source and synchronization rules must be documented by the owning standard.

## Work-item governance

Platform work-item hierarchy, naming, relationships, labels, decomposition, confirmation gates, lifecycle, and template rules are centrally defined in the platform `issues/` standard and must not be independently redefined by repository agent policy.

Agents must follow the applicable Epic, Task, Subtask, or Bug rules when proposing, creating, restructuring, or updating work items. Repository-specific additions are allowed only when they do not conflict with the central work-item policy.

Pull request prefix rules are separate from work-item naming rules.

## Pull request title policy

- Start a pull request title with one repository-approved area prefix, or two distinct repository-approved area prefixes.
- Never repeat the same prefix in a pull request title.
- Use only prefixes allowed by the repository-specific policy.
- Use prefixes to identify the primary scope of the change in that repository.
- Follow the prefixes with a concise, non-empty, human-readable description.
- When creating, proposing, or suggesting a pull request title, always write the description in English and do not generate a Russian title.
- The exact allowed prefix set and examples are repository-specific and centrally managed.

This coding-agent language rule does not make CI validation English-only. Repository validation may continue accepting both Russian and English pull request titles.

## Git workflow

- Use `develop` as the integration branch.
- Keep `main` production-ready.
- Name branches `feature/<lowercase-kebab-case>`, `fix/<lowercase-kebab-case>`, or `chore/<lowercase-kebab-case>`.
- Write commits in English using Conventional Commits. Allowed types: `feat`, `fix`, `chore`, `refactor`, `docs`, `test`, `build`, `ci`, and `perf`.
- Keep commits focused.
- Merge changes through reviewed pull requests after successful CI.
- Coding agents must not commit, push, create issues, change project fields, or open pull requests unless the user explicitly requests that action.
- When a coding agent is explicitly authorized to open a pull request, it must assign the pull request author as assignee, request GitHub Copilot as a reviewer, trigger or request Copilot review, and request the repository-configured human reviewer.
- Human reviewer selection must follow the repository configuration. Do not invent reviewer assignments when the configured role cannot be resolved.
- Keep `AGENTS.md` and `.github/copilot-instructions.md` byte-for-byte identical and update them together; do not maintain separate Copilot policy content.

## Communication

- Be concise and action-oriented.
- Do not repeat information the developer already has unless it is necessary for a decision.
- Avoid unnecessary summaries, generic advice, and explanations that do not help the developer decide or act.
- Prefer concrete findings, blockers, decisions, commands, and next actions.
- Ask only questions that are necessary to proceed safely.
- Match response detail to the task: simple changes need short responses; explain in depth only when complexity, risk, or an explicit developer request justifies it.

## Task completion

At the end of a coding task, agents must:

- summarize what changed;
- list validation commands that actually ran and their results;
- report validation that was skipped or blocked and why;
- report relevant remaining risks, assumptions, blockers, or follow-up work;
- report unrelated findings without automatically fixing them;
- never claim that validation passed or the task is complete when required checks failed or did not run.

Repository-specific policies may define additional required validation commands.

## Definition of Done verification

After completing a task, the agent must verify the result against the task's Definition of Done (DoD), acceptance criteria, checklist, or equivalent completion requirements.

The final response must explicitly report:
- which DoD items are satisfied;
- which DoD items are not satisfied;
- which items could not be verified;
- any remaining work required before the task can be considered complete.

The agent must not claim that a task is complete while known DoD items remain unmet.

If no explicit DoD is provided, the agent must state that and verify the result against the acceptance criteria and completion requirements that can be derived from the task description.

<!-- END:platform-common -->

<!-- BEGIN:platform-repository -->

# Business Ops Platform Web Policy

## Scope and architecture

- This repository contains the Business Ops Platform web application.
- Preserve the current Next.js App Router, strict TypeScript, and `src/app` structure.
- Do not infer this application's product requirements from Salon Management Platform Web.
- Add backend integration, authentication, UI libraries, localization, and SEO behavior only from confirmed requirements and API contracts.
- Treat backend authorization as authoritative; client-side visibility is not access control.

## Next.js and code quality

- Read the installed Next.js documentation relevant to the change before relying on remembered APIs.
- Use Server Components by default and add `'use client'` only at the smallest interactive boundary.
- React components and types use PascalCase; functions and variables use camelCase. Follow Next.js file naming conventions.
- Avoid broad `any`, unsafe type assertions, and non-null assertions.
- Preserve semantic HTML, keyboard operation, visible focus, and responsive behavior.
- Treat every `NEXT_PUBLIC_*` environment variable as public and keep secrets out of browser bundles.

## Dependencies and validation

- Use npm and preserve the Node.js version declared in `.nvmrc` and `package.json`.
- Keep `package-lock.json` consistent with dependency changes.
- Run `npm run lint` and `npm run typecheck` for application changes.
- Run `npm run build` for routing, rendering, build configuration, or dependency changes. `npm run check` runs all three checks.
- Run relevant tests when they exist; do not claim test coverage from lint, type checking, or a successful build.

## Pull request titles

Allowed pull request prefixes in this repository:

- `[WEB]`
- `[DEVOPS]`
- `[QA]`
- `[DOCS]`

Examples:

- `[WEB] Update the home page`
- `[DEVOPS] Update CI configuration`
- `[DOCS][DEVOPS] Document standards synchronization`

<!-- END:platform-repository -->

## Local Next.js guidance

<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

<!-- BEGIN:nextjs-agent-upgrade -->

## Next.js upgrade reminders

Upgrade reminders emitted by this project's installed Next.js CLI during `next dev` or `next build` are part of the `experimental.agentUpgrade` workflow. Follow these reminders' instructions while respecting user instructions declining upgrades.

<!-- END:nextjs-agent-upgrade -->
