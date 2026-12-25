# Chrome DevTools MCP: Let Claude Look at the Page

## The Challenge

Claude writes the markup, you open the browser, you describe what went wrong, Claude guesses again. Every round trip passes through your eyes and your words, and words lose pixels. "The code box looks a bit off" is a direction. `scrollHeight: 296, clientHeight: 256` is a coordinate.

This guide is for people who already build with Claude Code and want it to check its own work in a real browser.

## The Elegant Solution

[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) is an MCP server from the Chrome DevTools team. It starts a Chrome that Claude can drive: open a page, read its accessibility tree, take a screenshot, run a script in the page, read the console and the network log.

What's elegant here is the loop it closes. Claude stops reasoning about what the HTML should render and starts measuring what it did render. One command wires it in, and the skill `mcp-integrations:browser-devtools-mcp` from this repo tells Claude how to use it well: snapshot first, screenshot second, measure instead of guess.

## Step-by-Step

### Step 1: Add the server

```bash
claude mcp add chrome-devtools --scope user -- npx -y chrome-devtools-mcp@latest
```

Read it left to right against `claude mcp add --help`, whose stdio form is `claude mcp add <name> -- <command> [args...]`:

| Part | What it is |
|------|------------|
| `chrome-devtools` | The name you give the server. You use it again in `claude mcp get` and `claude mcp remove`. |
| `--scope user` | Where the entry is stored. The help text lists `local`, `user` and `project`, with `local` as the default. The upstream client guide uses `user`, so the server is there in every project. |
| `--` | The end of Claude Code's own options. Everything after it belongs to the server. |
| `npx -y chrome-devtools-mcp@latest` | The command that starts the server over stdio. It is the same command and arguments as the standard config in the upstream README. |

**Try this:** run the command, then read the line it prints.

**Watch for:**

```text
Added stdio MCP server chrome-devtools with command: npx -y chrome-devtools-mcp@latest to user config
```

**Why it works:** nothing is installed at this point. Claude Code stores a name and a command. When a session starts, it runs that command and speaks MCP to it over stdin and stdout. `npx` fetches the package on first use.

The upstream README asks for a current Node.js LTS, npm, and a current stable Chrome.

### Step 2: Confirm what was stored

```bash
claude mcp get chrome-devtools
```

**Watch for:**

```text
chrome-devtools:
  Scope: User config (available in all your projects)
  Type: stdio
  Command: npx
  Args: -y chrome-devtools-mcp@latest
```

A `Status:` line sits between `Scope` and `Type`; it depends on where you run the command. To take the server out again: `claude mcp remove chrome-devtools -s user`.

### Step 3: Choose how the browser starts

Server options go after the package name, behind the `--`. These are the ones this guide used, as `npx -y chrome-devtools-mcp@latest --help` describes them:

| Option | What the server's help says |
|--------|-----------------------------|
| `--headless` | Run in headless (no UI) mode. Default: false. |
| `--isolated` | Create a temporary user data directory that is cleaned up after the browser is closed. Default: false. |
| `--executablePath` | Path to a custom Chrome executable. |
| `--viewport` | Initial viewport size, for example `1280x720`. |
| `--usageStatistics` | On by default. Set to false to opt out of usage statistics collection. The run below passed `--no-usage-statistics`. |

Leave `--headless` off while you learn the loop: watching the window move is half the fun. Add `--isolated` when you do not want the browser to keep a profile between sessions. To change options, remove the server and add it again with the new arguments; for example `npx -y chrome-devtools-mcp@latest --headless --isolated` stores `Args: -y chrome-devtools-mcp@latest --headless --isolated`.

**Why it matters:** the upstream README says the server exposes the content of the browser instance to the MCP client. An isolated profile holds no sign-ins, so there is nothing personal for a page or a prompt to reach.

### Step 4: Give Claude the method

The server supplies the hands. The skill supplies the habits. Install the plugin that carries it:

```text
/plugin marketplace add HermeticOrmus/LibreUIUX-Claude-Code
/plugin install mcp-integrations@libreuiux
```

The skill is then `mcp-integrations:browser-devtools-mcp` ([SKILL.md](../../../plugins/mcp-integrations/skills/browser-devtools-mcp/SKILL.md)). Its examples are written with Playwright MCP tool names. The patterns carry over; the names change:

| The skill writes | chrome-devtools-mcp lists |
|------------------|---------------------------|
| `browser_navigate` | `new_page`, `navigate_page` |
| `browser_snapshot` | `take_snapshot` |
| `browser_take_screenshot` | `take_screenshot` |
| `browser_evaluate` | `evaluate_script` |
| `browser_resize` | `resize_page` |
| `browser_hover`, `browser_click` | `hover`, `click` |

Version 1.17.0 of the server listed 38 tools. Beyond the ones above, the loop below also uses `list_console_messages` and `list_network_requests`.

## Real-World Example

One full loop, run on a scratch copy of this repo's [demo page](../../../demo/index.html). The tool calls and their results below are from a real run against the server over stdio, with `--headless --isolated --viewport 1280x720`. They were sent by a small script, not by a signed-in Claude Code session; the prompt is what you would type to get the same calls.

