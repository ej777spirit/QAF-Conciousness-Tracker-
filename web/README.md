# Phoenix System Dashboard

A beautiful, modern dashboard for the Quantum Awareness Framework - Consciousness Tracker.

## Features

- **Core Processing Monitor** - Track Quantum Spiral Core status and modes
- **Agent Intelligence** - Monitor harmonic agents and memory lattice sync
- **Agent Lattice Map** - Visualize agent connections and density
- **System Integrity** - Security and health monitoring
- **Energetic Resonance** - Track Φ-Phase Lock and Schumann resonance
- **System Loop** - Auto-regeneration cycle monitoring
- **Phoenix Protocol** - System-wide recursive boot controls

## Tech Stack

- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first styling
- **shadcn/ui** - Beautiful, accessible UI components
- **Lucide React** - Icon library

## Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn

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

3. Run the development server:
```bash
npm run dev
# or
yarn dev
```

4. Open [http://localhost:3000](http://localhost:3000) in your browser.

## Project Structure

```
web/
├── src/
│   ├── app/                          # Next.js App Router
│   │   ├── globals.css              # Global styles
│   │   ├── layout.tsx               # Root layout
│   │   └── page.tsx                 # Home page
│   ├── components/
│   │   ├── ui/                      # shadcn/ui components
│   │   │   ├── card.tsx
│   │   │   └── button.tsx
│   │   └── PhoenixSystemDashboard/  # Main dashboard component
│   │       ├── PhoenixSystemDashboard.tsx
│   │       └── index.tsx
│   └── lib/
│       └── utils.ts                 # Utility functions
├── public/                          # Static assets
├── package.json
├── tsconfig.json
├── tailwind.config.ts
├── postcss.config.js
└── next.config.js
```

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint

## Integration with Python Backend

The dashboard is designed to work alongside the Python consciousness measurement engine located in the parent directory. Future updates will include API integration to display real-time consciousness metrics.

## Customization

The dashboard uses Tailwind CSS for styling and can be easily customized by:

1. Modifying color schemes in `tailwind.config.ts`
2. Updating CSS variables in `src/app/globals.css`
3. Extending components in `src/components/`

## License

Part of the QAF-Consciousness-Tracker project.
