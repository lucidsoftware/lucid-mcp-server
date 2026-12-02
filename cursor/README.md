# Lucid Cursor Plugin

Connect Cursor to the Lucid MCP for working with Lucid documents, diagrams, boards, and resources.

This plugin bundles the Lucid MCP server configuration and a unified agent skill so Cursor can search, fetch, create, edit, export, share, and comment on Lucid content.

## MCP server

| | |
|:--|:--|
| **Endpoint** | `https://mcp.lucid.app/mcp` |
| **Transport** | Streamable HTTP |
| **Authorization** | Interactive OAuth 2.0 with Dynamic Client Registration (DCR) or Client ID Metadata Documents (CIMD). The Lucid MCP server also supports Enterprise-managed authorization (cross-app access, or XAA) with supported clients and identity providers. |
| **Plans** | Free, Individual, Team, and Enterprise. Not available on [FedRAMP](https://help.lucid.co/hc/en-us/articles/8780203563284) accounts. |

Installing this plugin adds the Lucid MCP server via the bundled `mcp.json`. You can also connect manually in **Settings → Tools & MCP**:

```json
{
  "mcpServers": {
    "lucid": {
      "url": "https://mcp.lucid.app/mcp"
    }
  }
}
```

On first connect, follow the steps for the authorization option available in your setup. See [Authentication & data handling](#authentication--data-handling).

## Prerequisites

1. **Admin access (Team/Enterprise):** An account admin must enable MCP in the Lucid Admin Panel:
   - Open **Admin** → **Security** → **AI controls**
   - Under **MCP access**, enable **Allow users to connect**
   - Confirm with **Enable MCP**, then select **Save changes**
2. **Connect Lucid:** After installing the plugin, connect the Lucid MCP server in Cursor and follow the authorization steps for your setup.

Setup guide: [Integrate Lucid with AI tools using the Lucid MCP server](https://help.lucid.co/hc/en-us/articles/42578801807508-Integrate-Lucid-with-AI-tools-using-the-Lucid-MCP-server)

## Installation

Install from the Cursor plugin marketplace:

```bash
/add-plugin lucid
```

Or enable the plugin in **Settings → Plugins**.

## Local development (maintainers)

If you are developing this plugin inside the `lucid-mcp-server` monorepo, Cursor cannot load the repo root directly — the plugin manifest lives in this `cursor/` subfolder. Create a local symlink and load it as `lucid-dev`:

```bash
ln -sfn /path/to/lucid-mcp-server/cursor ~/.cursor/plugins/local/lucid-dev
```

Then run `/add-plugin lucid-dev`. See **[LOCAL-TESTING.md](./LOCAL-TESTING.md)** for the full rationale, naming guide, and verification checklist.

## Skills

| Skill | Description |
|:------|:------------|
| `lucid` | Search, fetch, create, edit, export, share, and comment on Lucid documents via the Lucid MCP. |

The skill is tool-agnostic — it uses the currently exposed Lucid MCP tools as the source of truth rather than a static tool list.

## What you can do

With the Lucid MCP server connected, you can ask Cursor to:

- **Search** Lucid documents for specific content
- **Summarize** document details and action items
- **Create shareable links** with the permission level you specify
- **Share documents** with collaborators by email
- **Create diagrams** from a natural-language prompt
- **Create org charts** from a CSV file or text
- **Edit, add, or delete shapes** in an existing document
- **Generate UML sequence diagrams** from PlantUML markup
- **Export documents** as PNG
- **Fetch images** attached to shapes in a document

## Example prompts

```
Show me all Lucid documents that talk about the website redesign project.
```

```
Find the 'Q4 Website Redesign Workflow' document in Lucid, and give me a summary of action items.
```

```
Create a diagram in Lucid that maps out a user authentication flow.
```

```
In my Lucid IT Escalation Process document, update all decision blocks to a red fill with bold white text.
```

```
Create a shareable link with view-only permissions for my 'FY26 Q3 Product Roadmap' document in Lucid.
```

```
Find and summarize my Lucid document about onboarding.
```

```
Export this Lucidchart page as PNG.
```

## Authentication & data handling

- **Interactive OAuth 2.0.** Complete the Lucid sign-in when Cursor prompts you. DCR or CIMD handles client registration without a fixed client ID or secret in `mcp.json`.
- **Enterprise-managed authorization (XAA).** If your client and identity provider support XAA and your organization has provisioned the Lucid connection, sign in with your work account. See [Authentication & data handling for the Lucid MCP server](../README.md#authentication--data-handling).
- The Lucid MCP server can access any Lucid document you have permission to access within your account. It cannot access documents owned by users outside your account.
- The server acts as a **pass-through** — it does not retain document content, user prompts, or queries. Your credentials are never shared outside your Lucid account.

> AI tools you set up with the Lucid MCP server are Non-Lucid Applications (as defined in Lucid's [Terms of Service](https://lucid.co/tos)). Your use of these AI tools is subject to the agreement between you and the third-party provider.

## Troubleshooting

| Symptom | Likely cause | What to do |
|:--------|:-------------|:-----------|
| MCP shows disconnected or prompts for auth | Authorization is missing or expired | Reconnect in **Settings → Tools & MCP** and complete sign-in if prompted. For XAA, ask your admin to verify that your work account has access to the Lucid connection. |
| Connection blocked on Team/Enterprise | Admin has not enabled MCP | Ask an admin to enable MCP under **Admin → Security → AI controls** |
| Plugin enabled but Lucid tools are unavailable | MCP server not connected | Confirm `lucid` shows as connected in **Settings → Tools & MCP** |
| FedRAMP account | MCP is not supported on FedRAMP | Use a non-FedRAMP Lucid account |
| `/lucid` skill does not appear | Plugin not enabled | Enable Lucid under **Settings → Plugins** and reload Cursor if needed |
| Tool calls fail after install | Stale authorization or wrong account | Reconnect Lucid and confirm you are signed in to the intended Lucid account for interactive OAuth or work account for XAA. |

## Support & feedback

- **Setup help:** [Lucid Help Center — MCP integration](https://help.lucid.co/hc/en-us/articles/42578801807508-Integrate-Lucid-with-AI-tools-using-the-Lucid-MCP-server)
- **Plugin issues & feature requests:** [Open an issue](https://github.com/lucidsoftware/lucid-mcp-server/issues) in this repository
- **General Lucid support:** [lucid.co/support](https://lucid.co/support)

## License

MIT License © Lucid Software Inc.
