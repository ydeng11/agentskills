# agentskills

My personal library of installable skills for agents — Codex, Claude, or any agent runtime.

```text
skills/
  <skill-name>/
    SKILL.md
    agents/openai.yaml
    scripts/       # only when deterministic tooling is needed
    references/    # only when optional detail should load on demand
    assets/        # only when output files are reused
tests/
```

Install a skill by copying or symlinking its directory into the `skills/` folder under your agent's skill home. For Codex that is `CODEX_HOME` (normally `~/.codex/skills/`); restart the agent afterwards so the skill catalog refreshes.

## Skills

- `consult-advisor`: explicitly launch a read-only Codex or Claude advisor session for a focused second opinion.
- `music-collection-curator`: research an artist folder, recommend valuable releases with less overlap, flag discography gaps, and optionally build a verified curated copy. Requires Python 3.11+; optional `ffprobe` improves local metadata inspection.

Example invocations:

```text
Use $consult-advisor setup backend=codex model=gpt-5.6-sol effort=high.
Use $consult-advisor backend=codex model=gpt-5.6-sol effort=high advice_type=planning to challenge this migration plan.
Use $consult-advisor backend=claude model=opus effort=max advice_type=review to inspect this diff.
```

Saved backend/model/effort defaults are optional. Invocation settings always take precedence, and the skill never persists an enabled state.

For music curation:

```text
Use $music-collection-curator to assess "/music/Artist" and explain which releases are worth keeping.
Use $music-collection-curator to build a balanced curated copy of "/music/Artist" in "/music/Artist - Curated".
```

Validate the repository with:

```bash
python3 -m unittest discover -s tests -v
uv run --with pyyaml python ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/consult-advisor
uv run --with pyyaml python ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/music-collection-curator
```
