# HomeMatch AI — Frontend

Next.js 15 (App Router) frontend for HomeMatch AI. See the
[project root README](../README.md) for full setup instructions, and
[`../docs`](../docs) for API and architecture docs.

```bash
npm install
cp .env.local.example .env.local
npm run dev
```

Requires the [backend](../backend) to be running at the URL configured in
`.env.local` (`NEXT_PUBLIC_API_URL`, defaults to `http://localhost:8000`).
