# SKINVERSE AI — Frontend

Next.js App Router + TypeScript.

## Local setup

1. Install dependencies:
   ```bash
   npm install
   ```
2. Configure the backend API URL in `.env.local`:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```
   Replace the value with the deployed API origin when using a hosted backend. Do not add a trailing slash.
3. Start the frontend:
   ```bash
   npm run dev
   ```
4. Open http://localhost:3000.

## Verified product catalogue

Open `/catalogue` to browse products returned by `GET /api/v1/catalogue`. The page supports market, category and text filters, and only renders records whose verification status is `verified`.

The backend must allow the frontend origin through its `CORS_ORIGINS` environment variable. For example:

```env
CORS_ORIGINS=http://localhost:3000
```

Prices and stock are not inferred. A missing price is displayed as unverified, and catalogue inclusion does not guarantee retail availability.

## Safety

The catalogue is for cosmetic product information and skincare education. It does not diagnose conditions or provide medical recommendations. Product formulas can change; users should confirm the current ingredient list on the package.
