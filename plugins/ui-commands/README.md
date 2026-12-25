# ui-commands

> Five UI slash commands and the synthesis-master agent, installable as a plugin.

This plugin packages the commands and the agent that live in the repository's root `.claude/` folder. Those files only reach you when you clone the repository and copy them by hand; this plugin delivers the same six through `/plugin install`. The root files stay where they are, unchanged.

## Install

```
/plugin marketplace add HermeticOrmus/LibreUIUX-Claude-Code
/plugin install ui-commands@libreuiux
```

Or from a terminal: `claude plugin install ui-commands@libreuiux`.

## Commands

A plugin command carries the plugin's name, so each one runs as `/ui-commands:<command>`.

| Command | Input | What it does |
|---------|-------|--------------|
| `/ui-commands:ui-modern` | `[component-type] [variant]` | Generates a component (button, card, form, nav) in React and Tailwind with its states, responsive sizes and accessibility. Uses the project's design system when it finds one. |
| `/ui-commands:ui-critique` | none: run it while viewing a component file | Critiques it across design system compliance, hierarchy, spacing, color, typography, responsiveness, states and accessibility, and returns prioritized fixes. |
| `/ui-commands:ui-responsive` | none: run it while viewing a component or page | Checks layout, typography, spacing, images and touch targets at each breakpoint and returns the fixes. |
| `/ui-commands:ui-review` | `[path] [--focus <dimension>] [--quick]` | Reviews an existing UI codebase across seven dimensions and returns a scored report with a roadmap. |
| `/ui-commands:ui-synth` | `[Archetype]+[Card] [component] for [project type]` | Builds a component, page or feature in one pass: archetype and card pairing, design principles, accessibility, security, performance, tests and documentation. |

## Agent

`synthesis-master` plans a UI request in phases (meaning, design, accessibility, security, performance, tests, documentation) and returns the code with its tests and a usage guide. Its `description` tells Claude to use it when a request needs several of those specialties at once. It uses the model of your session (`model: inherit`).

## Example prompt

```
/ui-commands:ui-modern card pricing
```

Or in plain words, which routes to the agent: "Build a Hero+Sun pricing page for a fitness SaaS, with accessibility, tests and a usage guide."

## Works with other plugins

`ui-synth` and `synthesis-master` name agents that ship in other plugins of this marketplace: `archetypal-alchemist` (archetypal-alchemy), `design-master`, `visual-historian` and `brand-architect` (design-mastery), `ui-visual-validator` (accessibility-compliance), `frontend-security-coder` (frontend-mobile-security), `performance-engineer` (performance-testing-review), `test-automator` (unit-testing) and `docs-architect` (code-documentation). Install the ones you want Claude to call.

## Differences from the root files

The copies here differ from `.claude/commands/` and `.claude/agents/` in three ways:

- Each command has a `name` and a routing `description` in its frontmatter (`ui-review` had no frontmatter). The three that take input (`ui-modern`, `ui-review`, `ui-synth`) also have an `argument-hint`.
- `synthesis-master` has a `description` that starts "Use this agent when ..." and `model: inherit` in place of `model: sonnet`.
- Names of plugins and agents that do not exist in this repository are replaced with the ones that do (for example `test-engineer` is now `test-automator`, `typescript` is now `javascript-typescript`), and the `design-systems` plugin line is gone because no such plugin exists.

## Turn it off

`/plugin` and disable `ui-commands`, or `claude plugin disable ui-commands@libreuiux`.
