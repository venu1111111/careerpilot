# CareerPilot — Frontend

React single-page application built with TypeScript, Vite, and Tailwind CSS.

## Structure

```
frontend/
├── public/
├── src/
│   ├── components/   # Reusable UI components
│   ├── pages/        # Route-level views
│   ├── App.tsx
│   ├── main.tsx
│   └── index.css
├── index.html
├── vite.config.ts
├── tailwind.config.js
└── Dockerfile
```

## Prerequisites

- Node.js 22+
- npm

## Setup

```bash
cd frontend
npm install
```

## Run locally

```bash
npm run dev
```

Open http://localhost:5173

## Build for production

```bash
npm run build
npm run preview
```

## Run with Docker

From the repository root:

```bash
docker compose up frontend
```

## Path aliases

Imports use the `@/` prefix (maps to `src/`), configured in `vite.config.ts` and `tsconfig.json`.

## Next steps

- Add routing (e.g. React Router)
- Add API client layer pointing at the backend
- Expand `components/` and `pages/` as features are built
