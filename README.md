# SoloCatalyst

SoloCatalyst is a personal growth toolkit that spins up random mini-project concepts to help solo authors keep shipping new ideas.

## What It Does
- mixes dozens of topics, platforms, and feature nerves to assemble a lightweight project brief
- keeps the output relatable to a one-person effort using friendly tone and manageable scope
- exposes a CLI for quick brainstorming and a data file for tuning topic pools

## Why It Exists
Personal side work often stalls when a developer is swamped. SoloCatalyst replicates the feeling of brainstorming with a mentor by delivering hand-crafted prompts that can be started during an evening coding session.

## Components
- `src/generator.py`: picks topics, mechanics, and deliverables from curated lists
- `data/seed_areas.json`: the source for topic pools and constraints
- `docs/usage.md`: walkthrough showing how to refresh the pools or wire it into a scheduler

## Getting Started
1. Review `data/seed_areas.json` to see the current pools and add your own entries
2. Run `python -m solo_catalyst` (once the module is installed) to generate ideas
3. Tweak the data file or extend the runner to target different communities

SoloCatalyst assumes a solo creator mindset, so the outputs are intentionally narrow and bite-sized.

## Looking Ahead
- Add more tone buckets in `data/seed_areas.json` to keep things fresh.
- Ship short notes from `docs/usage.md` alongside each idea when announcing weekly check-ins.
- Hook the CLI into a cron job to save the output into a markdown log and review later.
