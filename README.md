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