Serve a copy, so the experiment cannot touch the original (8000 is an example; any free port works):

```bash
scratch=$(mktemp -d) && cp demo/index.html "$scratch/" && cd "$scratch"
python3 -m http.server 8000 --bind 127.0.0.1
```

### The prompt

```text
Use the mcp-integrations:browser-devtools-mcp skill with the chrome-devtools tools.
Open http://127.0.0.1:8000/index.html. Take a snapshot, then a screenshot.
Name one layout defect you can measure with a script in the page, not just see.
Fix it in index.html, reload, measure again, and take the screenshot again.
```

### The screenshot step

`new_page` with the URL opened the page and answered with the page list; the demo was page 2. In this version every page tool takes that number as `pageId`.

`take_snapshot` returned the accessibility tree: one line per node, each with a `uid`. The node for the code box under "PRECISE REQUEST" already gave the defect away. Its text began with a line break and ended with a line break plus 24 spaces.

`take_screenshot` showed what that costs on screen: an empty line above `bg-blue-600 (#2563EB)`, and the last line, `focus:ring-4 focus:ring-blue-100`, cut off by the bottom edge of the box.

Seeing is a hint. `evaluate_script` turned it into a number:

```js
() => {
  const box = document.querySelector(".max-h-64");
  const code = box.querySelector("code");
  const t = code.textContent;
  return {
    clientHeight: box.clientHeight,
    scrollHeight: box.scrollHeight,
    hiddenPx: box.scrollHeight - box.clientHeight,
    lines: t.split("\n").length,
    startsWithNewline: t.startsWith("\n"),
    trailingWhitespaceChars: t.length - t.trimEnd().length,
  };
}
```

```json
{"clientHeight":256,"scrollHeight":296,"hiddenPx":40,"lines":11,"startsWithNewline":true,"trailingWhitespaceChars":25}
```

Nine lines of content, eleven lines rendered, 40px of it hidden.

### The fix

The `<code>` element has the class `whitespace-pre-wrap`, so the line break after the opening tag and the indentation before the closing tag are not formatting. They are content. Each one renders as a 24px line: 11 x 24 + 32 of padding = 296, and `max-h-64` stops the box at 256.

```diff
-                        <code class="text-xs text-gray-300 whitespace-pre-wrap">
-bg-blue-600 (#2563EB)
+                        <code class="text-xs text-gray-300 whitespace-pre-wrap">bg-blue-600 (#2563EB)
 hover:bg-blue-700 (#1D4ED8)
```

```diff
 transition-all duration-200
-focus:ring-4 focus:ring-blue-100
-                        </code>
+focus:ring-4 focus:ring-blue-100</code>
```

### The proof

`navigate_page` with `type: "reload"`, then the same `evaluate_script`:

```json
{"clientHeight":248,"scrollHeight":248,"hiddenPx":0,"lines":9,"startsWithNewline":false,"trailingWhitespaceChars":0}
```

9 x 24 + 32 = 248. The second `take_screenshot` showed the box starting at `bg-blue-600 (#2563EB)` and ending at `focus:ring-4 focus:ring-blue-100`, all nine lines inside it, nothing cut off.

**Watch for:** two more things the same session surfaced without being asked. They were read on the first load, before the fix. `list_console_messages` returned four entries: the Tailwind CDN warning that it should not be used in production, two form-field issues (no label; no id or name), and a 404. `list_network_requests` named the 404: `favicon.ico`. A screenshot shows none of that. After the reload the same two calls returned three console entries and two requests: the browser did not ask for `favicon.ico` again, so the 404 was gone from both lists. Read them before you reload.

**Also watch for:** the page loads Tailwind from its CDN, so the browser needs network access for the styles to appear. And the script that ran this example did not declare MCP roots, so the server limited file writes (the `filePath` of `take_screenshot`) to the OS temp directory; a `filePath` anywhere else was refused with `Access denied`. To save screenshots in a folder of your own, pass `--workspace <dir>` (the help lists it as `--filesystemRoot, --workspace`: "A directory that filesystem tools are allowed to access"); with it the same call saved the file there. The help still lists `--allowUnrestrictedPaths`, marked deprecated, and that one lifts the restriction for every path instead of opening one folder.

## What You've Learned

- `claude mcp add <name> -- <command> [args...]` stores a command. The server runs when a session needs it.
- Snapshot first. The accessibility tree is cheap, and it carries the `uid` values the other tools take.
- A screenshot finds the defect. A script in the page measures it. The same script after the fix is the proof.
- The whitespace inside a `whitespace-pre-wrap` element is content, and a browser will show you that faster than a code review will.

Versions of this run: Claude Code 2.1.358, chrome-devtools-mcp 1.17.0, Chromium 152.0.7977.82 on Linux through `--executablePath` (upstream officially supports Google Chrome and Chrome for Testing only), Node.js 26.8.1.

---

**Gold Hat Note**
Topic: closing the visual loop

This isn't just about one tidy code box. It's about all of us learning which defects a model can find once it can see and measure the page.

Run the loop on a page of your own and share the prompt, the measurement and the fix in Discussions, Show and tell.

Share what you discover. Document your breakthroughs. Help others see patterns.
The craft grows when knowledge flows.

---
