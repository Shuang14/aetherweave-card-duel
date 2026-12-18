[![make.fun](https://make.fun/badge/best-card-game-20261218-0000.svg)](https://make.fun/bounty/best-card-game-20261218-0000?utm_source=github&utm_medium=readme&utm_campaign=best-card-game-20261218-0000)
[![rank](https://make.fun/badge/best-card-game-20261218-0000/Shuang14/aetherweave-card-duel/rank.svg)](https://make.fun/bounty/best-card-game-20261218-0000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-card-game-20261218-0000)
[![reward](https://make.fun/badge/best-card-game-20261218-0000/Shuang14/aetherweave-card-duel/reward.svg)](https://make.fun/bounty/best-card-game-20261218-0000?utm_source=github&utm_medium=readme&utm_campaign=best-card-game-20261218-0000)

# Aetherweave — Duel of the Starlit Loom

**Aetherweave** is an original single-player, turn-based tactical card battler built as a self-contained, zero-dependency static HTML5 experience. Channel celestial Aether as **Lyra, Keeper of the Loom**, summon enchanted guardians, and weave starfire spells to defeat **Vesper, the Eclipse Archon**.

---

## Screenshots

| Title & Codex | Mid-Game Arena |
| :---: | :---: |
| ![Title Screen](screenshots/1-title.jpg) | ![Table Screen](screenshots/2-table.jpg) |

| Victory Chronicle | Defeat Chronicle |
| :---: | :---: |
| ![Victory Screen](screenshots/3-victory.jpg) | ![Defeat Screen](screenshots/4-defeat.jpg) |

---

## Features

- **22 Original Cards**: 15 creatures and 7 spells spanning *Common*, *Rare*, *Epic*, and *Legendary* tiers—each with bespoke inline SVG vector artwork, color-coded frames, clear rules text, and original lore flavor.
- **4 Tactical Keywords**:
  - **Guard** (`🛡`): Enemies must attack creatures with *Guard* before striking non-Guard creatures or your Hero.
  - **Swift** (`⚡`): Can attack immediately on the turn it is summoned (bypasses summoning sickness).
  - **Ward** (`✨`): Negates the first instance of damage (`> 0`) the creature would take, then shatters.
  - **Siphon** (`🌙`): Whenever this creature deals combat damage, your Hero restores that much Life (up to 20).
- **Three AI Difficulty Modes**:
  - **Easy** (*Initiate Shade*): Forgiving plays and casual targeting for learning the cards.
  - **Normal** (*Astral Tactician*): Balanced mana curves, smart threat evaluation, and favorable trades.
  - **Hard** (*Eclipse Archon*): Ruthless sequencing—pops *Ward* shields with small attackers first, calculates lethal lines, and maximizes board buffs and area spells.
- **Polished Visuals & Procedural Audio**:
  - Starfield and celestial astrolabe canvas backdrop with twilight aurora gradients.
  - Fanned card hand with hover lift, real-time Aether crystal spend previews, floating damage/heal/armor popups, hit-shake feedback, and valid-target highlights.
  - Optional procedural WebAudio synthesizer chimes and impacts generated directly in code (no audio files), with instant mute toggle.
- **100% Offline & Self-Contained**: Everything lives inside `game/index.html` with inline CSS, inline SVG artwork, and vanilla JavaScript—zero external libraries, zero network calls, zero web fonts.

---

## How to Play

1. **Choose Mastery & Start**: Pick **Easy**, **Normal**, or **Hard** on the Title screen and click **Start Duel** (or press `Enter`).
2. **Weave Your Turn**:
   - At the start of each turn, your **Maximum Aether** increases by `+1` (up to `10`), your crystals refill completely, and you draw `1` card.
   - Spend Aether to summon **Creatures** (up to 6 per row) or cast **Spells** by clicking a card in your hand or pressing number keys `1`–`9`.
   - Untargeted spells take effect immediately; targeted spells highlight valid allies or enemies on the board.
3. **Command Combat**:
   - Newly summoned creatures rest for one turn (*summoning sickness*) unless they have **Swift**.
   - Click any emerald-glowing ready creature on your row, then click an enemy creature or the enemy Hero to attack.
   - Creatures clash simultaneously, dealing their Attack values to each other. If Vesper controls a creature with **Guard**, you must destroy or bypass it with spells before attacking other targets with creatures.
4. **End Turn & Claim Victory**:
   - Click **End Turn** (or press `Enter`) when finished. Vesper will play cards and execute attacks with visible step-by-step pacing.
   - Reduce Vesper from **20 Life** to **0 Life** to claim Victory!

---

## Controls

| Input | Action |
| :--- | :--- |
| **Left Click** | Play card, select ready attacker, choose spell/attack target, or inspect Battle Chronicle log |
| **`1` – `9`** | Play or select the corresponding card from your hand (`1` = leftmost) |
| **`Enter`** | Start Duel (on Title screen) / End Turn (during your turn) / Play Again (on End screen) |
| **`Esc` / Right Click** | Cancel active spell targeting or creature attack selection (or close modal) |
| **`R`** | Immediately start a rematch from the Victory or Defeat screen |
| **`M`** | Toggle synthesized WebAudio sound effects on/off |

---

## Core Rules Summary

- **Heroes & Starting Decks**: Both heroes begin with **20 Life**, **0 Armor**, an opening hand of **4 cards**, and a balanced **26-card deck**.
- **Armor**: Absorbs incoming damage point-for-point before Life is lost and has no upper cap. Life healing caps at `20`.
- **Hand & Board Limits**: Maximum **9 cards** in hand (excess drawn cards burn into Aether) and maximum **6 creatures** on each side of the battlefield.
- **Fatigue**: Drawing from an empty deck deals escalating **Fatigue damage** (`1`, `2`, `3`, …) to that Hero.

---

## Technical Notes

- **Single-File Architecture**: `game/index.html` contains all layout styles, procedural SVG illustrations, game rules, AI evaluation, WebAudio synthesis, and Canvas background rendering in one portable static file.
- **Deterministic Screenshot States**: Appending `?shot=title`, `?shot=table`, `?shot=victory`, or `?shot=defeat` seeds a deterministic `mulberry32` PRNG and replays genuine legal turns through the rules engine so every state is authentically reached and rendered by the live game code at `1280×720`.

---

## Running Locally

### Option 1: Open Directly Offline
Open `game/index.html` directly in desktop Chrome or Chromium (`file://`). No server or internet connection is required.

### Option 2: Local Static Server
Requires Node.js 22+:

```bash
node serve.ts
```

Then visit `http://localhost:8080` in your browser.

### Capturing Screenshots & Building the Dossier

```bash
env PYTHONPATH=/home/hatch/.local/lib/python3.12/site-packages python3 shots.py
mkdir -p out
env MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

## License

Released under the [MIT License](LICENSE).
