# LibreUIUX Plugins Installation Guide

> How to install and manage Claude Code plugins from this collection.

Claude Code installs plugins from a marketplace. This repository is one, named `libreuiux`. Each plugin is installed as `NAME@libreuiux`, where `NAME` is a folder under `plugins/`.

---

## Quick Start

### Install a Single Plugin

From a terminal:

```bash
claude plugin marketplace add Ormus-Solutions/LibreUIUX-Claude-Code
claude plugin install python-development@libreuiux
```

Or inside a Claude Code session:

```
/plugin marketplace add Ormus-Solutions/LibreUIUX-Claude-Code
/plugin install python-development@libreuiux
```

Restart Claude Code after installing.

### Verify Installation

```bash
# The plugins you have installed
claude plugin list

# The agents and skills Claude Code found in one plugin (commands show up as skills)
claude plugin details python-development@libreuiux
```

---

## Install from a Clone

`setup.sh` registers your clone as the `libreuiux` marketplace and installs through the same `claude plugin` commands. It needs `claude` and `jq` on your PATH.

```bash
git clone https://github.com/Ormus-Solutions/LibreUIUX-Claude-Code.git
cd LibreUIUX-Claude-Code

# List the plugins in this pack
./setup.sh --list

# Install a set of plugins
./setup.sh --only python-development,unit-testing

# Install every plugin
./setup.sh
```

---

## Bundles

A bundle is a set of plugins for one kind of work. Each is one line, run from a clone.

### Web Developer Bundle

```bash
./setup.sh --only javascript-typescript,python-development,backend-development,frontend-mobile-development,developer-essentials,git-pr-workflows,unit-testing
```

### DevOps Engineer Bundle

```bash
./setup.sh --only cloud-infrastructure,kubernetes-operations,cicd-automation,observability-monitoring,incident-response,deployment-validation,security-scanning
```

### Security Specialist Bundle

```bash
./setup.sh --only security-compliance,security-scanning,backend-api-security,frontend-mobile-security,payment-processing
```

### AI/ML Developer Bundle

```bash
./setup.sh --only llm-application-dev,machine-learning-ops,python-development,data-engineering,vibe-coding
```

### UI/UX Designer Bundle

```bash
./setup.sh --only design-mastery,archetypal-alchemy,accessibility-compliance,frontend-mobile-development
```

### Available Bundles Summary

| Bundle | Plugins | Use Case |
|--------|:-------:|----------|
| Web Developer | 7 | Frontend/backend web dev |
| DevOps Engineer | 7 | Infrastructure & deployment |
| Security Specialist | 5 | Security audits & compliance |
| AI/ML Developer | 5 | AI-powered applications |
| UI/UX Designer | 4 | Design-focused development |

---

## Plugin Structure

Each plugin follows this structure. A plugin needs only the folders it uses.

```
plugins/<name>/
├── .claude-plugin/plugin.json  # Name, version, description
├── README.md                   # Plugin documentation
├── agents/                     # Specialist agent definitions
│   └── agent-name.md
├── commands/                   # Slash commands
│   └── command-name.md
└── skills/                     # Knowledge base
    └── skill-name/
        └── SKILL.md
```

### Component Types

| Component | Purpose | Where It Lives |
|-----------|---------|----------------|
| **Agents** | Specialist personas | `agents/<agent>.md` |
| **Commands** | Slash command workflows | `commands/<command>.md` |
| **Skills** | Deep knowledge reference | `skills/<skill>/SKILL.md` |

---

## Managing Installations

### List Installed Plugins

```bash
claude plugin list
```

### Update Plugins

```bash
claude plugin marketplace update libreuiux
claude plugin update python-development@libreuiux
```

### Remove a Plugin

```bash
claude plugin uninstall python-development@libreuiux
```

### Remove Everything

From a clone, this removes the plugins of this pack and the marketplace:

```bash
./setup.sh --uninstall
```

---

## Troubleshooting

### Plugin Not Found

`setup.sh` stops with `'NAME' is not a plugin in this pack (see --list)` when a name is not a folder under `plugins/`. Check the name:

```bash
./setup.sh --list
```

### Agent or Command Missing

Check what Claude Code found in the plugin, then restart Claude Code:

```bash
claude plugin details python-development@libreuiux
```

---

## Next Steps

1. **Choose a bundle** based on your work focus
2. **Run its `./setup.sh --only ...` line** from a clone
3. **Verify installation** with `claude plugin list`
4. **Restart Claude Code** to load the plugins
5. **Check [CATALOG.md](CATALOG.md)** for detailed plugin information

---

*Installation guide for LibreUIUX-Claude-Code plugin collection*
