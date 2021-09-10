# SoloCatalyst Usage Notes

## Running the CLI
Once the package is in place (or you add the repo to `PYTHONPATH`), the recommended workflow is:

```bash
python -m solo_catalyst --count 2 --tone calm
```

Each seed prints as a short brief plus a small note section. You can control the number and the tone for consistent planning sessions.

## Extending the Data
Edit `data/seed_areas.json` to add new domains, delivery mediums, mechanics, or constraints. The loader trusts JSON arrays, so you can paste new entries in and rerun the CLI without restarting the process.

## Automation Ideas
- Run SoloCatalyst each Sunday night and save the output to a planner note
- Use it in a `git commit` message hook to remind you of the next mini-step
- Wire it into a lightweight server that exposes the briefs on a private dashboard
