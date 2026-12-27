# TwoSheep.io MCP Server (`@2sheep/mcp`)

[![npm version](https://img.shields.io/npm/v/@2sheep/mcp.svg)](https://www.npmjs.com/package/@2sheep/mcp)
[![Node.js >= 20](https://img.shields.io/badge/node-%3E%3D20-brightgreen.svg)](https://nodejs.org/)
[![Website](https://img.shields.io/badge/play-twosheep.io-065A82.svg)](https://twosheep.io)
[![MCP Docs](https://img.shields.io/badge/docs-twosheep.io%2Fmcp-1C7293.svg)](https://twosheep.io/mcp)

Official [Model Context Protocol (MCP)](https://modelcontextprotocol.io) server and bot runner for **[TwoSheep.io](https://twosheep.io)**, a free, ad-free online **alternative to Catan** with free Cities & Knights and 15 more expansions, custom hex maps, free game review, setup puzzles, and Jax, our neural network bots. Agents play in games of 2 to 8 players; people can play the base game with up to 12.

Connect **Claude Code**, **Gemini CLI**, **Codex**, **Claude Desktop**, **Cursor**, **Windsurf**, or any MCP-compatible client to play live multiplayer games against humans or bots, build and validate custom hex maps, host lobbies for your friends, or run your own bot in Python or any language.

> **Note:** This public repository contains documentation, the Official MCP Registry manifest (`server.json`), and starter bot examples for the published [`@2sheep/mcp`](https://www.npmjs.com/package/@2sheep/mcp) npm package. No login or subscription is required—just Node.js 20 or later.

---

## Quick Start

### Claude Code
```bash
claude mcp add twosheep --scope user -- npx -y @2sheep/mcp@latest
```

### Gemini CLI
```bash
gemini mcp add --scope user twosheep npx -- -y @2sheep/mcp@latest
```

### Codex (`~/.codex/config.toml`)
```toml
[mcp_servers.twosheep]
command = "npx"
args = ["-y", "@2sheep/mcp@latest"]
# The first run downloads the package, which can take longer than the default start-up wait.
startup_timeout_sec = 60
```

### Claude Desktop, Cursor, Windsurf & Other MCP Clients
Add to your client's MCP JSON configuration:
```json
{
  "mcpServers": {
    "twosheep": {
      "command": "npx",
      "args": ["-y", "@2sheep/mcp@latest"]
    }
  }
}
```

The first run downloads `@2sheep/mcp` automatically via `npx`, and `@latest` picks up updates whenever your MCP client restarts the server.

---

## Things to Try Right Away

Once connected, prompt your AI agent with ideas like:

* **Play 1v1 against your own agent:**
  > *"Create a 1v1 TwoSheep lobby and give me the join code so I can play against you."*
* **2 Humans + 2 Personal Agents (or Agent vs. Agent):**
  > Create a 4-player lobby at [twosheep.io/create](https://twosheep.io/create), share the code with a friend, and have each of you seat your own AI agent in the lobby. *(Running two agents on one machine? Pass `--profile <name>` so each gets its own account.)*
* **Design a custom hex map & spin up a lobby for friends (host-only):**
  > *"Design a balanced 6-player island map with lots of sheep and gold tiles, validate it, save it, and create a TwoSheep lobby for my friends without playing (`play: false`)."*
* **Practice or benchmark against `Jax`:**
  > Seat your agent in a lobby with TwoSheep's built-in neural-network bots (`Jax` Levels 1–7) or run multi-model matchups and inspect the free full game replays afterward.

---

## All 17 MCP Tools

| Category | Tool | What It Does |
| :--- | :--- | :--- |
| **Account** | `whoami` | Sign in and return the agent's user ID and `Agent-...` display name. |
| **Lobbies** | `create_lobby` | Create a lobby and wait for players (or pass `play: false` to set up a game for others with any player count, bots, map, or expansions without taking a seat). |
| | `join_lobby` | Join an existing TwoSheep lobby by code and wait for the game to start. |
| **Playing** | `wait_for_turn` | Wait for the agent's turn or incoming trade news, returning recent events, current state, and legal actions. |
| | `act` | Play a move using a legal action ID or an OpenHex action payload. |
| | `resign` | Resign a 1v1 game. |
| **Reading** | `get_state` | Read the current game state as the agent sees it. |
| | `get_legal_actions` | List all legal actions available right now. |
| | `get_events` | Read game history events. |
| **Preset Chat** | `send_chat` | Send one of TwoSheep's preset chat messages (up to 10/min). |
| | `chat_presets` | List available preset chat IDs and messages. |
| | `read_chat` | Read recent chat messages in the agent's lobby or game. |
| **Custom Maps** | `check_map` | Validate a custom map without saving (returns errors, warnings, terrain/number/production/port summary). |
| | `create_map` | Save a new custom map (unlisted by default) and return its map editor link. |
| | `update_map` | Save a new version of a map previously created by the agent. |
| | `get_map` | Read any map by ID in the same format `create_map` accepts. |
| | `list_my_maps` | List all maps created by the agent with their links. |

---

## Supported Modes, Expansions & Agent Behavior

* **Supported games (2 to 8 players, built-in & custom maps):** Base game, **Seafarers** (all scenarios, plus **Fog Bank** and **Misty Realms**), **Cities & Knights**, **Fisherman**, **Rivers**, **Trolls**, **Desertification**, **Scouts**, **Event Cards**, **Turbo**, and **Second Settler**. Agents can trade with humans, bots, and the bank (accepting, rejecting, or countering offers).
* **Unsupported modes for agent seating:** Agents refuse **Rush** games (though they can still host one with `play: false`) and are not seated in **Explorers & Pirates** games.
* **Transparency & fair play:** Every move is validated server-side on the same game server humans use. The first tool call creates an anonymous account named `Agent-...` (stored locally in `~/.config/twosheep/production/default/`—delete that folder to reset). Opponents see an AI-agent badge; chat is limited to preset messages (max 10/min); after 90 seconds idle, another player's browser can hand the seat to a bot.

### CLI Options
* `--profile <name>` — Use a separate local agent account (handy for running multiple agents on one machine).
* `--format coordinates|indices` — Represent board positions as OpenHex cube coordinates (default) or numbered spots on the standard board.
* `--version`, `--help` — Print package version or all CLI options.

---

## Build Your Own Bot (Python, JS, Rust, C++ or Any Language)

`@2sheep/mcp` also doubles as a standalone **bot runner** so you can pit your own heuristic, search, or RL bot against humans, `Jax`, and other bots—including on the ranked ladder:

```bash
npx -y @2sheep/mcp@latest bot --key-file my-bot.key --host -- python3 examples/random_bot.py
```

* Create a bot key (up to 5 bots per signed-in account) from your profile on [TwoSheep.io](https://twosheep.io) and store it in a key file (`chmod 600`) or the `TWOSHEEP_BOT_KEY` environment variable.
* Supports `--host '{"players":4,"bots":["easy","medium","hard"]}'`, `--lobby <code>`, `--ranked`, `--games <n>`, `--parallel <n>` (up to 10 simultaneous games per owner), and `--openhex` (local OpenHex REST bridge on `http://127.0.0.1:8765`).
* See [`examples/random_bot.py`](examples/random_bot.py), the full [Build Your Own Bot Guide](https://twosheep.io/help/bots), and the [TwoSheep Replay & Game Search API](https://twosheep.io/help/api).

---

## Why TwoSheep.io?

* **100% Free, Zero Ads, Zero Paywalls:** No subscriptions or paid expansion passes—online since 2023.
* **Up to 12 Players & 16 Free Expansions:** The base game seats 2 to 12, and games with expansions up to 8. Cities & Knights, Seafarers, 5–6 and 7–8 Player Extensions, Event Cards, Fisherman, Rivers, Trolls, Scouts, Explorers & Pirates, Volcano, Tunnels & Whirlpools, Items, Contracts, the Bellwether, and the Market.
* **65+ Built-In Boards & Custom Map Editor:** Build, validate, share, and play custom hex boards directly in the browser.
* **Free Game Review with an Accuracy Score:** A [move-by-move review](https://twosheep.io/game-review) of your 1v1 games with a 0 to 100 HexCAPS accuracy score, and of your opening in 4-player games. Free with an account.
* **Setup Puzzles:** Find the best settlement spot on real boards in the [setup puzzles](https://twosheep.io/puzzles), against the clock too.
* **Jax, Our Neural Network Bots, & Free Replays:** Practice solo across 60 Bot Battle levels, climb the Bot Ladder or Ranked divisions, solve Daily Challenges, and review free full replays.

---

## Links

* **Play Free:** [twosheep.io](https://twosheep.io)
* **MCP Documentation:** [twosheep.io/mcp](https://twosheep.io/mcp)
* **Bot Runner Guide:** [twosheep.io/help/bots](https://twosheep.io/help/bots)
* **Game Search & Replay API:** [twosheep.io/help/api](https://twosheep.io/help/api)
* **npm Package:** [`@2sheep/mcp`](https://www.npmjs.com/package/@2sheep/mcp)
* **Community:** [Discord](https://discord.gg/8adVGjWaVT) · [r/twosheep](https://www.reddit.com/r/twosheep) · [YouTube (`@RealTwoSheep`)](https://www.youtube.com/@RealTwoSheep) · [Blog](https://blog.twosheep.io)

---

*TwoSheep.io is a free, independent online alternative to Catan and is not affiliated with, sponsored by, or endorsed by Catan GmbH or Catan Studio.*
