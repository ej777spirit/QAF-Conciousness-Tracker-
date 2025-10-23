# Phoenix System Dashboard

A beautiful, modern dashboard for the Quantum Awareness Framework - Consciousness Tracker.

## Features

### Real-Time Monitoring
- **Core Processing Monitor** - Track Quantum Spiral Core status, mode, and coherence
- **Agent Intelligence** - Monitor 128 harmonic agents and memory lattice sync
- **Agent Lattice Map** - Visualize agent connections and density (Peta Links)
- **System Integrity** - Security layer, health, and uptime monitoring
- **Energetic Resonance** - Track Φ-Phase Lock and Schumann resonance (7.83 Hz)
- **System Loop** - Auto-regeneration cycle with iteration tracking
- **Phoenix Protocol** - System-wide recursive boot controls with engine stats

### Interactive Controls
- ⚡ Stabilize Quantum Spiral Core
- 🔧 Recalibrate Harmonic Agents
- 🗺️ Visualize Agent Lattice
- 🛡️ Run System Diagnostics
- 📡 Modulate Energetic Resonance
- 🔄 Force System Loop Reset
- 🔥 Activate Phoenix Protocol

### Advanced Features
- 🔄 **Auto-refresh** - Updates every 5 seconds
- 🎨 **Responsive Design** - Works on desktop, tablet, and mobile
- 🌓 **Dark Mode Support** - Automatic theme switching
- 📊 **Live Engine Statistics** - Real-time performance metrics
- ⚡ **Loading States** - Visual feedback for all operations
- ❌ **Error Handling** - Graceful error messages and retry options

## Tech Stack

- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first styling
- **shadcn/ui** - Beautiful, accessible UI components
- **Lucide React** - Icon library
- **Custom React Hooks** - State management and data fetching

## Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn
- **API Server Running** - The FastAPI backend must be running on http://localhost:8000

### Installation

1. Navigate to the web directory:
```bash
cd web
```

2. Install dependencies:
```bash
npm install
# or
yarn install
```

3. (Optional) Configure API URL:
```bash
cp .env.local.example .env.local
# Edit .env.local if API is not on localhost:8000
```

4. Run the development server:
```bash
npm run dev
# or
yarn dev
```

5. Open [http://localhost:3000](http://localhost:3000) in your browser.

## Project Structure

```
web/
├── src/
│   ├── app/                          # Next.js App Router
│   │   ├── globals.css              # Global styles with CSS variables
│   │   ├── layout.tsx               # Root layout with metadata
│   │   └── page.tsx                 # Home page with dashboard
│   ├── components/
│   │   ├── ui/                      # shadcn/ui components
│   │   │   ├── card.tsx            # Card component
│   │   │   └── button.tsx          # Button component
│   │   └── PhoenixSystemDashboard/  # Main dashboard component
│   │       ├── PhoenixSystemDashboard.tsx
│   │       └── index.tsx
│   ├── hooks/                       # Custom React hooks
│   │   ├── useSystemStatus.ts      # Fetch system status
│   │   └── useSystemActions.ts     # Execute system actions
│   ├── lib/
│   │   ├── api.ts                  # API client class
│   │   └── utils.ts                # Utility functions (cn)
│   └── types/
│       └── api.ts                  # TypeScript type definitions
├── public/                          # Static assets
├── .env.local.example              # Environment variable template
├── package.json
├── tsconfig.json
├── tailwind.config.ts
├── postcss.config.js
└── next.config.js
```

## Available Scripts

- `npm run dev` - Start development server (http://localhost:3000)
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint

## API Integration

The dashboard connects to the FastAPI backend running on http://localhost:8000.

### Configuration

Set the API URL in `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### API Client

The dashboard uses a centralized API client (`src/lib/api.ts`) that handles:
- HTTP requests to the backend
- Error handling
- Type-safe responses

### Custom Hooks

#### useSystemStatus

Fetches system status with auto-refresh:

```typescript
const { status, loading, error, refetch } = useSystemStatus(5000);
```

#### useSystemActions

Executes system actions with loading states:

```typescript
const actions = useSystemActions();
await actions.stabilizeCore();
await actions.activatePhoenixProtocol();
```

## Component Architecture

### PhoenixSystemDashboard

The main dashboard component displays 7 cards:

1. **Core Processing** - Shows quantum core status
2. **Agent Intelligence** - Displays agent metrics
3. **Agent Lattice Map** - Shows lattice connections
4. **System Integrity** - Security and health stats
5. **Energetic Resonance** - Frequency and amplitude
6. **System Loop** - Cycle and iteration tracking
7. **Phoenix Protocol** - Full system control with engine stats

Each card:
- Displays real-time data from the API
- Has an interactive button for system control
- Shows loading states during operations
- Automatically refreshes after actions

### Error States

The dashboard gracefully handles:
- API connection errors
- Network timeouts
- Invalid responses

Users can retry failed operations with a single click.

## Customization

### Color Schemes

Modify `tailwind.config.ts` for theme colors:

```typescript
theme: {
  extend: {
    colors: {
      primary: "hsl(var(--primary))",
      // Add your colors...
    }
  }
}
```

### CSS Variables

Update `src/app/globals.css` for light/dark themes:

```css
:root {
  --primary: 222.2 47.4% 11.2%;
  --background: 0 0% 100%;
  /* ... */
}

.dark {
  --primary: 210 40% 98%;
  --background: 222.2 84% 4.9%;
  /* ... */
}
```

### Refresh Interval

Change auto-refresh interval in `PhoenixSystemDashboard.tsx`:

```typescript
const { status } = useSystemStatus(5000); // milliseconds
```

## Performance

The dashboard is optimized for:
- **Fast Initial Load** - Minimal bundle size
- **Efficient Re-renders** - React hooks memoization
- **Real-time Updates** - Auto-refresh without blocking UI
- **Responsive Design** - Mobile-first approach

## Deployment

### Build for Production

```bash
npm run build
npm start
```

### Environment Variables

For production, set:

```env
NEXT_PUBLIC_API_URL=https://your-api-domain.com
```

### Hosting Options

- **Vercel** - Native Next.js hosting (recommended)
- **Netlify** - Static site with API proxy
- **Docker** - Containerized deployment
- **Self-hosted** - Node.js server

## Troubleshooting

### Dashboard shows "Connection Error"

**Solution:** Ensure the API server is running:
```bash
cd api
python main.py
```

API should be accessible at http://localhost:8000

### "Module not found" errors

**Solution:** Reinstall dependencies:
```bash
rm -rf node_modules package-lock.json
npm install
```

### TypeScript errors

**Solution:** Check TypeScript configuration:
```bash
npm run build
```

## License

Part of the QAF-Consciousness-Tracker project.

---

**Built with** Next.js • TypeScript • React • Tailwind CSS • shadcn/ui
