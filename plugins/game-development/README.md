# Game Development

> Specialized agents for Unity game development and Minecraft server plugin development with Bukkit/Spigot/Paper APIs.

## Install

```
/plugin marketplace add Ormus-Solutions/LibreUIUX-Claude-Code
/plugin install game-development@libreuiux
```

Or from a terminal: `claude plugin marketplace add Ormus-Solutions/LibreUIUX-Claude-Code`, then `claude plugin install game-development@libreuiux`.

## Overview

This plugin covers two distinct areas of game development. The Unity agent provides comprehensive expertise for building cross-platform games with Unity 6 LTS, including rendering pipelines (URP/HDRP), C# game programming, DOTS/ECS architecture, and multiplayer networking. The Minecraft agent specializes in server-side plugin development using Bukkit, Spigot, and Paper APIs with event-driven architecture and performance engineering. Use these agents when building game mechanics, optimizing rendering performance, creating server plugins, or architecting multiplayer systems.

## Contents

### Agents

- **unity-developer** -- Expert in Unity 6 LTS, covering modern rendering pipelines (URP, HDRP, Shader Graph, HLSL), advanced C# game programming with Job System and Burst Compiler, DOTS/ECS architecture, asset management with Addressables, UI Toolkit, physics and animation systems, Netcode for GameObjects multiplayer, VR/AR development with XR Toolkit, and platform-specific optimization for mobile, console, PC, and WebGL. Includes Unity Test Framework integration and Cloud Build CI/CD.

- **minecraft-bukkit-pro** -- Minecraft server plugin development master for Bukkit, Spigot, and Paper APIs. Covers event-driven architecture with listener priorities, modern Paper API features (Adventure, MiniMessage, Lifecycle API), Brigadier command framework, NMS internals and Mojang mappings, hot event optimization, async database operations with HikariCP, Vault/PlaceholderAPI/ProtocolLib integration, cross-server synchronization, and Docker/Kubernetes deployment. Follows Google Java Style Guide with SOLID principles.

### Commands

_None_

### Skills

_None_

## Usage

Both agents activate proactively when working in their respective domains. The unity-developer agent is suited for any Unity project work, while minecraft-bukkit-pro targets Minecraft server plugin development.

```
Ask: "Architect a multiplayer game with Unity Netcode and dedicated servers"
Ask: "Create a Bukkit plugin with custom events, inventory GUIs, and Redis-backed persistence"
```

## Related Plugins

- **jvm-languages** -- Java and C# language expertise that underpins both Unity (C#) and Minecraft (Java) development
- **full-stack-orchestration** -- Performance engineer and deployment engineer for game backend infrastructure
- **javascript-typescript** -- For web-based game frontends or companion applications
