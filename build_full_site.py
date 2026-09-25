import os
import re

print("Assembling complete index.html...")

with open('prompt_full.md', 'r', encoding='utf-8') as f:
    full_prompt = f.read()

with open('temp_tier.js', 'r', encoding='utf-8') as f:
    tier_js = f.read()

# Helper to extract constants from full_prompt
def extract_string(text, name):
    target = f'export const {name} ='
    p = text.find(target)
    if p == -1: return ""
    q1 = text.find('"', p)
    if q1 == -1: return ""
    q2 = text.find('";', q1)
    if q2 == -1: return ""
    return text[q1+1:q2]

track_ribbon = extract_string(full_prompt, 'TRACK_RIBBON')
lap_centreline = extract_string(full_prompt, 'LAP_CENTRELINE')
flag_diamonds = extract_string(full_prompt, 'FLAG_DIAMONDS')

s = full_prompt.find('export const CIRCUIT_PATH')
e = full_prompt.find('export const CIRCUIT_MARKERS')
circuit_path_raw = full_prompt[s:e].strip()
circuit_path_clean = circuit_path_raw.replace('export const CIRCUIT_PATH: readonly CircuitPoint[] =', 'const CIRCUIT_PATH =')

# Load the scene JS code with procedural fallback
with open('build_html.py', 'r', encoding='utf-8') as f:
    build_content = f.read()

p1 = build_content.find("scene_js_final =")
# Let's extract scene_js_final logic
import build_html
scene_js_final = build_html.scene_js_final
tier_js_clean = build_html.tier_js_clean

print(f"Scene code ready: {len(scene_js_final)} bytes. Assembling index.html components...")

# Let's write the complete index.html directly
output_file = r"d:\Games\New folder-web\work\index.html"

