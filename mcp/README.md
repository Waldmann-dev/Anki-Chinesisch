# Anki Chinese — Agent Skill & MCP

The project ships two complementary interfaces:

- [.agents/skills/anki-chinese/SKILL.md](../.agents/skills/anki-chinese/SKILL.md): reusable Agent Skill for compatible local coding assistants. The full [research and card rules](../ANKI_CARD_RESEARCH_AND_RULES.md) remain the source of truth.
- This directory: a read-only Model Context Protocol server for MCP-compatible clients. It provides the skill, research, a task prompt and draft linting. The connected AI actually authors the cards; this server does not call an LLM, generate audio, edit TSV files or import into Anki.

## Local setup

Python 3.10+ and a checkout of this repository are required. From the repository root:

```sh
python -m venv .venv
# macOS / Linux:
. .venv/bin/activate
# Windows PowerShell instead:
# .venv\Scripts\Activate.ps1
python -m pip install -r mcp/requirements.txt
python mcp/anki_chinese_server.py
```

The default transport is stdio. A running stdio process waits for a client; it is not an interactive CLI. MCP hosts normally launch it themselves.

Example for a host accepting an mcpServers JSON configuration (replace absolute paths; on Windows use the appropriate .venv/Scripts/python.exe and escaped path separators):

```json
{
  "mcpServers": {
    "anki-chinese": {
      "command": "/absolute/path/Anki-Chinesisch/.venv/bin/python",
      "args": ["/absolute/path/Anki-Chinesisch/mcp/anki_chinese_server.py"]
    }
  }
}
```

For clients supporting local Streamable HTTP instead:
```sh
python mcp/anki_chinese_server.py --http
```
Connect to http://127.0.0.1:8000/mcp. This endpoint is loopback-only, unauthenticated and not intended for public exposure. No remote deployment is provided. Cloud-hosted clients (including ChatGPT configurations that require remote MCP) cannot connect directly to your local stdio/localhost server; a separately configured authenticated HTTPS service and a compatible client/account would be needed. Alternatively an agent with GitHub access can read the SKILL.md and rulebook directly.

## Tools and resources

| Name | Function |
|---|---|
| get_anki_skill | Operational authoring instructions |
| get_anki_rules | Complete current rulebook and research |
| prepare_anki_card_task | Builds an instruction/context package for creation, audit or repair using provided course material, known vocabulary and existing cards |
| validate_anki_cards | Formal lint on a batch of draft objects; returns errors, warnings, potential missing companions and manual checks |
| create_anki_cards | MCP prompt for drafting in the host AI |
| anki-chinese://skill | Skill resource |
| anki-chinese://rules | Full rulebook resource |

Example request to the connected AI: "Use the anki-chinese skill to make vocabulary and grammar card drafts from lesson 2. First retrieve the rules, use only these already learned words [list], check both directions, and lint the drafts. Do not import anything."

Draft schema and examples are in SKILL.md. The lint tool catches some structural mistakes; it cannot establish Mandarin correctness, timing, semantic atomicity, complete companion coverage, or the authenticity of audio. The report always sets import_ready to false because a separate semantic and import review is required.

## Tests

From the repository root after installing the requirements:

```sh
python -m unittest discover -s mcp -p "test_*.py" -v
```

For an end-to-end protocol check use MCP Inspector or your MCP host. Verify tools/list, resources/list, get_anki_skill, get_anki_rules and validate_anki_cards. The SDK is deliberately pinned to the documented v1 maintenance series (https://py.sdk.modelcontextprotocol.io/v1/) to avoid a breaking v2 API change. Skill format: https://agentskills.io/specification.

Update your checkout with git pull to get the newest rulebook and skill. No network calls, credentials, Anki collection access or card-writing tools are required by the server.
