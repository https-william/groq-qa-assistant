# DESIGN.md - Groq Question and Answer System

## One-line definition of quality
A calm, daylight-first knowledge workspace where asking a technical question feels immediate, legible, and free of chat clutter.

## Design read
- **Mode:** SaaS / Knowledge Workspace
- **Genre:** Quiet
- **Palette:** Architectural Stone Daylight (`#EEF0F3` canvas, `#FFFFFF` flat precision cards, `#F5F7FA` subtle controls, `rgba(15,23,42,0.16)` hairlines, `#0F172A` primary ink, `#475569` muted ink) with Neutral Charcoal Dark parity (`#09090B` canvas, `#111114` surface). Single accent: Deep Cobalt `#1D4ED8` (light) / `#60A5FA` (dark).
- **Typography:** `Plus Jakarta Sans` for UI and long-form answers (`max-width: 65ch`, `line-height: 1.7`) paired with `JetBrains Mono` (`tabular-nums`) for model IDs, latency, and token counts.
- **Shape scale:** `6px` metadata tags, `10px` buttons and inputs, `14px` cards. Flat `1px` hairlines, zero decorative gradients, zero glow blobs.
- **States:** Starter question suggestions in the empty state, shape-matched skeleton loader during Groq inference, inline error recovery, and clickable session history.
