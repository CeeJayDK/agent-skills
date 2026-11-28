# agent-skills

Skills I have created for AI agents. They follow the open [Agent Skills](https://agentskills.io) format (a folder with a `SKILL.md`), so they work with Claude, ChatGPT/Codex, GitHub Copilot, Cursor, Gemini CLI and other tools that support it.

| Skill | What it does |
|---|---|
| [ascii-art](skills/ascii-art/SKILL.md) | Draws ASCII art in my (CJ) soft, rounded style, tuned to the font it will be shown in, and checks its own drawings by rendering them. |
| [reshadefx-optimization](skills/reshadefx-optimization/SKILL.md) | Writes, reviews and optimizes ReShade FX shaders (e.g. SweetFX), measuring every change with the [ReShade Testing Initiative](https://github.com/CeeJayDK/ReShade-Testing-Initiative) tools and AMD's Radeon GPU Analyzer. |

## Install

Copy a skill folder (e.g. `skills/ascii-art`) to the folder your tool reads skills from:

| Tool | Personal | Per project |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenAI Codex | `~/.codex/skills/` | `.agents/skills/` |
| GitHub Copilot | `~/.copilot/skills/` | `.github/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` or `.agents/skills/` |
| Gemini CLI | `~/.gemini/skills/` | |

In the Claude app (claude.ai), zip the skill folder and upload it in the skills section of your settings.

## License

MIT, see [LICENSE](LICENSE). For ASCII art: copy and rework it freely, but keep the artists' signatures on it.
