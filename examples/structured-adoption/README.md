# Structured adoption example (.NET)

Illustrative modular integration of VCA `0.1.1-draft` (`software-engineering` profile) for a hypothetical .NET repository; not VCA's own governing instructions.

## Why split instructions?

- Keeps the active entry point (`AGENTS.md`) concise so project context and discovery rules stay high-salience.
- Separates core VCA discipline ([vca-core.md](agent-instructions/vca-core.md)) from domain-specific software testing and isolation rules ([vca-software-engineering.md](agent-instructions/vca-software-engineering.md)), avoiding duplication across sub-projects.
- Preserves existing project conventions and instruction hierarchy.

## Layout

- [AGENTS.md](AGENTS.md) — active entry point with project commands, safety boundaries, and explicit required-reading directives.
- [agent-instructions/vca-core.md](agent-instructions/vca-core.md) — project-adapted VCA core verification rules.
- [agent-instructions/vca-software-engineering.md](agent-instructions/vca-software-engineering.md) — `.NET`-specific TDD, targeted mutation, and isolation guidance.

## Loading note

A Markdown link alone does not prove an agent runtime automatically loads linked files. [AGENTS.md](AGENTS.md) therefore states required reading explicitly and keeps critical safety/command constraints directly in the entry point. Adapt filenames and discovery conventions to match what your agent and repository actually support.