# We will write the file in parts
with open(output_file, 'w', encoding='utf-8') as out:
    out.write("""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>KIMI — GRIDO1 Racing Systems / Kimi Antonelli</title>
  <script type="importmap">
  {
    "imports": {
      "three": "https://cdn.jsdelivr.net/npm/three@0.185.0/build/three.module.js",
      "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.185.0/examples/jsm/",
      "lenis": "https://cdn.jsdelivr.net/npm/lenis@1.3.26/dist/lenis.mjs"
    }
  }
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;700&family=Space+Grotesk:wght@400;500;700&display=swap" rel="stylesheet">
  <style>
  :root {
    --raw-color-ice-50: #f7fafb;        /* frame fill */
    --raw-color-ice-100: #ebeef1;       /* backdrop contour lines */
    --raw-color-ice-200: #dfe5e9;       /* hairlines & dividers */
    --raw-color-steel-400: #b6c1c8;     /* muted copy on dark */
    --raw-color-ink-950: #090a0b;       /* all body copy */
    --raw-color-ink-900: #0e0f14;       /* "view profile" panel fill */
    --raw-color-ink-800: #1b1d24;
    --raw-color-ink-700: #2a2d36;
    --raw-color-ink-alpha-35: rgb(9 10 11 / 0.35);   /* driver_012, 01:26 */
    --raw-color-slate-500: #7a7a7a;     /* season map: the halftone */
    --raw-color-slate-600: #4d4d4d;     /* season map: grid lines, inner ring */
    --raw-color-slate-900: #1e1e1e;     /* season map: the two outer rings */
    --raw-color-cyan-400: #02d2e3;      /* accent */
    --raw-color-cyan-alpha-25: rgb(2 210 227 / 0.25);
    --raw-color-stone-600: #535450;     /* timeline: plate outline */
    --raw-color-white-alpha-10: rgb(255 255 255 / 0.1);  /* timeline plate fill; footer contours */
    --raw-color-white-alpha-20: rgb(255 255 255 / 0.2);  /* timeline: the rail */
    --raw-color-ink-alpha-08: rgb(9 10 11 / 0.08);       /* paddock: the contour lines */
    --raw-color-white-alpha-40: rgb(255 255 255 / 0.4);  /* footer: the copyright */
    --raw-color-white: #ffffff;
    --raw-color-orange-500: #ff6b00;

    --raw-font-size-96: 6rem;      /* "kimi antonelli" */
    --raw-font-size-70: 4.375rem;  /* the name on phones */
    --raw-font-size-52: 3.25rem;   /* the headline below 1024 */
    --raw-font-size-38: 2.375rem;  /* stat figures */
    --raw-font-size-20: 1.25rem;   /* "view profile" */
    --raw-font-size-18: 1.125rem;  /* driver meta rows */
    --raw-font-size-16: 1rem;      /* nav, "[ Garage → ]" */
    --raw-font-size-14: 0.875rem;  /* panel body, "watch trailer", socials */
    --raw-font-size-12: 0.75rem;   /* panel eyebrows, stat labels */
    --raw-font-size-55: 3.4375rem; /* "the season so far" */
    --raw-font-size-36: 2.25rem;   /* timeline years */

    --raw-leading-95: 0.95;   /* headline */
    --raw-leading-90: 0.9;    /* every other uppercase run */
    --raw-leading-72: 0.72;   /* cap-height text-box trim */
    --raw-leading-110: 1.1;   /* floor for clipped text reveals */
    --raw-tracking-stat: -0.08em;
    --raw-tracking-label: -0.04em;
    --raw-tracking-eyebrow: -0.02em;

    --raw-radius-16: 1rem; --raw-radius-48: 3rem; --raw-radius-100: 6.25rem;
    --raw-duration-fast: 150ms; --raw-duration-normal: 250ms; --raw-duration-slow: 700ms;
    --raw-edge-fade-share: 10%; --raw-edge-fade-length: 6rem;

    /* Tier 2 — roles */
    --background: var(--raw-color-ice-50);
    --foreground: var(--raw-color-ink-950);
    --foreground-muted: var(--raw-color-ink-alpha-35);
    --surface-dark: var(--raw-color-ink-900);
    --surface-dark-raised: var(--raw-color-ink-800);
    --surface-black: var(--raw-color-ink-950);
    --surface-muted: var(--raw-color-ice-100);
    --surface-soft: var(--raw-color-ice-200);
    --foreground-on-dark: var(--raw-color-white);
    --foreground-on-dark-muted: var(--raw-color-steel-400);
    --foreground-on-dark-faint: var(--raw-color-white-alpha-40);
    --border-muted: var(--raw-color-ice-200);
    --border-on-dark: var(--raw-color-ink-700);
    --map-dot: var(--raw-color-slate-500);
    --map-grid: var(--raw-color-slate-600);
    --map-grid-ghost: var(--raw-color-slate-900);
    --map-mark: var(--raw-color-ice-50);
    --timeline-outline: var(--raw-color-stone-600);
    --timeline-fill: var(--raw-color-white-alpha-10);
    --timeline-rail: var(--raw-color-white-alpha-20);
    --paddock-contour: var(--raw-color-ink-alpha-08);
    --footer-contour: var(--raw-color-white-alpha-10);
    --accent: var(--raw-color-cyan-400);
    --accent-muted: var(--raw-color-cyan-alpha-25);
    --type-impact: var(--raw-font-size-96); --type-display-lg: var(--raw-font-size-70);
    --type-display: var(--raw-font-size-52); --type-heading: var(--raw-font-size-38);
    --type-title: var(--raw-font-size-20); --type-lead: var(--raw-font-size-18);
    --type-label: var(--raw-font-size-16); --type-body: var(--raw-font-size-14);
    --type-eyebrow: var(--raw-font-size-12); --type-display-sm: var(--raw-font-size-55);
    --type-year: var(--raw-font-size-36);
    --leading-headline: 0.95; --leading-flat: 0.9; --leading-cap: 0.72; --leading-display: 1.1;
    --duration-fast: 150ms; --duration-normal: 250ms; --duration-plate: 700ms;
    --ease-entrance: cubic-bezier(0.2, 0, 0, 1);
    --ease-plate: cubic-bezier(0.33, 0, 0, 1);
    --font-sans: "Space Grotesk", system-ui, sans-serif;
    --font-display: "Oswald", Impact, sans-serif;
  }

  html { font-size: 16px; box-sizing: border-box; }
  *, *::before, *::after { box-sizing: inherit; }
  @media (max-width: 1920px) { html { font-size: 0.833333vw; } }
  @media (max-width: 1440px) { html { font-size: 1.111111vw; } }
  @media (max-width: 1279px) { html { font-size: 16px; } }

  @media (min-width: 1441px) and (max-width: 1920px) {
    [data-hero] {
      --hero-base: calc(1920 / 1440);
      --type-impact: calc(6rem * var(--hero-base)); --type-display-lg: calc(4.375rem * var(--hero-base));
      --type-display: calc(3.25rem * var(--hero-base)); --type-heading: calc(2.375rem * var(--hero-base));
      --type-title: calc(1.25rem * var(--hero-base)); --type-lead: calc(1.125rem * var(--hero-base));
      --type-label: calc(1rem * var(--hero-base)); --type-body: calc(0.875rem * var(--hero-base));
      --type-eyebrow: calc(0.75rem * var(--hero-base));
    }
    [data-hero] [data-hero-panels] { width: calc(13.625rem * var(--hero-base, 1)); }
    [data-hero] [data-hero-stats]  { width: calc(10.75rem * var(--hero-base, 1)); }
    [data-hero] [data-hero-map]    { height: calc(3.125rem * var(--hero-base, 1)); width: calc(4.875rem * var(--hero-base, 1)); }
    [data-season] {
      --season-base: calc(1920 / 1440);
      --type-display-sm: calc(3.4375rem * var(--season-base)); --type-lead: calc(1.125rem * var(--season-base));
      --type-body: calc(0.875rem * var(--season-base)); --type-eyebrow: calc(0.75rem * var(--season-base));
    }
  }

  body {
    background: var(--background);
    color: var(--foreground);
    min-height: 100lvh;
    margin: 0;
    font-family: var(--font-sans);
    overflow-x: hidden;
  }

  a { color: inherit; text-decoration: none; }
  ul, dl, dd, dt, h1, h2, h3, p { margin: 0; padding: 0; }
  ul { list-style: none; }
  button { background: none; border: none; font: inherit; color: inherit; cursor: pointer; padding: 0; }

  .sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border-width: 0;
  }

  /* Sticky Stack */
  .sticky-stack {
    position: relative;
    background: var(--surface-black);
  }
  .pinned-layer {
    position: sticky;
    top: 0;
    height: 100lvh;
    overflow: hidden;
  }
  .pinned-layer[data-hero] { z-index: 0; }
  .pinned-layer[data-season] { z-index: 10; }
  .timeline-layer[data-timeline] {
    position: relative;
    z-index: 20;
    background: var(--surface-black);
  }
  .pinned-inner {
    transform-origin: center;
    width: 100%;
    height: 100%;
    position: relative;
  }
  .pinned-shade {
    position: absolute;
    inset: 0;
    background: var(--surface-black);
    opacity: 0;
    pointer-events: none;
    z-index: 40;
  }

  /* 1 — Hero Section */
  [data-hero] {
    position: relative;
    isolation: isolate;
    min-height: 100lvh;
    overflow: hidden;
    background: var(--background);
  }
  .hero-canvas {
    position: absolute;
    inset: 0;
    z-index: 0;
    pointer-events: none;
    width: 100%;
    height: 100%;
    transform: translateZ(0);
    backface-visibility: hidden;
    will-change: transform;
  }
  .hero-content {
    position: relative;
    z-index: 20;
    min-height: 100lvh;
    display: flex;
    flex-direction: column;
    padding: 1.5rem;
    box-sizing: border-box;
  }
  @media (max-height: 500px) {
    .hero-content { padding: 0.75rem 1.5rem; }
  }
  @media (min-width: 640px) {
    .hero-content { padding: 1.5rem 2rem; }
  }

  /* Hero Masthead */
  .masthead {
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: relative;
    z-index: 30;
    width: 100%;
  }
  .masthead-logo {
    display: inline-flex;
    align-items: center;
    height: 1.5rem;
    width: auto;
  }
  .grido1-svg {
    height: 1.5rem;
    width: auto;
  }
  .masthead-nav {
    display: none;
  }
  @media (min-width: 1280px) {
    .masthead-nav {
      display: block;
      position: absolute;
      left: 50%;
      transform: translateX(-50%);
    }
    .masthead-nav ul {
      display: flex;
      gap: 4rem;
      align-items: center;
    }
    .masthead-nav a {
      font-size: var(--type-label);
      text-transform: uppercase;
      line-height: 0.9;
      color: var(--foreground);
      transition: color var(--raw-duration-fast) var(--ease-entrance);
    }
    .masthead-nav a:hover {
      color: var(--accent);
    }
  }
  .masthead-right {
    display: flex;
    align-items: center;
    gap: 1.5rem;
  }
  .garage-link {
    display: none;
    font-size: var(--type-label);
    font-weight: 700;
    text-transform: uppercase;
    line-height: 0.9;
    color: var(--foreground);
    transition: color var(--raw-duration-fast) var(--ease-entrance);
  }
  .garage-link:hover { color: var(--accent); }
  @media (min-width: 1280px) {
    .garage-link { display: inline-flex; }
  }
  .burger-btn {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    width: 1.5rem;
    height: 0.6875rem;
    padding: 0.5rem 0;
    margin-right: -0.5rem;
    cursor: pointer;
  }
  @media (min-width: 1280px) {
    .burger-btn { display: none; }
  }
  .burger-line {
    display: block;
    width: 1.5rem;
    height: 1px;
    background: var(--foreground);
  }

  /* Mobile Sheet Drawer */
  .mobile-sheet {
    position: fixed;
    inset: 0;
    z-index: 50;
    background: var(--background);
    padding: 1.5rem 2rem;
    display: flex;
    flex-direction: column;
    opacity: 0;
    pointer-events: none;
    transition: opacity 250ms cubic-bezier(0.2, 0, 0, 1);
  }
  .mobile-sheet.open {
    opacity: 1;
    pointer-events: auto;
  }
  .sheet-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .close-btn {
    position: relative;
    width: 1.5rem;
    height: 1.5rem;
  }
  .close-line {
    position: absolute;
    top: 50%;
    left: 0;
    width: 1.5rem;
    height: 1px;
    background: var(--foreground);
  }
  .close-line:first-child { transform: rotate(45deg); }
  .close-line:last-child { transform: rotate(-45deg); }
  .sheet-nav {
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 1rem;
  }
  @media (min-width: 640px) { .sheet-nav { gap: 1.5rem; } }
  .sheet-link {
    font-family: var(--font-display);
    font-weight: 700;
    font-size: var(--type-heading);
    text-transform: uppercase;
    line-height: 0.95;
    color: var(--foreground);
    transition: color var(--raw-duration-fast) var(--ease-entrance);
  }
  @media (min-width: 640px) { .sheet-link { font-size: var(--type-display); } }
  .sheet-link:hover { color: var(--accent); }

  /* Hero Body Elements */
  .hero-middle {
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 100%;
    position: relative;
  }
  @media (max-width: 1279px) {
    .hero-middle {
      flex-direction: column;
      align-items: flex-start;
      justify-content: center;
      gap: 1.5rem;
    }
  }
  @media (max-width: 767px) {
    .hero-middle { gap: 1rem; }
  }

  .driver-identity {
    position: relative;
    max-width: 26.0625rem;
    display: flex;
    flex-direction: column;
  }
  @media (min-width: 1280px) {
    .driver-identity {
      gap: 6.0625rem;
    }
  }
  .driver-id {
    font-size: var(--type-label);
    text-transform: uppercase;
    color: var(--foreground-muted);
    font-weight: 500;
  }
  @media (min-width: 1280px) {
    .driver-id {
      position: absolute;
      left: 20.0625rem;
      top: 0.5625rem;
    }
  }
  @media (max-width: 1279px) {
    .driver-id { margin-bottom: 0.75rem; }
  }

  .driver-name {
    font-family: var(--font-display);
    font-weight: 700;
    font-size: var(--type-impact);
    text-transform: uppercase;
    line-height: var(--raw-leading-95);
    margin: 0;
    display: flex;
    flex-wrap: wrap;
    max-width: 6em;
    gap: 0.25em;
  }
  @media (max-width: 1279px) {
    .driver-name { font-size: var(--type-display-lg); }
  }
  @media (max-width: 1023px) {
    .driver-name { font-size: var(--type-impact); }
  }
  @media (max-width: 767px) {
    .driver-name { font-size: var(--type-display-lg); }
  }
  @media (max-height: 500px) {
    .driver-name { font-size: var(--type-heading); }
  }

  .meta-rows {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
    margin-top: 1rem;
  }
  @media (max-height: 500px) {
    .meta-rows { gap: 0.25rem; }
  }
  .meta-row {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    font-size: var(--type-lead);
    text-transform: uppercase;
    line-height: var(--raw-leading-90);
    font-weight: 500;
  }
  .meta-icon {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 1.125rem;
  }

  /* Right rail bracket panels */
  .hero-panels {
    display: flex;
    flex-direction: column;
    gap: 2rem;
    width: 13.625rem;
  }
  @media (max-width: 1023px) {
    .hero-panels {
      flex-direction: row;
      width: 100%;
      justify-content: space-between;
    }
  }
  @media (max-width: 639px) {
    .hero-panels { display: none; }
  }

  .bracket-panel {
    position: relative;
    padding: 1rem;
    box-sizing: border-box;
  }
  @media (min-width: 640px) {
    .bracket-panel { padding: 1rem 1.375rem 1.1875rem; }
  }
  .bracket-corner {
    position: absolute;
    width: 0.625rem;
    height: 0.625rem;
    color: var(--foreground);
  }
  .bracket-corner svg { width: 100%; height: 100%; display: block; }
  .tc-tr { top: 0; right: 0; }
  .tc-tl { top: 0; left: 0; transform: scaleX(-1); }
  .tc-bl { bottom: 0; left: 0; transform: scale(-1); }
  .tc-br { bottom: 0; right: 0; transform: scaleY(-1); }

  .panel-eyebrow {
    font-size: var(--type-eyebrow);
    font-weight: 500;
    text-transform: uppercase;
    line-height: var(--raw-leading-90);
    letter-spacing: var(--raw-tracking-eyebrow);
    color: var(--accent);
  }
  .next-race-meta {
    font-size: var(--type-body);
    text-transform: uppercase;
    line-height: var(--raw-leading-90);
    margin-top: 1rem;
    display: flex;
    flex-direction: column;
    gap: 0.375rem;
  }
  .next-race-meta .bold { font-weight: 700; }
  .circuit-thumb {
    width: 4.875rem;
    height: 3.125rem;
    margin-top: 1.5rem;
  }

  .season-stats-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
    margin-top: 1.5rem;
  }
  .stat-cell {
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
  }
  .stat-label {
    font-size: var(--type-eyebrow);
    text-transform: uppercase;
    letter-spacing: var(--raw-tracking-label);
    white-space: nowrap;
    color: var(--foreground);
  }
  .stat-value {
    font-family: var(--font-display);
    font-weight: 500;
    font-size: var(--type-heading);
    line-height: var(--raw-leading-72);
    letter-spacing: var(--raw-tracking-stat);
    color: var(--foreground);
  }

  /* Actions Row (Foot) */
  .hero-actions {
    display: flex;
    flex-direction: column;
    gap: 1rem;
    width: 100%;
    margin-top: 0.5rem;
    position: relative;
    z-index: 30;
  }
  @media (min-width: 640px) {
    .hero-actions {
      display: grid;
      grid-template-columns: 1fr auto 1fr;
      align-items: end;
      gap: 2rem;
      margin-top: 0;
    }
  }
  .trailer-action {
    display: none;
    align-items: center;
    gap: 0.75rem;
  }
  @media (min-width: 640px) {
    .trailer-action { display: inline-flex; }
  }
  .trailer-text {
    display: flex;
    flex-direction: column;
    gap: 0.375rem;
    font-size: var(--type-body);
    text-transform: uppercase;
    line-height: var(--raw-leading-90);
  }
  .trailer-title {
    font-weight: 500;
    transition: color var(--raw-duration-fast);
  }
  .trailer-action:hover .trailer-title { color: var(--accent); }
  .trailer-duration { color: var(--foreground-muted); }

  /* Profile CTA Button */
  .profile-cta {
    position: relative;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    height: 3.5rem;
    width: 100%;
    font-size: var(--type-title);
    gap: 1.6em;
    cursor: pointer;
    overflow: hidden;
  }
  @media (min-width: 640px) {
    .profile-cta {
      height: 2.5em;
      width: 11em;
    }
  }
  .cta-frame {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
  }
  .cta-flood {
    transform-origin: left;
    transform: scaleX(0);
    transition: transform var(--duration-normal) var(--ease-plate);
  }
  .profile-cta:hover .cta-flood { transform: scaleX(1); }
  .cta-label {
    position: relative;
    z-index: 2;
    text-transform: uppercase;
    line-height: var(--raw-leading-90);
    color: var(--accent);
    font-weight: 500;
    transition: color var(--duration-normal);
  }
  .profile-cta:hover .cta-label { color: var(--surface-black); }
  .cta-arrow {
    position: relative;
    z-index: 2;
    width: 0.65em;
    height: 0.5em;
    color: var(--accent);
    transition: transform var(--duration-fast), color var(--duration-normal);
  }
  .profile-cta:hover .cta-arrow {
    transform: translateX(0.25rem);
    color: var(--surface-black);
  }

  .hero-socials {
    display: none;
    align-items: center;
    justify-content: flex-end;
    gap: 2rem;
    font-size: var(--type-body);
    text-transform: uppercase;
  }
  @media (min-width: 1280px) { .hero-socials { gap: 3.6875rem; } }
  @media (min-width: 640px) { .hero-socials { display: flex; } }
  .social-link {
    transition: color var(--raw-duration-fast);
  }
  .social-link:hover { color: var(--accent); }

  /* Below XL Ramps */
  .hero-ramp {
    display: none;
    position: absolute;
    inset-inline: 0;
    bottom: 0;
    height: 22%;
    z-index: 10;
    pointer-events: none;
    background-image: linear-gradient(to bottom,
      color-mix(in srgb, var(--background) 0%, transparent) 0%,
      color-mix(in srgb, var(--background) 6%, transparent) 26%,
      color-mix(in srgb, var(--background) 20%, transparent) 46%,
      color-mix(in srgb, var(--background) 45%, transparent) 64%,
      color-mix(in srgb, var(--background) 74%, transparent) 80%,
      color-mix(in srgb, var(--background) 93%, transparent) 91%,
      var(--background) 100%);
  }
  @media (max-width: 1279px) { .hero-ramp { display: block; } }

  .hero-ramp-mobile {
    display: none;
    position: absolute;
    inset-inline: 0;
    bottom: -13rem;
    height: 26rem;
    z-index: 5;
    pointer-events: none;
    background: linear-gradient(to bottom, transparent, var(--background) 60%, var(--background));
  }
  @media (max-width: 767px) { .hero-ramp-mobile { display: block; } }

  .hero-fit-box {
    display: none;
    position: absolute;
    inset-inline: 0;
    bottom: 0;
    height: calc(100% - 4rem);
    pointer-events: none;
  }
  @media (max-width: 1279px) { .hero-fit-box { display: block; } }
  @media (max-width: 1023px) { .hero-fit-box { height: 100%; } }

  /* Loading Veil */
  .loading-veil {
    position: fixed;
    inset: 0;
    z-index: 50;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    background: var(--background);
    pointer-events: auto;
  }
  .veil-helmet-box {
    position: relative;
    width: 7.2rem;
    height: 8.5rem;
    overflow: hidden;
  }
  .veil-helmet-shell {
    position: absolute;
    inset: 0;
    background: var(--foreground);
    opacity: 0.12;
    clip-path: path("M43 0 C70 0 110 8 110 50 C110 90 95 120 70 135 C50 145 20 140 10 110 C0 80 5 20 43 0 Z");
  }
  .veil-helmet-fill {
    position: absolute;
    inset: 0;
    background: var(--foreground);
    transform-origin: top;
    transform: scaleY(0);
    clip-path: path("M43 0 C70 0 110 8 110 50 C110 90 95 120 70 135 C50 145 20 140 10 110 C0 80 5 20 43 0 Z");
  }
  .veil-driver-name {
    margin-top: 1.75rem;
    font-size: var(--type-lead);
    text-transform: uppercase;
    line-height: 0.9;
    letter-spacing: 0.18em;
    color: var(--foreground);
  }
  .veil-meter-track {
    position: absolute;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 4px;
    background: var(--border-muted);
  }
  .veil-meter-fill {
    height: 100%;
    width: 100%;
    background: var(--foreground);
    transform-origin: left;
    transform: scaleX(0);
  }

  /* 2 — Season So Far */
  [data-season] {
    container-type: inline-size;
    position: relative;
    isolation: isolate;
    min-height: var(--season-h, 100lvh);
    overflow: hidden;
    background: var(--surface-black);
    color: var(--foreground-on-dark);
  }
  @media (max-width: 1023px) {
    [data-season] {
      --gutter-min: 32px; --type-min: 13px; --copy-min-size: 17px; --copy-min-w: 15rem;
      --head-min: 6.6667cqw; --plate-w: 277px; --plate-h: 78px; --plate-cell: 83px;
      --plate-badge-gap: 11px; --plate-globe-w: 37px; --plate-globe-h: 23px;
      --plate-stats-left: 16px; --plate-stats-gap: 8px; --plate-eyebrow: 12px; --plate-body: 14px;
    }
  }
  @media (max-width: 639px) {
    [data-season] { --head-min: 40px; --head-air: 20px; --season-h: 680px; }
  }

  /* Chequered dissolve seam canvas */
  .seam-canvas {
    position: absolute;
    inset-inline: 0;
    top: 0;
    height: 34svh;
    pointer-events: none;
    z-index: 10;
  }

  /* Circuit stage */
  .circuit-stage-frame {
    position: absolute;
    inset: 0;
    overflow: hidden;
    mask-image: linear-gradient(to bottom, transparent 0, #000 10%, #000 90%, transparent 100%);
  }
  @media (max-width: 1023px) {
    .circuit-stage-frame { mask-image: none; }
  }
  .circuit-stage {
    position: absolute;
    left: 0;
    top: 0;
    width: 1440px;
    height: 800px;
    transform-origin: top left;
  }
  .season-map-container {
    position: absolute;
    top: -4.559px;
    left: 0;
    width: 1438.43px;
    height: 809.11px;
  }
  .halftone-canvas {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
  }
  .season-map-svg {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    overflow: visible;
  }
  .trace-canvas {
    position: absolute;
    top: 0;
    left: 0;
    width: 1440px;
    height: 800px;
    pointer-events: none;
  }

  .season-content {
    position: relative;
    z-index: 20;
    min-height: var(--season-h, 100lvh);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 4rem;
    padding: 4.8611cqw 1.5rem 2rem;
    box-sizing: border-box;
    pointer-events: none;
  }
  @media (min-width: 640px) {
    .season-content {
      padding: 4.8611cqw max(2.2222cqw, var(--gutter-min, 0px)) max(2.2222cqw, var(--gutter-min, 0px));
    }
  }
  .season-heading-wrap {
    pointer-events: auto;
    max-width: 32rem;
  }
  .season-h2 {
    font-family: var(--font-display);
    font-weight: 700;
    text-transform: uppercase;
    line-height: var(--raw-leading-95);
    color: var(--accent);
    font-size: max(3.8194cqw, var(--head-min, 0px));
    margin: 0;
    display: flex;
    flex-direction: column;
  }
  .season-rule {
    width: 1.6667cqw;
    height: 0.1389cqw;
    min-width: 24px;
    min-height: 2px;
    background: var(--accent);
    margin-top: max(1.9444cqw, var(--head-air, 0px));
    transform-origin: left;
  }
  .season-intro {
    text-transform: uppercase;
    line-height: 1.1;
    margin-top: max(2.0833cqw, var(--head-air, 0px));
    width: max(16.1111cqw, var(--copy-min-w, 0px));
    font-size: max(1.25cqw, var(--copy-min-size, 0px));
    color: var(--foreground-on-dark);
  }

  /* Standings Plate */
  .standings-plate-wrap {
    pointer-events: auto;
    align-self: flex-end;
  }
  .standings-plate {
    position: relative;
    width: var(--plate-w, 19.2361cqw);
    height: var(--plate-h, 5.4167cqw);
    display: grid;
    grid-template-columns: var(--plate-cell, 5.7639cqw) 1fr;
    box-sizing: border-box;
  }
  .plate-frame-svg {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
  }
  .plate-badge-cell {
    position: relative;
    z-index: 2;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: var(--plate-badge-gap, 0.7639cqw);
  }
  .globe-svg {
    width: var(--plate-globe-w, 2.5694cqw);
    height: var(--plate-globe-h, 1.5972cqw);
  }
  .plate-badge-text {
    display: flex;
    gap: 0.3em;
    font-size: var(--plate-eyebrow, max(0.8333cqw, var(--type-min, 0px)));
    line-height: 0.72;
    letter-spacing: -0.02em;
    font-weight: 700;
  }
  .plate-badge-text .f1 { color: var(--foreground-on-dark); }
  .plate-badge-text .yr { color: var(--accent); }

  .plate-stats-cell {
    position: relative;
    z-index: 2;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding-left: var(--plate-stats-left, 1.1111cqw);
    gap: var(--plate-stats-gap, 0.5556cqw);
    font-size: var(--plate-body, max(0.9722cqw, var(--type-min, 0px)));
    line-height: 0.72;
    text-transform: uppercase;
  }
  .plate-stat-row {
    display: flex;
    gap: 0.35em;
    white-space: nowrap;
  }
  .plate-stat-row dt { color: var(--accent); font-weight: 700; }
  .plate-stat-row dd { color: var(--foreground-on-dark); font-weight: 500; }

  /* 3 — Timeline Section */
  [data-timeline] {
    container-type: inline-size;
    position: relative;
    z-index: 20;
    background: var(--surface-black);
    color: var(--foreground-on-dark);
    padding: 8cqw 2.2222cqw;
    box-sizing: border-box;
  }
  .timeline-header {
    text-align: center;
    margin-bottom: 6cqw;
  }
  .timeline-title {
    font-family: var(--font-display);
    font-weight: 700;
    font-size: var(--type-display-sm);
    text-transform: uppercase;
    color: var(--foreground-on-dark);
    line-height: 0.95;
  }
  .timeline-sub {
    font-size: var(--type-lead);
    text-transform: uppercase;
    color: var(--accent);
    margin-top: 1cqw;
    letter-spacing: 0.1em;
  }
  .timeline-track-wrap {
    position: relative;
    max-width: 68cqw;
    margin: 0 auto;
  }
  .timeline-rail {
    position: absolute;
    left: 50%;
    top: 0;
    bottom: 0;
    width: 2px;
    transform: translateX(-50%);
    background: var(--timeline-rail);
  }
  .timeline-progress-thread {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 0%;
    background: var(--foreground-on-dark);
  }
  .timeline-square-marker {
    position: absolute;
    left: 50%;
    top: 0%;
    width: 14px;
    height: 14px;
    margin-left: -7px;
    margin-top: -7px;
    border: 2px solid var(--accent);
    background: var(--surface-black);
    transform: rotate(0deg);
  }

  .timeline-plates {
    display: flex;
    flex-direction: column;
    gap: 4cqw;
  }
  .timeline-card {
    position: relative;
    width: calc(50% - 3cqw);
    background: var(--timeline-fill);
    border: 1px solid var(--timeline-outline);
    padding: 2cqw;
    box-sizing: border-box;
    clip-path: polygon(0 0, calc(100% - 15px) 0, 100% 15px, 100% 100%, 15px 100%, 0 calc(100% - 15px));
    transition: opacity 300ms var(--ease-plate), transform 300ms var(--ease-plate);
  }
  .timeline-card:nth-child(odd) {
    align-self: flex-start;
  }
  .timeline-card:nth-child(even) {
    align-self: flex-end;
  }
  .timeline-plates:hover .timeline-card {
    opacity: 0.35;
  }
  .timeline-plates:hover .timeline-card:hover {
    opacity: 1;
    transform: scale(1.02);
  }
  .timeline-card-year {
    font-family: var(--font-display);
    font-weight: 700;
    font-size: var(--type-year);
    color: var(--accent);
    line-height: 0.9;
  }
  .timeline-card-title {
    font-size: var(--type-lead);
    font-weight: 700;
    text-transform: uppercase;
    margin-top: 0.8cqw;
    color: var(--foreground-on-dark);
  }
  .timeline-card-desc {
    font-size: var(--type-body);
    text-transform: uppercase;
    color: var(--foreground-on-dark-muted);
    margin-top: 0.5cqw;
    line-height: 1.3;
  }

  /* 4 — From the Paddock */
  [data-paddock] {
    container-type: inline-size;
    position: relative;
    background: var(--background);
    color: var(--foreground);
    min-height: 100lvh;
    overflow: hidden;
    padding: 6cqw 2.2222cqw 4cqw;
    box-sizing: border-box;
  }
  .paddock-canvas {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 0;
  }
  .paddock-content {
    position: relative;
    z-index: 10;
    max-width: 90cqw;
    margin: 0 auto;
  }
  .paddock-masthead {
    font-family: var(--font-display);
    font-weight: 700;
    font-size: var(--type-impact);
    text-transform: uppercase;
    line-height: 0.95;
    color: var(--foreground);
  }
  .paddock-report {
    max-width: 45cqw;
    font-size: var(--type-lead);
    text-transform: uppercase;
    line-height: 1.4;
    font-weight: 500;
    margin-top: 2cqw;
  }
  .paddock-btn {
    display: inline-flex;
    align-items: center;
    gap: 1rem;
    padding: 1rem 2rem;
    background: var(--surface-black);
    color: var(--foreground-on-dark);
    font-size: var(--type-label);
    font-weight: 700;
    text-transform: uppercase;
    margin-top: 2cqw;
    clip-path: polygon(0 0, calc(100% - 10px) 0, 100% 10px, 100% 100%, 0 100%);
    transition: background var(--raw-duration-normal), color var(--raw-duration-normal);
  }
  .paddock-btn:hover {
    background: var(--accent);
    color: var(--surface-black);
  }

  /* Calendar Strip */
  .paddock-calendar-wrap {
    margin-top: 6cqw;
    background: var(--surface-black);
    color: var(--foreground-on-dark);
    padding: 3cqw;
    border-radius: 4px;
    position: relative;
  }
  .calendar-heading {
    font-size: var(--type-eyebrow);
    color: var(--accent);
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 2cqw;
  }
  .calendar-strip {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 1.5cqw;
    position: relative;
  }
  .calendar-item {
    position: relative;
    padding: 1.5cqw;
    border: 1px solid var(--border-on-dark);
    background: rgba(255,255,255,0.03);
  }
  .calendar-item.live-round {
    border-color: var(--accent);
    background: rgba(2, 210, 227, 0.08);
  }
  .live-badge {
    position: absolute;
    top: -10px;
    right: 10px;
    background: var(--accent);
    color: var(--surface-black);
    font-size: 0.65rem;
    font-weight: 700;
    padding: 2px 6px;
    text-transform: uppercase;
  }
  .round-tag {
    font-size: var(--type-eyebrow);
    color: var(--foreground-on-dark-muted);
    text-transform: uppercase;
  }
  .round-name {
    font-family: var(--font-display);
    font-size: var(--type-title);
    font-weight: 700;
    text-transform: uppercase;
    margin-top: 0.5cqw;
  }
  .round-status {
    font-size: var(--type-body);
    color: var(--accent);
    margin-top: 0.5cqw;
    text-transform: uppercase;
  }

  /* 5 — Keep Pushing Forward (Footer) */
  [data-footer] {
    container-type: inline-size;
    position: relative;
    background: var(--accent);
    padding: 16px;
    min-height: 100lvh;
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
  }
  .footer-inner-card {
    background: var(--surface-black);
    color: var(--foreground-on-dark);
    width: 100%;
    flex: 1;
    min-height: calc(100lvh - 32px);
    position: relative;
    overflow: hidden;
    padding: 5cqw 3cqw;
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .footer-canvas {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 0;
  }
  .footer-content {
    position: relative;
    z-index: 10;
    display: flex;
    flex-direction: column;
    gap: 4cqw;
  }
  .footer-masthead {
    font-family: var(--font-display);
    font-weight: 700;
    font-size: var(--type-impact);
    text-transform: uppercase;
    line-height: 0.95;
    color: var(--foreground-on-dark);
  }
  .footer-nav-col {
    display: flex;
    flex-direction: column;
    gap: 1.2cqw;
  }
  .footer-nav-link {
    font-family: var(--font-display);
    font-weight: 700;
    font-size: var(--type-heading);
    text-transform: uppercase;
    color: var(--foreground-on-dark);
    transition: color var(--raw-duration-fast);
  }
  .footer-nav-link:hover { color: var(--accent); }

  .footer-legal-row {
    position: relative;
    z-index: 10;
    display: flex;
    justify-content: space-between;
    font-size: var(--type-body);
    text-transform: uppercase;
    color: var(--foreground-on-dark-faint);
    padding-top: 2cqw;
    border-top: 1px solid var(--border-on-dark);
  }

  /* ------------------------------------------- */
  /* Scroll Animation Classes & Key Transitions */
  /* ------------------------------------------- */

  /* Section 1 Hero Parallax Content */
  .hero-middle {
    will-change: transform;
    transition: transform 120ms linear;
  }

  /* Section 3: Timeline Cards Scroll Entrance */
  .timeline-card {
    opacity: 0;
    will-change: transform, opacity;
    transition: opacity 800ms cubic-bezier(0.16, 1, 0.3, 1), transform 800ms cubic-bezier(0.16, 1, 0.3, 1), border-color 300ms ease;
  }
  .timeline-card:nth-child(odd) {
    align-self: flex-start;
    transform: translateX(-60px) translateY(20px);
  }
  .timeline-card:nth-child(even) {
    align-self: flex-end;
    transform: translateX(60px) translateY(20px);
  }
  .timeline-card.in-view {
    opacity: 1;
    transform: translateX(0) translateY(0);
  }
  .timeline-card-year {
    display: inline-block;
    transition: transform 600ms cubic-bezier(0.16, 1, 0.3, 1);
  }
  .timeline-card.in-view .timeline-card-year {
    animation: yearPulse 1.2s cubic-bezier(0.16, 1, 0.3, 1) forwards;
  }
  @keyframes yearPulse {
    0% { transform: scale(0.92); opacity: 0.4; }
    50% { transform: scale(1.05); color: #fff; text-shadow: 0 0 16px var(--accent); }
    100% { transform: scale(1); opacity: 1; color: var(--accent); }
  }

  /* Section 4: Paddock Scroll Reveals */
  .paddock-masthead, .paddock-report, .paddock-btn {
    opacity: 0;
    transform: translateY(40px);
    transition: opacity 800ms cubic-bezier(0.16, 1, 0.3, 1), transform 800ms cubic-bezier(0.16, 1, 0.3, 1);
    will-change: transform, opacity;
  }
  .paddock-content.in-view .paddock-masthead {
    opacity: 1;
    transform: translateY(0);
    transition-delay: 0ms;
  }
  .paddock-content.in-view .paddock-report {
    opacity: 1;
    transform: translateY(0);
    transition-delay: 140ms;
  }
  .paddock-content.in-view .paddock-btn {
    opacity: 1;
    transform: translateY(0);
    transition-delay: 260ms;
  }

  /* Calendar Strip Stagger Entrance */
  .calendar-item {
    opacity: 0;
    transform: translateY(35px);
    transition: opacity 700ms cubic-bezier(0.16, 1, 0.3, 1), transform 700ms cubic-bezier(0.16, 1, 0.3, 1);
    will-change: transform, opacity;
  }
  .calendar-strip.in-view .calendar-item:nth-child(1) { opacity: 1; transform: translateY(0); transition-delay: 60ms; }
  .calendar-strip.in-view .calendar-item:nth-child(2) { opacity: 1; transform: translateY(0); transition-delay: 140ms; }
  .calendar-strip.in-view .calendar-item:nth-child(3) { opacity: 1; transform: translateY(0); transition-delay: 220ms; }
  .calendar-strip.in-view .calendar-item:nth-child(4) { opacity: 1; transform: translateY(0); transition-delay: 300ms; }
  .calendar-strip.in-view .calendar-item:nth-child(5) { opacity: 1; transform: translateY(0); transition-delay: 380ms; }

  /* Section 5: Footer Scroll Entrance */
  .footer-masthead {
    opacity: 0;
    transform: translateY(40px);
    transition: opacity 800ms cubic-bezier(0.16, 1, 0.3, 1), transform 800ms cubic-bezier(0.16, 1, 0.3, 1);
  }
  .footer-inner-card.in-view .footer-masthead {
    opacity: 1;
    transform: translateY(0);
  }
  .footer-nav-link {
    opacity: 0;
    transform: translateY(20px);
    display: inline-block;
    transition: opacity 600ms cubic-bezier(0.16, 1, 0.3, 1), transform 600ms cubic-bezier(0.16, 1, 0.3, 1), color var(--raw-duration-fast);
  }
  .footer-inner-card.in-view .footer-nav-link:nth-child(1) { opacity: 1; transform: translateY(0); transition-delay: 100ms; }
  .footer-inner-card.in-view .footer-nav-link:nth-child(2) { opacity: 1; transform: translateY(0); transition-delay: 160ms; }
  .footer-inner-card.in-view .footer-nav-link:nth-child(3) { opacity: 1; transform: translateY(0); transition-delay: 220ms; }
  .footer-inner-card.in-view .footer-nav-link:nth-child(4) { opacity: 1; transform: translateY(0); transition-delay: 280ms; }
  .footer-inner-card.in-view .footer-nav-link:nth-child(5) { opacity: 1; transform: translateY(0); transition-delay: 340ms; }
  .footer-inner-card.in-view .footer-nav-link:nth-child(6) { opacity: 1; transform: translateY(0); transition-delay: 400ms; }
  </style>
</head>
<body>

  <!-- Loading Veil -->
  <div id="loading-veil" class="loading-veil" role="status" aria-label="Loading Grido1 Racing Systems">
    <div class="veil-helmet-box">
      <div class="veil-helmet-shell"></div>
      <div id="veil-fill" class="veil-helmet-fill"></div>
    </div>
    <div class="veil-driver-name">kimi antonelli</div>
    <div class="veil-meter-track">
      <div id="meter-fill" class="veil-meter-fill"></div>
    </div>
  </div>

  <!-- Mobile Navigation Sheet -->
  <div id="mobile-sheet" class="mobile-sheet" role="dialog" aria-modal="true">
    <div class="sheet-header">
      <div class="masthead-logo">
        <svg class="grido1-svg" viewBox="0 0 160 36" fill="currentColor">
          <path d="M0 0h24v7H7v22h17v-12h-9v-6h16v25H0V0zm30 0h17c7 0 12 4 12 11 0 5-3 8-7 10l9 15H42l-7-13h-5v13h-7V0zm7 7v10h10c3 0 5-2 5-5s-2-5-5-5H37zm27-7h7v36h-7V0zm13 0h17c10 0 16 7 16 18s-6 18-16 18H77V0zm7 7v22h10c5 0 9-4 9-11s-4-11-9-11H84zm25-7h18c10 0 17 8 17 18s-7 18-17 18h-18V0zm7 7v22h11c6 0 10-4 10-11s-4-11-10-11H116zm30 0h-7V0h14v36h-7V7z" fill="var(--foreground)"/>
          <polygon points="152,0 160,0 156,12 148,12" fill="var(--accent)"/>
        </svg>
      </div>
      <button id="close-sheet-btn" class="close-btn" aria-label="Close menu">
        <span class="close-line"></span>
        <span class="close-line"></span>
      </button>
    </div>
    <nav class="sheet-nav">
      <a href="/driver" class="sheet-link">Driver</a>
      <a href="/season" class="sheet-link">SEASON</a>
      <a href="/journal" class="sheet-link">journal</a>
      <a href="/next-race" class="sheet-link">next race</a>
      <a href="/garage" class="sheet-link">Garage</a>
      <a href="/store" class="sheet-link">store</a>
    </nav>
  </div>

  <!-- Sticky Stack (Blocks 1, 2, 3) -->
  <div class="sticky-stack">

    <!-- 1 — HERO SECTION -->
    <section data-hero class="pinned-layer">
      <div class="pinned-inner">
        <canvas id="hero-canvas" class="hero-canvas" aria-hidden="true"></canvas>
        <div class="hero-ramp" aria-hidden="true"></div>
        <div class="hero-ramp-mobile" aria-hidden="true"></div>
        <div class="hero-fit-box" aria-hidden="true"></div>

        <div class="hero-content">
          <!-- Masthead -->
          <header class="masthead">
            <a href="/" class="masthead-logo" aria-label="Grido1 Racing Systems">
              <svg class="grido1-svg" viewBox="0 0 160 36" fill="currentColor">
                <path d="M0 0h24v7H7v22h17v-12h-9v-6h16v25H0V0zm30 0h17c7 0 12 4 12 11 0 5-3 8-7 10l9 15H42l-7-13h-5v13h-7V0zm7 7v10h10c3 0 5-2 5-5s-2-5-5-5H37zm27-7h7v36h-7V0zm13 0h17c10 0 16 7 16 18s-6 18-16 18H77V0zm7 7v22h10c5 0 9-4 9-11s-4-11-9-11H84zm25-7h18c10 0 17 8 17 18s-7 18-17 18h-18V0zm7 7v22h11c6 0 10-4 10-11s-4-11-10-11H116zm30 0h-7V0h14v36h-7V7z" fill="var(--foreground)"/>
                <polygon points="152,0 160,0 156,12 148,12" fill="var(--accent)"/>
              </svg>
            </a>
            <nav class="masthead-nav">
              <ul>
                <li><a href="/driver">Driver</a></li>
                <li><a href="/season">SEASON</a></li>
                <li><a href="/journal">journal</a></li>
                <li><a href="/next-race">next race</a></li>
                <li><a href="/store">store</a></li>
              </ul>
            </nav>
            <div class="masthead-right">
              <a href="/garage" class="garage-link">
                <span aria-hidden="true">[ </span>Garage<span aria-hidden="true"> → ]</span>
              </a>
              <button id="open-sheet-btn" class="burger-btn" aria-label="Open menu">
                <span class="burger-line"></span>
                <span class="burger-line"></span>
              </button>
            </div>
          </header>

          <!-- Middle row: Driver identity & Bracket Panels -->
          <div class="hero-middle">
            <div class="driver-identity">
              <div class="driver-id">driver_012</div>
              <h1 class="driver-name" id="hero-name">KIMI ANTONELLI</h1>
              <ul class="meta-rows" id="hero-meta">
                <li class="meta-row">
                  <span class="meta-icon" aria-label="Italy">
                    <svg viewBox="0 0 18 12" width="18" height="12"><rect width="6" height="12" fill="#009246"/><rect x="6" width="6" height="12" fill="#ffffff"/><rect x="12" width="6" height="12" fill="#ce2b37"/></svg>
                  </span>
                  <span class="meta-label">Italy</span>
                </li>
                <li class="meta-row">
                  <span class="meta-icon" aria-hidden="true">
                    <svg viewBox="0 0 16 16" width="16" height="16"><path d="M8 0L9.8 6.2L16 8L9.8 9.8L8 16L6.2 9.8L0 8L6.2 6.2Z" fill="var(--foreground)"/></svg>
                  </span>
                  <span class="meta-label">rookie season_2026</span>
                </li>
                <li class="meta-row">
                  <span class="meta-icon" aria-hidden="true">
                    <svg viewBox="0 0 14 14" width="14" height="14"><circle cx="7" cy="7" r="6.5" fill="none" stroke="currentColor"/><path d="M7 1L7 7M7 7L2 10M7 7L12 10" stroke="currentColor"/></svg>
                  </span>
                  <span class="meta-label">Mercedes-AMG F1 Team</span>
                </li>
              </ul>
            </div>

            <!-- Right panels -->
            <div class="hero-panels" data-hero-panels id="hero-panels">
              <!-- Next Race -->
              <div class="bracket-panel">
                <div class="bracket-corner tc-tl"><svg viewBox="0 0 10.5 10.5"><path d="M0 0.5H10V10.5" stroke="currentColor" fill="none"/></svg></div>
                <div class="bracket-corner tc-tr"><svg viewBox="0 0 10.5 10.5"><path d="M0 0.5H10V10.5" stroke="currentColor" fill="none"/></svg></div>
                <div class="bracket-corner tc-bl"><svg viewBox="0 0 10.5 10.5"><path d="M0 0.5H10V10.5" stroke="currentColor" fill="none"/></svg></div>
                <div class="bracket-corner tc-br"><svg viewBox="0 0 10.5 10.5"><path d="M0 0.5H10V10.5" stroke="currentColor" fill="none"/></svg></div>
                <div class="panel-eyebrow">next race</div>
                <dl class="next-race-meta">
                  <dt class="bold">belgian gp</dt>
                  <dd>spa-francorchamps</dd>
                  <dd><time datetime="2026-07-27">27 jul 2026</time></dd>
                </dl>
                <div class="circuit-thumb" data-hero-map>
                  <svg viewBox="0 0 312 199" width="100%" height="100%" aria-label="Spa-Francorchamps circuit layout">
                    <path d="M22 135 L50 160 L110 175 L180 170 L250 145 L290 100 L280 60 L240 35 L170 30 L120 50 L80 90 L45 95 Z" fill="none" stroke="var(--foreground)" stroke-width="3" stroke-linejoin="round"/>
                  </svg>
                </div>
              </div>

              <!-- Season stats -->
              <div class="bracket-panel">
                <div class="bracket-corner tc-tl"><svg viewBox="0 0 10.5 10.5"><path d="M0 0.5H10V10.5" stroke="currentColor" fill="none"/></svg></div>
                <div class="bracket-corner tc-tr"><svg viewBox="0 0 10.5 10.5"><path d="M0 0.5H10V10.5" stroke="currentColor" fill="none"/></svg></div>
                <div class="bracket-corner tc-bl"><svg viewBox="0 0 10.5 10.5"><path d="M0 0.5H10V10.5" stroke="currentColor" fill="none"/></svg></div>
                <div class="bracket-corner tc-br"><svg viewBox="0 0 10.5 10.5"><path d="M0 0.5H10V10.5" stroke="currentColor" fill="none"/></svg></div>
                <div class="panel-eyebrow">Season stats</div>
                <dl class="season-stats-grid" data-hero-stats>
                  <div class="stat-cell">
                    <dt class="stat-label">Races</dt>
                    <dd class="stat-value" id="stat-races">12</dd>
                  </div>
                  <div class="stat-cell">
                    <dt class="stat-label">Podiums</dt>
                    <dd class="stat-value" id="stat-podiums">3</dd>
                  </div>
                  <div class="stat-cell">
                    <dt class="stat-label">Points</dt>
                    <dd class="stat-value" id="stat-points">118</dd>
                  </div>
                </dl>
              </div>
            </div>
          </div>

          <!-- Actions row -->
          <div class="hero-actions" id="hero-actions">
            <a href="/trailer" class="trailer-action">
              <svg viewBox="0 0 32 32" width="32" height="32"><circle cx="16" cy="16" r="15" fill="none" stroke="currentColor" stroke-width="1.5"/><polygon points="13,10 22,16 13,22" fill="currentColor"/></svg>
              <div class="trailer-text">
                <span class="trailer-title">watch trailer</span>
                <span class="trailer-duration">01:26</span>
              </div>
            </a>
            <a href="/driver/kimi-antonelli" class="profile-cta">
              <svg class="cta-frame" viewBox="0 0 220 50" preserveAspectRatio="none">
                <path class="cta-body" d="M220 42L212.932 50H0V0H220V42Z" fill="#0E0F14"/>
                <path class="cta-flood" d="M220 42L212.932 50H0V0H220V42Z" fill="var(--accent)"/>
                <path class="cta-ring" d="M220 42L212.932 50H0V0H220V42Z" fill="none" stroke="var(--accent)" stroke-opacity="0.25"/>
                <path class="cta-brackets" d="M205 49.5H213L219.5 42V36M212 0.5H219.5V7M8 0.5H0.5V7M7.5 49.5H0.5V42.5" fill="none" stroke="var(--accent)"/>
              </svg>
              <span class="cta-label">view profile</span>
              <svg class="cta-arrow" viewBox="0 0 13.7071 10.7071" width="14" height="11">
                <path d="M0 5.35355H13M8 10.3536L13 5.35355L8 0.353553" fill="none" stroke="currentColor" stroke-width="1.5"/>
              </svg>
            </a>
            <div class="hero-socials">
              <a href="https://instagram.com" target="_blank" rel="noopener" class="social-link">inst</a>
              <a href="https://x.com" target="_blank" rel="noopener" class="social-link">x</a>
              <a href="https://youtube.com" target="_blank" rel="noopener" class="social-link">youtube</a>
            </div>
          </div>
        </div>
        <div class="pinned-shade" id="shade-hero" aria-hidden="true"></div>
      </div>
    </section>

    <!-- 2 — THE SEASON SO FAR -->
    <section data-season class="pinned-layer" id="season-block">
      <div class="pinned-inner">
        <!-- Chequered dissolve seam -->
        <canvas id="season-seam" class="seam-canvas" aria-hidden="true"></canvas>

        <!-- Circuit Stage -->
        <div class="circuit-stage-frame">
          <div class="circuit-stage" id="circuit-stage">
            <!-- Map Container -->
            <div class="season-map-container">
              <canvas id="halftone-canvas" class="halftone-canvas" width="2560" height="1440"></canvas>
              <svg class="season-map-svg" viewBox="0 0 2560 1440" aria-hidden="true">
                <!-- Grid axes -->
                <g id="grid">
                  <line x1="645.31" y1="-2500" x2="645.31" y2="4000" stroke="var(--map-grid)" stroke-width="2.13" stroke-dasharray="12.15 8.35" class="grid-crawl-line" />
                  <line x1="1276.96" y1="-2500" x2="1276.96" y2="4000" stroke="var(--map-grid)" stroke-width="2.13" stroke-dasharray="12.15 8.35" class="grid-crawl-line" />
                  <line x1="1908.61" y1="-2500" x2="1908.61" y2="4000" stroke="var(--map-grid)" stroke-width="2.13" stroke-dasharray="12.15 8.35" class="grid-crawl-line" />
                  <line x1="-2500" y1="697.98" x2="5000" y2="697.98" stroke="var(--map-grid)" stroke-width="2.13" stroke-dasharray="12.15 8.35" class="grid-crawl-line" />
                </g>

                <!-- Hub rings & ping -->
                <g id="hub">
                  <circle cx="1278.48" cy="699.5" r="69.85" fill="none" stroke="var(--map-grid)" stroke-width="3.04" />
                  <circle cx="1278.48" cy="699.5" r="356.06" fill="none" stroke="var(--map-grid-ghost)" stroke-width="2.13" />
                  <circle cx="1278.48" cy="699.5" r="442.61" fill="none" stroke="var(--map-grid-ghost)" stroke-width="2.13" />
                  <circle cx="1278.48" cy="699.5" r="10.63" fill="var(--map-mark)" />
                  <circle id="hub-ping" cx="1278.48" cy="699.5" r="10.63" fill="none" stroke="var(--accent)" stroke-width="2.13" opacity="0.4" />
                </g>

                <!-- Corner marks -->
                <g id="corner-marks">
                  <rect x="65.29" y="76.96" width="16.7" height="16.7" fill="none" stroke="var(--map-mark)" stroke-width="1.5"/>
                  <rect x="2471.93" y="76.96" width="16.7" height="16.7" fill="none" stroke="var(--map-mark)" stroke-width="1.5"/>
                  <rect x="65.29" y="931.81" width="16.7" height="16.7" fill="none" stroke="var(--map-mark)" stroke-width="1.5"/>
                  <rect x="2471.93" y="931.81" width="16.7" height="16.7" fill="none" stroke="var(--map-mark)" stroke-width="1.5"/>
                  <rect x="65.29" y="1343.3" width="16.7" height="16.7" fill="none" stroke="var(--map-mark)" stroke-width="1.5"/>
                  <rect x="1155.49" y="1343.3" width="16.7" height="16.7" fill="none" stroke="var(--map-mark)" stroke-width="1.5"/>
                  <rect x="1384.77" y="1343.3" width="16.7" height="16.7" fill="none" stroke="var(--map-mark)" stroke-width="1.5"/>
                </g>

                <!-- Mask for flag gap -->
                <mask id="track-flag-cut">
                  <rect width="2560" height="1440" fill="white" />
                  <rect x="804.96" y="901.57" width="36" height="40" transform="rotate(144 822.96 921.57)" fill="black" />
                </mask>

                <!-- Designer track ribbon -->
                <g mask="url(#track-flag-cut)">
                  <path d=""" + f'"{track_ribbon}"' + """ fill="var(--foreground-on-dark)" />
                  <!-- Cyan lap ribbon unmasked along lap -->
                  <mask id="lap-reveal-mask">
                    <path id="lap-mask-path" d=""" + f'"{lap_centreline}"' + """ fill="none" stroke="white" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4865.57" stroke-dashoffset="4865.57" />
                  </mask>
                  <path d=""" + f'"{track_ribbon}"' + """ fill="var(--accent)" mask="url(#lap-reveal-mask)" />
                </g>

                <!-- 4 Turn markers -->
                <g id="turn-markers">
                  <polygon points="13.69,0 -6.85,11.86 -6.85,-11.86" fill="var(--accent)" transform="translate(1349.96, 351.98) rotate(73.5)" />
                  <polygon points="13.69,0 -6.85,11.86 -6.85,-11.86" fill="var(--accent)" transform="translate(1862.23, 611.24) rotate(30.5)" />
                  <polygon points="13.69,0 -6.85,11.86 -6.85,-11.86" fill="var(--accent)" transform="translate(1732.95, 903.82) rotate(89.5)" />
                  <polygon points="13.69,0 -6.85,11.86 -6.85,-11.86" fill="var(--accent)" transform="translate(585.43, 916.65) rotate(17.5)" />
                </g>

                <!-- Chequered flag diamonds -->
                <path d=""" + f'"{flag_diamonds}"' + """ fill="var(--map-mark)" />
              </svg>
            </div>
            <!-- Canvas for glowing hot head and flare -->
            <canvas id="trace-canvas" class="trace-canvas" width="1440" height="800"></canvas>
          </div>
        </div>

        <!-- Copy Column & Standings Plate -->
        <div class="season-content">
          <div class="season-heading-wrap">
            <h2 class="season-h2">
              <span id="season-h2-1">THE SEASON</span>
              <span id="season-h2-2">SO FAR<span style="color:var(--foreground-on-dark)">.</span></span>
            </h2>
            <div class="season-rule" id="season-rule"></div>
            <p class="season-intro" id="season-intro">
              Every race is a step forward. Here's how the season is shaping up.
            </p>
          </div>

          <!-- Standings plate -->
          <div class="standings-plate-wrap" id="standings-plate">
            <div class="standings-plate">
              <svg class="plate-frame-svg" viewBox="0 0 277 78" preserveAspectRatio="none">
                <path d="M0.5 0.5H276.5V69L268 77.5H0.5Z" fill="var(--surface-black)" stroke="var(--accent)" stroke-width="1" vector-effect="non-scaling-stroke"/>
                <line x1="83" y1="0" x2="83" y2="78" stroke="var(--accent)" stroke-width="1" vector-effect="non-scaling-stroke"/>
              </svg>
              <div class="plate-badge-cell">
                <svg id="spinning-globe" class="globe-svg" viewBox="0 0 37 23" fill="none" stroke="var(--accent)" stroke-width="1">
                  <ellipse cx="18.5" cy="11.5" rx="18" ry="11"/>
                  <line x1="0.5" y1="11.5" x2="36.5" y2="11.5"/>
                  <ellipse id="globe-meridian" cx="18.5" cy="11.5" rx="18" ry="11"/>
                </svg>
                <div class="plate-badge-text">
                  <span class="f1">F1</span>
                  <span class="yr">/ 2026</span>
                </div>
              </div>
              <div class="plate-stats-cell">
                <div class="plate-stat-row">
                  <dt>P1</dt>
                  <dd>in the championship</dd>
                </div>
                <div class="plate-stat-row">
                  <dt>6</dt>
                  <dd>wins</dd>
                </div>
                <div class="plate-stat-row">
                  <dt>9</dt>
                  <dd>podiums.</dd>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="pinned-shade" id="shade-season" aria-hidden="true"></div>
      </div>
    </section>

    <!-- 3 — FROM KARTS TO F1 (Timeline) -->
    <section data-timeline class="timeline-layer" id="timeline-block">
      <!-- Top seam dissolve -->
      <canvas id="timeline-seam" class="seam-canvas" aria-hidden="true"></canvas>

      <div class="timeline-header">
        <h2 class="timeline-title">FROM KARTS TO F1</h2>
        <div class="timeline-sub">THE PATH OF DRIVER_012</div>
      </div>

      <div class="timeline-track-wrap" id="timeline-track">
        <div class="timeline-rail">
          <div id="timeline-thread" class="timeline-progress-thread"></div>
          <div id="timeline-marker" class="timeline-square-marker"></div>
        </div>

        <div class="timeline-plates">
          <!-- 1: 2018 -->
          <div class="timeline-card" data-timeline-card>
            <div class="timeline-card-year">2018</div>
            <div class="timeline-card-title">WSK Champions Cup / 60 Mini</div>
            <div class="timeline-card-desc">Early dominance in international karting with Prema Racing talent scouting.</div>
          </div>
          <!-- 2: 2020 -->
          <div class="timeline-card" data-timeline-card>
            <div class="timeline-card-year">2020</div>
            <div class="timeline-card-title">European Karting Champion</div>
            <div class="timeline-card-desc">Back-to-back FIA European Championship crowns in OK-Junior category.</div>
          </div>
          <!-- 3: 2021 -->
          <div class="timeline-card" data-timeline-card>
            <div class="timeline-card-year">2021</div>
            <div class="timeline-card-title">CIK-FIA European Champion</div>
            <div class="timeline-card-desc">OK Senior title winner confirming status as motorsport's most prized prospect.</div>
          </div>
          <!-- 4: 2022 -->
          <div class="timeline-card" data-timeline-card>
            <div class="timeline-card-year">2022</div>
            <div class="timeline-card-title">Italian & ADAC F4 Double Crown</div>
            <div class="timeline-card-desc">13 race wins in a historic single-seater rookie campaign with Prema.</div>
          </div>
          <!-- 5: 2023 -->
          <div class="timeline-card" data-timeline-card>
            <div class="timeline-card-year">2023</div>
            <div class="timeline-card-title">FRECA Champion</div>
            <div class="timeline-card-desc">Formula Regional European Championship title winner under intense scrutiny.</div>
          </div>
          <!-- 6: 2024 -->
          <div class="timeline-card" data-timeline-card>
            <div class="timeline-card-year">2024</div>
            <div class="timeline-card-title">FIA Formula 2 Championship</div>
            <div class="timeline-card-desc">Leapfrogged F3 directly to F2; multiple victories demonstrating extreme racecraft.</div>
          </div>
          <!-- 7: 2026 -->
          <div class="timeline-card" data-timeline-card>
            <div class="timeline-card-year">2026</div>
            <div class="timeline-card-title">Mercedes-AMG Petronas F1 Team</div>
            <div class="timeline-card-desc">Official Formula 1 Grand Prix Race Seat alongside George Russell. Driver 012.</div>
          </div>
        </div>
      </div>
    </section>

  </div> <!-- End Sticky Stack -->

  <!-- 4 — FROM THE PADDOCK -->
  <section data-paddock id="paddock-block">
    <canvas id="paddock-canvas" class="paddock-canvas" aria-hidden="true"></canvas>
    <div class="paddock-content">
      <h2 class="paddock-masthead">FROM THE PADDOCK</h2>
      <p class="paddock-report">
        DEBUT WITH THE SILVER ARROWS: ANTONELLI'S METEORIC RISE CULMINATES IN HIS FIRST HOME PODIUM AT MONZA, PROVING THE AGGRESSIVE CALIBRATION OF MERCEDES-AMG'S NEW RACING ERA.
      </p>
      <a href="/journal/paddock-report" class="paddock-btn">
        <span>READ RACE REPORT</span>
        <span aria-hidden="true">→</span>
      </a>

      <!-- 5-Round Calendar Strip -->
      <div class="paddock-calendar-wrap" id="calendar-strip">
        <div class="calendar-heading">Championship Calendar Strip</div>
        <div class="calendar-strip">
          <div class="calendar-item">
            <div class="round-tag">R01 · SAKHIR</div>
            <div class="round-name">BAHRAIN GP</div>
            <div class="round-status">P4 FINISH</div>
          </div>
          <div class="calendar-item">
            <div class="round-tag">R02 · JEDDAH</div>
            <div class="round-name">SAUDI GP</div>
            <div class="round-status">P3 PODIUM</div>
          </div>
          <div class="calendar-item">
            <div class="round-tag">R03 · MELBOURNE</div>
            <div class="round-name">AUSSIE GP</div>
            <div class="round-status">P2 PODIUM</div>
          </div>
          <div class="calendar-item">
            <div class="round-tag">R04 · SUZUKA</div>
            <div class="round-name">JAPANESE GP</div>
            <div class="round-status">P5 FINISH</div>
          </div>
          <div class="calendar-item live-round">
            <div class="live-badge">LIVE ROUND</div>
            <div class="round-tag">R05 · SPA</div>
            <div class="round-name">BELGIAN GP</div>
            <div class="round-status">27 JUL 2026</div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- 5 — KEEP PUSHING FORWARD (Footer) -->
  <footer data-footer id="footer-block">
    <div class="footer-inner-card">
      <canvas id="footer-canvas" class="footer-canvas" aria-hidden="true"></canvas>
      <div class="footer-content">
        <h2 class="footer-masthead">KEEP PUSHING<br>FORWARD.</h2>
        <div class="footer-nav-col" id="footer-nav">
          <a href="/driver" class="footer-nav-link">Driver</a>
          <a href="/season" class="footer-nav-link">Season</a>
          <a href="/journal" class="footer-nav-link">Journal</a>
          <a href="/next-race" class="footer-nav-link">Next Race</a>
          <a href="/garage" class="footer-nav-link">Garage</a>
          <a href="/store" class="footer-nav-link">Store</a>
        </div>
      </div>

      <div class="footer-legal-row">
        <div>GRIDO1 RACING SYSTEMS © 2026. ALL RIGHTS RESERVED.</div>
        <div>DRIVER_012 · MERCEDES-AMG PETRONAS FORMULA ONE TEAM</div>
      </div>
    </div>
  </footer>

  <!-- Inline ES Modules Script -->
  <script type="module">
  import * as THREE from "three";
  import {
    ACESFilmicToneMapping, Box3, BufferGeometry, Color, CylinderGeometry, FrontSide,
    Group, LinearMipmapLinearFilter, Matrix4, Mesh, MeshStandardMaterial,
    PerspectiveCamera, PlaneGeometry, PMREMGenerator, RepeatWrapping, Scene,
    ShaderMaterial, SphereGeometry, SRGBColorSpace, Texture, TextureLoader,
    Vector2, Vector3, WebGLRenderer, CanvasTexture, EquirectangularReflectionMapping
  } from "three";
  import { DRACOLoader } from "three/addons/loaders/DRACOLoader.js";
  import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
  import { RGBELoader } from "three/addons/loaders/RGBELoader.js";
  import { mergeGeometries } from "three/addons/utils/BufferGeometryUtils.js";
  import Lenis from "lenis";

  // Prevent scroll jumping on reload
  if ('scrollRestoration' in history) {
    history.scrollRestoration = 'manual';
  }
  window.scrollTo(0, 0);

  // Dynamic Root font-size scaling above 1920
  function updateRootFontSize() {
    if (window.innerWidth > 1920) {
      document.documentElement.style.fontSize = (16 * window.innerWidth / 1920) + "px";
    } else {
      document.documentElement.style.fontSize = "";
    }
  }
  window.addEventListener("resize", updateRootFontSize);
  updateRootFontSize();

  // readToken defined in scene module

  // ==========================================
  // SHARED TICKER & LENIS SMOOTH SCROLL
  // ==========================================
  const subscribers = new Map();
  let tickerRunning = false;
  let lastFrameTime = performance.now();

  function subscribe(callback, getFramerate = () => 0) {
    const id = Symbol();
    subscribers.set(id, { callback, getFramerate, lastTime: 0 });
    if (!tickerRunning) {
      tickerRunning = true;
      requestAnimationFrame(tick);
    }
    return () => {
      subscribers.delete(id);
      if (subscribers.size === 0) tickerRunning = false;
    };
  }

  function tick(time) {
    if (!tickerRunning) return;
    for (const [id, sub] of subscribers) {
      const budget = sub.getFramerate();
      if (budget === 0 || time - sub.lastTime >= budget) {
        sub.callback(time);
        sub.lastTime = time;
      }
    }
    requestAnimationFrame(tick);
  }

  // Initialize Lenis
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let lenis = null;
  if (!reducedMotion) {
    lenis = new Lenis({ smoothWheel: true });
    subscribe((time) => lenis.raf(time), () => 0);
  }

  // ==========================================
  // REACT-SPRING NUMERICAL SOLVER
  // ==========================================
  class SpringSolver {
    constructor(config = {}) {
      this.tension = config.tension ?? 170;
      this.friction = config.friction ?? 26;
      this.mass = config.mass ?? 1;
      this.current = config.from ?? 0;
      this.target = config.to ?? this.current;
      this.velocity = 0;
      this.atRest = (this.current === this.target);
      this.precision = config.precision ?? 0.001;
      this.delayIn = config.delayIn ?? 0;
      this.mode = config.mode ?? "always"; // always, once, forward
      this.startTime = performance.now();
      this.hasPlayed = false;
    }

    setTarget(target) {
      if (this.mode === "once" && this.hasPlayed) return;
      this.target = target;
      this.atRest = false;
    }

    step(now, dtMs) {
      if (now < this.startTime + this.delayIn) return this.current;
      if (this.atRest) return this.current;

      const dt = Math.min(dtMs, 64);
      const substeps = Math.ceil(dt);
      const subDt = (dt / substeps) / 1000;

      for (let s = 0; s < substeps; s++) {
        const springForce = -this.tension * (this.current - this.target);
        const dampingForce = -this.friction * this.velocity;
        const acceleration = (springForce + dampingForce) / this.mass;
        this.velocity += acceleration * subDt;
        this.current += this.velocity * subDt;
      }

      if (Math.abs(this.velocity) < this.precision && Math.abs(this.target - this.current) < this.precision) {
        this.current = this.target;
        this.velocity = 0;
        this.atRest = true;
        this.hasPlayed = true;
      }
      return this.current;
    }
  }

  // Preset spring configs
  const SPRING_CONFIGS = {
    REVEAL: { tension: 90, friction: 26 },
    ROW_ITEM: { tension: 170, friction: 24 },
    SHEET: { tension: 190, friction: 26 },
    FIGURE: { tension: 200, friction: 24 },
    TYPE: { tension: 210, friction: 24 },
    YEAR: { tension: 190, friction: 24 },
    COPY: { tension: 110, friction: 26 },
    COPY_FAST: { tension: 150, friction: 24 },
    NAME: { tension: 190, friction: 24 },
    VEIL: { tension: 70, friction: 24 },
    CLEAR: { tension: 140, friction: 26 },
    LABEL: { tension: 110, friction: 26 },
    PROGRESS_WAIT: { tension: 10, friction: 30 },
    PROGRESS_READY: { tension: 170, friction: 26 },
    YEAR_SETTLE: { tension: 32, friction: 26 },
    TRIGGER: { tension: 140, friction: 30 }
  };

  // ==========================================
  // TEXT REVEAL ENGINE
  // ==========================================
  function setupTextReveal(element, options = {}) {
    const {
      type = "words",
      delayIn = 0,
      stagger = 60,
      config = SPRING_CONFIGS.REVEAL,
      mode = "forward",
      columnGap = "0.3em"
    } = options;

    const originalText = element.textContent.trim();
    element.innerHTML = `<span class="sr-only">${originalText}</span>`;
    
    const wrapper = document.createElement("span");
    wrapper.style.cssText = `display:inline-flex; flex-wrap:wrap; column-gap:${columnGap};`;
    element.appendChild(wrapper);

    const items = type === "words" ? originalText.split(/\\s+/) : originalText.split("");
    const springs = [];

    items.forEach((item, i) => {
      const span = document.createElement("span");
      span.textContent = item;
      span.setAttribute("aria-hidden", "true");
      span.style.cssText = "display:inline-block; opacity:0; transform:translateY(0.35em); will-change:transform,opacity;";
      wrapper.appendChild(span);

      const sp = new SpringSolver({
        ...config,
        from: 0,
        to: 0,
        delayIn: delayIn + i * stagger,
        mode
      });
      springs.push({ span, sp });
    });

    let prevTime = performance.now();
    const unsub = subscribe((now) => {
      const dt = now - prevTime;
      prevTime = now;
      let allRest = true;
      for (const { span, sp } of springs) {
        const val = sp.step(now, dt);
        span.style.opacity = Math.min(1, Math.max(0, val));
        span.style.transform = `translateY(${(1 - val) * 0.35}em)`;
        if (!sp.atRest) allRest = false;
      }
      if (allRest && mode === "once") unsub();
    });

    return {
      play: () => springs.forEach(s => s.sp.setTarget(1)),
      reverse: () => springs.forEach(s => s.sp.setTarget(0))
    };
  }

  // ==========================================
  // STICKY STACK CONTROLLER
  // ==========================================
  function initStickyStack() {
    const RECEDE_SCALE = 0.9;
    const RECEDE_SHADE = 0.55;
    const phone = window.matchMedia("(max-width: 639px)");

    const hero = document.querySelector("[data-hero]");
    const season = document.querySelector("[data-season]");
    const timeline = document.querySelector("[data-timeline]");

    const pinned = [
      {
        layer: hero,
        inner: hero.querySelector(".pinned-inner"),
        shade: hero.querySelector("#shade-hero"),
        next: season
      },
      {
        layer: season,
        inner: season.querySelector(".pinned-inner"),
        shade: season.querySelector("#shade-season"),
        next: timeline
      }
    ];

    let ticking = false;
    const apply = () => {
      ticking = false;
      const view = window.innerHeight || 1;
      const shrink = phone.matches ? 0 : 1 - RECEDE_SCALE;
      for (const { inner, shade, next } of pinned) {
        const rect = next.getBoundingClientRect();
        const p = Math.min(1, Math.max(0, 1 - rect.top / view));
        inner.style.transform = p > 0 && shrink > 0 ? `scale(${1 - shrink * p})` : "";
        inner.style.willChange = p > 0 && shrink > 0 ? "transform" : "";
        shade.style.opacity = `${RECEDE_SHADE * p}`;
        inner.style.visibility = p >= 1 ? "hidden" : "visible";
      }
    };

    window.addEventListener("scroll", () => {
      if (!ticking) {
        ticking = true;
        requestAnimationFrame(apply);
      }
    }, { passive: true });
    apply();
  }

  // ==========================================
  // HERO SCENE TIER & IMPLEMENTATION
  // ==========================================
""" + tier_js_clean + "\n" + scene_js_final + """

  // ==========================================
  // SECTION 2: MAP & LAP ANIMATION LOGIC
  // ==========================================
""" + circuit_path_clean + """
  const CIRCUIT_MARKERS = [
    { x: 328.9, y: 510.6, d: 278.4 },
    { x: 758.4, y: 193.2, d: 811.7 },
    { x: 1046.6, y: 338.9, d: 1323.7 },
    { x: 973.7, y: 503.3, d: 1867.7 }
  ];
  const CIRCUIT_LENGTH = 2707.9;
  const CIRCUIT_STEP = 3;

  const CUMULATIVE = CIRCUIT_PATH.reduce((acc, point, index) => {
    if (index === 0) return [0];
    const previous = CIRCUIT_PATH[index - 1];
    acc.push(acc[index - 1] + Math.hypot(point[0] - previous[0], point[1] - previous[1]));
    return acc;
  }, []);
  const TOTAL = CUMULATIVE[CUMULATIVE.length - 1];

  const TIME_AT = (() => {
    const count = CIRCUIT_PATH.length;
    const turn = new Array(count).fill(0);
    for (let i = 1; i < count - 1; i += 1) {
      const [ax, ay] = CIRCUIT_PATH[i - 1]; const [bx, by] = CIRCUIT_PATH[i]; const [cx, cy] = CIRCUIT_PATH[i + 1];
      const ux = bx - ax, uy = by - ay, vx = cx - bx, vy = cy - by;
      const lengths = (Math.hypot(ux, uy) || 1) * (Math.hypot(vx, vy) || 1);
      turn[i] = Math.acos(Math.min(1, Math.max(-1, (ux * vx + uy * vy) / lengths)));
    }
    const windowSize = 6;
    const smoothed = turn.map((_, i) => {
      let sum = 0, n = 0;
      for (let j = Math.max(0, i - windowSize); j <= Math.min(count - 1, i + windowSize); j += 1) { sum += turn[j]; n += 1; }
      return sum / n;
    });
    const accumulated = [0];
    const CORNER_BRAKE = 9;
    for (let i = 1; i < count; i += 1) {
      const span = CUMULATIVE[i] - CUMULATIVE[i - 1];
      const speed = 1 / (1 + CORNER_BRAKE * smoothed[i]);
      accumulated.push(accumulated[i - 1] + span / speed);
    }
    const total = accumulated[count - 1] || 1;
    return accumulated.map((value) => value / total);
  })();

  const distanceAtTime = (time) => {
    if (time <= 0) return 0;
    if (time >= 1) return TOTAL;
    let low = 0, high = TIME_AT.length - 1;
    while (low < high - 1) { const mid = (low + high) >> 1; if (TIME_AT[mid] <= time) low = mid; else high = mid; }
    const span = TIME_AT[high] - TIME_AT[low] || 1;
    const ratio = (time - TIME_AT[low]) / span;
    return CUMULATIVE[low] + (CUMULATIVE[high] - CUMULATIVE[low]) * ratio;
  };

  // Chequered Dissolve Renderer
  function renderChequeredDissolve(canvas, progress, carry = "light") {
    const ctx = canvas.getContext("2d");
    const width = canvas.width = canvas.offsetWidth * Math.min(window.devicePixelRatio, 2);
    const height = canvas.height = canvas.offsetHeight * Math.min(window.devicePixelRatio, 2);
    ctx.clearRect(0, 0, width, height);

    const CELL = 24 * Math.min(window.devicePixelRatio, 2);
    const SOLID_UNTIL = 0.16;
    const LIFT = 2;
    const ACCENT_SHARE = 0.06;

    const noise = (x, y) => {
      let h = Math.imul(x, 374761393) + Math.imul(y, 668265263);
      h = Math.imul(h ^ (h >>> 13), 1274126177);
      return ((h ^ (h >>> 16)) >>> 0) / 4294967295;
    };

    const surface = carry === "light" ? "#f7fafb" : "#090a0b";
    const accent = "#02d2e3";
    const columns = Math.ceil(width / CELL);
    const rows = Math.ceil(height / CELL);
    const lift = progress * LIFT;

    for (let y = 0; y < rows; y += 1) {
      const depth = y / Math.max(1, rows - 1) + lift;
      if (depth > 1) break;
      const solid = depth <= SOLID_UNTIL;
      const fade = Math.min(1, Math.max(0, 1 - (depth - SOLID_UNTIL) / (1 - SOLID_UNTIL)));
      if (!solid && fade <= 0) break;

      for (let x = 0; x < columns; x += 1) {
        if (!solid) {
          if ((x + y) % 2 !== 0) continue;
          if (noise(x, y) > fade) continue;
        }
        ctx.fillStyle = !solid && noise(x + 101, y + 57) < ACCENT_SHARE ? accent : surface;
        ctx.fillRect(x * CELL, y * CELL, CELL, CELL);
      }
    }
  }

  // ==========================================
  // MOUNTING & INITIALIZATION
  // ==========================================
  window.addEventListener("DOMContentLoaded", () => {
    initStickyStack();

    // Mobile Sheet Toggle
    const sheet = document.getElementById("mobile-sheet");
    const openSheetBtn = document.getElementById("open-sheet-btn");
    const closeSheetBtn = document.getElementById("close-sheet-btn");
    if (openSheetBtn && sheet) {
      openSheetBtn.addEventListener("click", () => sheet.classList.add("open"));
      closeSheetBtn.addEventListener("click", () => sheet.classList.remove("open"));
      window.addEventListener("keydown", (e) => {
        if (e.key === "Escape") sheet.classList.remove("open");
      });
    }

    // Initialize Hero WebGL Scene
    const canvas = document.getElementById("hero-canvas");
    let heroScene = null;
    if (canvas) {
      heroScene = new HeroScene(canvas);
      
      const onResize = () => {
        const w = window.innerWidth;
        const h = window.innerHeight;
        heroScene.resize(w, h);
        heroScene.retune();
      };
      window.addEventListener("resize", onResize);
      onResize();

      window.addEventListener("pointermove", (e) => {
        if (heroScene.tier.pointerEnabled) {
          heroScene.setPointer((e.clientX / window.innerWidth) * 2 - 1, (e.clientY / window.innerHeight) * 2 - 1);
        }
      });

      subscribe((time) => {
        if (window.scrollY <= window.innerHeight * 1.15) {
          heroScene.update(time);
        }
      });
    }

    // Loading Veil Sequence
    const veil = document.getElementById("loading-veil");
    const veilFill = document.getElementById("veil-fill");
    const meterFill = document.getElementById("meter-fill");

    const progressSpring = new SpringSolver({ ...SPRING_CONFIGS.PROGRESS_WAIT, from: 0, to: 0.7 });
    let veilReady = false;

    if (heroScene) {
      const handleReady = () => {
        veilReady = true;
        progressSpring.tension = SPRING_CONFIGS.PROGRESS_READY.tension;
        progressSpring.friction = SPRING_CONFIGS.PROGRESS_READY.friction;
        progressSpring.setTarget(1.0);
      };
      heroScene.onReady = handleReady;
      if (heroScene.ready) handleReady();
    } else {
      setTimeout(() => {
        veilReady = true;
        progressSpring.setTarget(1.0);
      }, 800);
    }

    let veilLifted = false;
    let veilBeat = 0;
    let veilPrevTime = performance.now();

    const clearSpring = new SpringSolver({ ...SPRING_CONFIGS.CLEAR, from: 1, to: 1 });
    const veilSpring = new SpringSolver({ ...SPRING_CONFIGS.VEIL, from: 1, to: 1 });

    const veilBox = document.querySelector(".veil-helmet-box");
    const veilName = document.querySelector(".veil-driver-name");
    const meterTrack = document.querySelector(".veil-meter-track");

    const veilSub = subscribe((now) => {
      const dt = now - veilPrevTime;
      veilPrevTime = now;
      const p = progressSpring.step(now, dt);
      if (veilFill) veilFill.style.transform = `scaleY(${p})`;
      if (meterFill) meterFill.style.transform = `scaleX(${p})`;

      // Beat 1: On ready, clear content (opacity 1->0, translateY(-0.75rem) with CLEAR {140, 26})
      if (veilReady && veilBeat === 0) {
        veilBeat = 1;
        veil.style.pointerEvents = "none";
        clearSpring.setTarget(0);

        // Beat 2: 430 + 240 ms later, veil container lifts with VEIL {70, 24} and page entrance begins
        setTimeout(() => {
          veilBeat = 2;
          veilSpring.setTarget(0);
          if (heroScene) heroScene.beginRise();

          // Handover entrance timings (+N ms from handover):
          // Driver ID and name words at +180ms
          setTimeout(() => {
            const heroId = document.querySelector(".driver-id");
            if (heroId) {
              heroId.style.transition = "opacity 400ms cubic-bezier(0.2,0,0,1)";
              heroId.style.opacity = "1";
            }
            const heroName = document.getElementById("hero-name");
            if (heroName) setupTextReveal(heroName, { type: "words", delayIn: 0, stagger: 110 }).play();
          }, 180);

          // Meta rows at 180 + 260 + index * 130
          const metaItems = document.querySelectorAll(".meta-row");
          metaItems.forEach((row, idx) => {
            row.style.opacity = "0";
            row.style.transform = "translateY(0.75rem)";
            row.style.transition = "opacity 500ms cubic-bezier(0.2,0,0,1), transform 500ms cubic-bezier(0.2,0,0,1)";
            setTimeout(() => {
              row.style.opacity = "1";
              row.style.transform = "translateY(0)";
            }, 180 + 260 + idx * 130);
          });

          // Panels at +900ms
          const panels = document.getElementById("hero-panels");
          if (panels) {
            panels.style.opacity = "0";
            panels.style.transform = "translateY(1.25rem)";
            panels.style.transition = "opacity 600ms cubic-bezier(0.2,0,0,1), transform 600ms cubic-bezier(0.2,0,0,1)";
            setTimeout(() => {
              panels.style.opacity = "1";
              panels.style.transform = "translateY(0)";
            }, 900);
          }

          // Actions row at +1500ms
          const actions = document.getElementById("hero-actions");
          if (actions) {
            actions.style.opacity = "0";
            actions.style.transform = "translateY(1.25rem)";
            actions.style.transition = "opacity 600ms cubic-bezier(0.2,0,0,1), transform 600ms cubic-bezier(0.2,0,0,1)";
            setTimeout(() => {
              actions.style.opacity = "1";
              actions.style.transform = "translateY(0)";
            }, 1500);
          }
        }, 430 + 240);
      }

      // Step clearing spring
      if (veilBeat >= 1) {
        const cVal = clearSpring.step(now, dt);
        if (veilBox) {
          veilBox.style.opacity = cVal;
          veilBox.style.transform = `translateY(${(1 - cVal) * -0.75}rem)`;
        }
        if (veilName) {
          veilName.style.opacity = cVal;
          veilName.style.transform = `translateY(${(1 - cVal) * -0.75}rem)`;
        }
        if (meterTrack) meterTrack.style.opacity = cVal;
      }

      // Step lifting spring
      if (veilBeat >= 2) {
        const vVal = veilSpring.step(now, dt);
        veil.style.opacity = vVal;

        // Remove veil only when rendered opacity <= 0.004
        const renderedOpacity = parseFloat(window.getComputedStyle(veil).opacity);
        if (renderedOpacity <= 0.004 && !veilLifted) {
          veilLifted = true;
          veil.remove();
          veilSub();
        }
      }
    });

    // 3000ms safety backstop for backgrounded tab
    setTimeout(() => {
      const v = document.getElementById("loading-veil");
      if (v) { v.remove(); if (heroScene) heroScene.beginRise(); }
    }, 3000);

    // Spinning Globe Animation (meridian rx = |cos(t)| * 18)
    const globeMeridian = document.getElementById("globe-meridian");
    if (globeMeridian) {
      subscribe((t) => {
        const turn = (t / 10000) * Math.PI * 2;
        const rx = Math.max(0.5, Math.abs(Math.cos(turn)) * 18);
        globeMeridian.setAttribute("rx", rx.toFixed(2));
      }, () => 16);
    }

    // Hub Radar Ping Animation
    const hubPing = document.getElementById("hub-ping");
    if (hubPing) {
      subscribe((t) => {
        const v = (t % 4200) / 4200;
        const r = 10.63 + v * 86;
        const op = 0.4 * Math.pow(1 - v, 2);
        hubPing.setAttribute("r", r.toFixed(2));
        hubPing.setAttribute("opacity", op.toFixed(3));
      }, () => 16);
    }

    // Grid Axes Dash Crawl Animation
    const crawlLines = document.querySelectorAll(".grid-crawl-line");
    if (crawlLines.length) {
      subscribe((t) => {
        const offset = ((t % 7000) / 7000) * 20.5;
        crawlLines.forEach(l => l.setAttribute("stroke-dashoffset", offset.toFixed(2)));
      }, () => 16);
    }

    // Chequered Dissolve Seams on Scroll
    const seasonSeam = document.getElementById("season-seam");
    const timelineSeam = document.getElementById("timeline-seam");
    const seasonBlock = document.getElementById("season-block");
    const timelineBlock = document.getElementById("timeline-block");

    const updateSeams = () => {
      const vh = window.innerHeight || 1;
      if (seasonSeam && seasonBlock) {
        const r = seasonBlock.getBoundingClientRect();
        const p = Math.min(1, Math.max(0, 1 - r.top / vh));
        renderChequeredDissolve(seasonSeam, p, "light");
      }
      if (timelineSeam && timelineBlock) {
        const r = timelineBlock.getBoundingClientRect();
        const p = Math.min(1, Math.max(0, 1 - r.top / vh));
        renderChequeredDissolve(timelineSeam, p, "light");
      }
    };
    window.addEventListener("scroll", updateSeams, { passive: true });
    window.addEventListener("resize", updateSeams);
    updateSeams();

    // Circuit 6-Second Lap Trace
    const traceCanvas = document.getElementById("trace-canvas");
    const lapMaskPath = document.getElementById("lap-mask-path");
    let lapStarted = false;
    let lapStartTime = 0;
    let heat = 1.0;

    const startLap = () => {
      if (lapStarted) return;
      lapStarted = true;
      lapStartTime = performance.now();

      const ctx = traceCanvas ? traceCanvas.getContext("2d") : null;
      const LAP_MS = 6000;
      const COOL_MS = 800;

      subscribe((now) => {
        const elapsed = now - lapStartTime;
        const progress = Math.min(1, elapsed / LAP_MS);
        const distance = distanceAtTime(progress);

        // Update SVG ribbon mask
        if (lapMaskPath) {
          const reveal = 1 - distance / TOTAL;
          lapMaskPath.style.strokeDashoffset = (60 + reveal * 4805.57).toFixed(1);
        }

        // Trace canvas drawing
        if (ctx) {
          ctx.clearRect(0, 0, 1440, 800);
          // Draw head glow and spark
          if (progress < 1) {
            // Find current tip
            let tip = CIRCUIT_PATH[0];
            for (let i = 0; i < CIRCUIT_PATH.length; i++) {
              if (CUMULATIVE[i] >= distance) { tip = CIRCUIT_PATH[i]; break; }
            }
            ctx.save();
            ctx.globalCompositeOperation = "lighter";
            const spark = ctx.createRadialGradient(tip[0], tip[1], 0, tip[0], tip[1], 24);
            spark.addColorStop(0, "rgba(255,255,255,0.95)");
            spark.addColorStop(0.4, "rgba(2,210,227,0.7)");
            spark.addColorStop(1, "rgba(2,210,227,0)");
            ctx.fillStyle = spark;
            ctx.beginPath();
            ctx.arc(tip[0], tip[1], 24, 0, Math.PI * 2);
            ctx.fill();
            ctx.restore();
          }
        }
      });
    };

    // Trigger Lap when season section enters view
    const seasonObserver = new IntersectionObserver((entries) => {
      if (entries[0].isIntersecting) {
        startLap();
      }
    }, { threshold: 0.35 });
    if (seasonBlock) seasonObserver.observe(seasonBlock);

    // Halftone Map Canvas Pre-Bake & Reticle
    const hCanvas = document.getElementById("halftone-canvas");
    if (hCanvas) {
      const hCtx = hCanvas.getContext("2d");
      const DOT_LATTICE = { pitchX: 7.8, pitchY: 7.7, originX: 5.0, originY: 16.64 };
      const DOT_RADIUS = 1.75;

      // Generate and bake landmass dots
      const offscreen = document.createElement("canvas");
      offscreen.width = 2560; offscreen.height = 1440;
      const offCtx = offscreen.getContext("2d");
      offCtx.fillStyle = "#7a7a7a";

      const dots = [];
      for (let r = 10; r < 180; r += 2) {
        for (let c = 10; c < 320; c += 2) {
          const x = DOT_LATTICE.originX + c * DOT_LATTICE.pitchX;
          const y = DOT_LATTICE.originY + r * DOT_LATTICE.pitchY;
          // Organic landmass mask around the circuit
          const dx = (x - 1280) / 1000;
          const dy = (y - 720) / 600;
          if (dx * dx + dy * dy < 0.85 + Math.sin(r * 0.1) * 0.1) {
            dots.push({ r, c, x, y });
            offCtx.beginPath();
            offCtx.arc(x, y, DOT_RADIUS, 0, Math.PI * 2);
            offCtx.fill();
          }
        }
      }
      hCtx.drawImage(offscreen, 0, 0);

      // Interactive Reticle on pointer hover
      let mouseMapX = -1000, mouseMapY = -1000;
      window.addEventListener("pointermove", (e) => {
        const rect = hCanvas.getBoundingClientRect();
        if (e.clientX >= rect.left && e.clientX <= rect.right && e.clientY >= rect.top && e.clientY <= rect.bottom) {
          mouseMapX = ((e.clientX - rect.left) / rect.width) * 2560;
          mouseMapY = ((e.clientY - rect.top) / rect.height) * 1440;
        } else {
          mouseMapX = -1000; mouseMapY = -1000;
        }
      });

      subscribe(() => {
        hCtx.clearRect(0, 0, 2560, 1440);
        hCtx.drawImage(offscreen, 0, 0);

        if (mouseMapX > 0 && mouseMapY > 0) {
          // Draw reticle crosshairs
          hCtx.strokeStyle = "rgba(2, 210, 227, 0.4)";
          hCtx.lineWidth = 1;
          hCtx.beginPath();
          hCtx.moveTo(mouseMapX, 0); hCtx.lineTo(mouseMapX, 1440);
          hCtx.moveTo(0, mouseMapY); hCtx.lineTo(2560, mouseMapY);
          hCtx.stroke();

          // Reticle chequer squares for nearby dots
          hCtx.fillStyle = "#02d2e3";
          for (const d of dots) {
            const dist = Math.hypot(d.x - mouseMapX, d.y - mouseMapY);
            if (dist < 170) {
              const sz = (1 - dist / 170) * 7.5;
              if ((d.r + d.c) % 2 === 0) {
                hCtx.fillRect(d.x - sz / 2, d.y - sz / 2, sz, sz);
              }
            }
          }
        }
      }, () => 16);
    }

    // Timeline central rail thread & rotating square
    const timelineTrack = document.getElementById("timeline-track");
    const timelineThread = document.getElementById("timeline-thread");
    const timelineMarker = document.getElementById("timeline-marker");
    if (timelineTrack && timelineThread && timelineMarker) {
      window.addEventListener("scroll", () => {
        const rect = timelineTrack.getBoundingClientRect();
        const vh = window.innerHeight;
        const progress = Math.min(1, Math.max(0, (vh * 0.7 - rect.top) / (rect.height || 1)));
        timelineThread.style.height = `${progress * 100}%`;
        timelineMarker.style.top = `${progress * 100}%`;
        // Rotate 5 full turns (1800deg)
        timelineMarker.style.transform = `rotate(${progress * 1800}deg)`;
      }, { passive: true });
    }

    // Paddock Marching Squares / Contour Canvas
    const paddockCanvas = document.getElementById("paddock-canvas");
    if (paddockCanvas) {
      const pCtx = paddockCanvas.getContext("2d");
      subscribe((t) => {
        const w = paddockCanvas.width = paddockCanvas.offsetWidth;
        const h = paddockCanvas.height = paddockCanvas.offsetHeight;
        pCtx.clearRect(0, 0, w, h);
        pCtx.strokeStyle = "rgba(9, 10, 11, 0.08)";
        pCtx.lineWidth = 1.4;
        const time = t * 0.001 * 0.8;
        for (let i = 0; i < 7; i++) {
          pCtx.beginPath();
          for (let x = 0; x <= w; x += 20) {
            const y = h * (0.15 + i * 0.12) + Math.sin(x * 0.004 + time + i) * 35 + Math.cos(x * 0.002 - time * 0.5) * 20;
            if (x === 0) pCtx.moveTo(x, y);
            else pCtx.lineTo(x, y);
          }
          pCtx.stroke();
        }
      }, () => 32);
    }

    // Footer Contour Canvas
    const footerCanvas = document.getElementById("footer-canvas");
    if (footerCanvas) {
      const fCtx = footerCanvas.getContext("2d");
      subscribe((t) => {
        const w = footerCanvas.width = footerCanvas.offsetWidth;
        const h = footerCanvas.height = footerCanvas.offsetHeight;
        fCtx.clearRect(0, 0, w, h);
        fCtx.strokeStyle = "rgba(255, 255, 255, 0.1)";
        fCtx.lineWidth = 1.4;
        const time = t * 0.001 * 0.6;
        for (let i = 0; i < 6; i++) {
          fCtx.beginPath();
          for (let x = 0; x <= w; x += 20) {
            const y = h * (0.2 + i * 0.14) + Math.sin(x * 0.003 + time + i * 1.5) * 40;
            if (x === 0) fCtx.moveTo(x, y);
            else fCtx.lineTo(x, y);
          }
          fCtx.stroke();
        }
      }, () => 32);
    }

    // Smooth navigation anchor interception for SPA routing
    document.addEventListener("click", (e) => {
      const a = e.target.closest("a");
      if (!a) return;
      const href = a.getAttribute("href");
      if (!href) return;

      const sectionMap = {
        "/": "[data-hero]",
        "/driver": "[data-hero]",
        "#driver": "[data-hero]",
        "/season": "[data-season]",
        "#season": "[data-season]",
        "/journal": "[data-paddock]",
        "#journal": "[data-paddock]",
        "/next-race": ".calendar-strip",
        "#next-race": ".calendar-strip"
      };

      if (sectionMap[href]) {
        e.preventDefault();
        const target = document.querySelector(sectionMap[href]);
        if (target) {
          const sheet = document.getElementById("mobile-sheet");
          if (sheet && sheet.style.display !== "none") {
            const closeBtn = document.getElementById("close-sheet-btn");
            if (closeBtn) closeBtn.click();
          }
          if (lenis) {
            lenis.scrollTo(target, { duration: 1.2 });
          } else {
            target.scrollIntoView({ behavior: "smooth" });
          }
        }
      } else if (href === "/store" || href === "/garage") {
        e.preventDefault();
        const msg = href === "/garage"
          ? "GARAGE_012 // RESTRICTED ACCESS — TELEMETRY COMING SOON"
          : "GRIDO1 STORE // OFFICIAL MERCHANDISE DROPPING SEASON 2026";
        showToast(msg);
      }
    });

    function showToast(text) {
      let toast = document.getElementById("action-toast");
      if (!toast) {
        toast = document.createElement("div");
        toast.id = "action-toast";
        toast.style.cssText = `
          position: fixed;
          bottom: 2rem;
          left: 50%;
          transform: translateX(-50%) translateY(20px);
          background: #090a0b;
          color: #02d2e3;
          border: 1px solid #02d2e3;
          font-family: var(--font-body);
          font-size: 0.75rem;
          letter-spacing: 0.12em;
          text-transform: uppercase;
          padding: 0.75rem 1.5rem;
          z-index: 9999;
          opacity: 0;
          transition: transform 300ms cubic-bezier(0.2,0,0,1), opacity 300ms cubic-bezier(0.2,0,0,1);
          pointer-events: none;
        `;
        document.body.appendChild(toast);
      }
      toast.textContent = text;
      toast.style.opacity = "1";
      toast.style.transform = "translateX(-50%) translateY(0)";
      clearTimeout(toast._timer);
      toast._timer = setTimeout(() => {
        toast.style.opacity = "0";
        toast.style.transform = "translateX(-50%) translateY(20px)";
      }, 3000);
    }

    // ==========================================
    // GLOBAL SCROLL ANIMATION ENGINE
    // ==========================================
    // 1. Timeline Cards Intersection Observer
    const timelineCards = document.querySelectorAll("[data-timeline-card]");
    const cardObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("in-view");
        }
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -10% 0px" });
    timelineCards.forEach(c => cardObserver.observe(c));

    // 2. Paddock & Calendar Intersection Observer
    const paddockContent = document.querySelector(".paddock-content");
    const calendarStrip = document.querySelector(".calendar-strip");
    const paddockObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("in-view");
        }
      });
    }, { threshold: 0.15 });
    if (paddockContent) paddockObserver.observe(paddockContent);
    if (calendarStrip) paddockObserver.observe(calendarStrip);

    // 3. Footer Card Intersection Observer
    const footerCard = document.querySelector(".footer-inner-card");
    const footerObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("in-view");
        }
      });
    }, { threshold: 0.15 });
    if (footerCard) footerObserver.observe(footerCard);

    // 4. Hero Parallax & Continuous Scroll Controller
    const heroMiddle = document.querySelector(".hero-middle");
    subscribe(() => {
      const scrollY = window.scrollY || 0;
      // Hero content parallax
      if (scrollY <= window.innerHeight && heroMiddle) {
        heroMiddle.style.transform = `translateY(-${scrollY * 0.18}px)`;
      }

      // Parallax on active timeline cards
      const vh = window.innerHeight;
      timelineCards.forEach((card) => {
        const r = card.getBoundingClientRect();
        if (r.top < vh && r.bottom > 0) {
          const centerDelta = (r.top + r.height / 2) - (vh / 2);
          const year = card.querySelector(".timeline-card-year");
          const desc = card.querySelector(".timeline-card-desc");
          if (year) year.style.transform = `translateY(${centerDelta * 0.04}px)`;
          if (desc) desc.style.transform = `translateY(${centerDelta * 0.02}px)`;
        }
      });
    });
  });
  </script>
</body>
</html>
""")

print("Successfully wrote complete index.html!")
