# Slash commands

This repository ships five UI slash commands and one agent that go with them:

| Command | What it does |
|---------|--------------|
| `ui-modern` | Generates a component in React and Tailwind with its states, responsive sizes and accessibility |
| `ui-critique` | Critiques a component or page and returns prioritized fixes |
| `ui-responsive` | Checks a component or page at each breakpoint and returns the fixes |
| `ui-review` | Reviews an existing UI codebase across seven dimensions and returns a scored report |
| `ui-synth` | Builds a component, page or feature in one pass, from meaning and design to tests and documentation |

The agent is `synthesis-master`, which plans a request that needs several of those specialties at once.

There are two ways to install them. Pick one.

## Path 1: install the plugin

The six files are packaged as the [`ui-commands`](../../plugins/ui-commands/) plugin. Inside Claude Code:

```
/plugin marketplace add HermeticOrmus/LibreUIUX-Claude-Code
/plugin install ui-commands@libreuiux
```

Or from a terminal:

```bash
claude plugin marketplace add HermeticOrmus/LibreUIUX-Claude-Code
claude plugin install ui-commands@libreuiux
claude plugin details ui-commands@libreuiux   # lists the five commands (as skills) and the agent
```

A plugin command carries the plugin's name, so the commands run as:

```
/ui-commands:ui-modern card pricing
/ui-commands:ui-critique
/ui-commands:ui-responsive
/ui-commands:ui-review --focus accessibility
/ui-commands:ui-synth Hero+Sun pricing page for fitness SaaS
```

To turn the plugin off: `claude plugin disable ui-commands@libreuiux`.

## Path 2: copy the files from a clone

The same commands live in the repository's root `.claude/` folder. Copy them into your own Claude Code folder:

```bash
git clone --depth 1 https://github.com/HermeticOrmus/LibreUIUX-Claude-Code.git
cd LibreUIUX-Claude-Code
mkdir -p ~/.claude/commands ~/.claude/agents
cp -r .claude/commands/* ~/.claude/commands/
cp .claude/agents/synthesis-master.md ~/.claude/agents/
```

Copied this way the commands have no plugin prefix: `/ui-modern`, `/ui-critique`, `/ui-responsive`, `/ui-review`, `/ui-synth`. To use them in one project only, copy them to that project's `.claude/commands/` instead.

The two paths are not the same files. The plugin copies have routing descriptions and argument hints, name only plugins and agents that exist in this repository, and the agent uses your session's model. The root files are the originals and are kept as they are. [The plugin's README](../../plugins/ui-commands/README.md#differences-from-the-root-files) lists the differences.

## Write a command in a plugin

A command in a plugin is one Markdown file, `commands/<command>.md`, inside the plugin's folder:

```text
plugins/<name>/
├── .claude-plugin/plugin.json     # name, version, description, author, homepage, repository, license, keywords
├── README.md                      # what it does, with one example prompt
└── commands/<command>.md          # frontmatter: description, argument-hint if it takes input
```

The frontmatter comes first, then the instructions Claude follows when the command runs. This is the top of [`plugins/ui-commands/commands/ui-modern.md`](../../plugins/ui-commands/commands/ui-modern.md):

```markdown
---
name: ui-modern
description: Generate a UI component (button, card, form, nav) in React and Tailwind with all states, responsive sizes and accessibility, using the project's design system when one exists
argument-hint: "[component-type] [variant], e.g. card pricing"
---

# Modern UI Component Generator

Generate modern, production-ready UI components that follow current design trends and best practices.
```

- `description` tells Claude when to use the command. When Claude picks the wrong command, or none, the fix is usually a sharper `description`.
- `argument-hint` shows what the command takes as input. Leave it out when the command takes none.

Test it from your working tree, as [CONTRIBUTING.md](../../CONTRIBUTING.md#test-your-change-locally) describes:

```bash
# Load one plugin from your working tree for a single session, without installing it
claude --plugin-dir ./plugins/<name>

# Validate the marketplace, then your plugin
claude plugin validate .
claude plugin validate --strict ./plugins/<name>

# Install from your checkout into a throwaway config; your own config is untouched
export CLAUDE_CONFIG_DIR=$(mktemp -d)
claude plugin marketplace add ./
claude plugin install <name>@libreuiux
claude plugin details <name>@libreuiux   # commands show up as skills
unset CLAUDE_CONFIG_DIR
```

To add a plugin to this repository, see [Propose or build a plugin](../../CONTRIBUTING.md#propose-or-build-a-plugin) in CONTRIBUTING.md: a plugin proposal comes first, and the plugin needs an entry in `.claude-plugin/marketplace.json`.
