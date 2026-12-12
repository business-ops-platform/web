# Business Ops Platform Web

Next.js App Router application with strict TypeScript and ESLint.

## Requirements

- Node.js 24 (see `.nvmrc`)
- npm 11.6.1

## Local development

```sh
npm ci
npm run dev -- --hostname 127.0.0.1 --port 3000
```

Open http://localhost:3000. Edit `src/app/page.tsx` to update the home page.
No environment variables or backend services are required for the initial page.

## Validation

```sh
npm run check
```

Runs ESLint, route type generation, TypeScript checking, and a production build.

## Production server

```sh
npm run build
npm start -- --hostname 127.0.0.1 --port 3000
```

The initial application contains only a landing page. Backend integration and
authentication should follow confirmed API contracts when those features are added.

## Platform standards

Shared policy, PR validation and automation, and Dependabot configuration are
managed by [platform-standards](https://github.com/salon-management-platform/platform-standards).
The registered consumer is `business-ops-platform/web` (alias `bop-web`).
SMP-specific Issue Forms are not enabled for this repository.

From a checkout of `platform-standards`, verify the generated files with:

```sh
python scripts/sync_agent_policy.py --check --repo-id business-ops-platform/web --repo /path/to/bop/web
python scripts/sync_dependabot.py --check --repo-id bop-web --repo /path/to/bop/web
```

Change managed sources in `platform-standards` and deliver updates through its
reviewed synchronization PRs. Preserve the local Next.js instruction blocks in
`AGENTS.md`; `.github/copilot-instructions.md` mirrors the complete file.

Before enabling automatic delivery, include this repository in the BOP standards
GitHub App installation. The existing BOP App variable and private-key secret in
`platform-standards` remain the credential source; do not use a PAT fallback.
Bootstrap PR Automation on `main` before normal rollout to `develop` and promote
the reviewed generated configuration to `main` to activate Dependabot.

PR Automation also requires a repository secret named `PR_AUTOMATION_TOKEN`,
scoped to this repository with Pull requests (read/write) and organization Members
(read). Verify that the configured BOP `developers` team exists, can access this
repository, and contains an eligible reviewer. Never store credentials here.
