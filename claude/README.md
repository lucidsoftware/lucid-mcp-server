# Lucid Plugin for Claude

Connect Claude to the Lucid MCP server for working with Lucid documents, diagrams, boards, and resources.

This plugin bundles the remote MCP configuration and a Lucid skill.

## Overview

Simplify your workflow by connecting Claude and Lucid to generate new Lucidchart diagrams from conversations. Instantly create flowcharts, sequence diagrams, process maps, customer journey maps, and more. You can also search, edit, share, and summarize existing Lucid documents within Claude. Give Claude the foundational visual context needed to create code and plan projects without switching tools.

## Installation

For local testing or installation directly from this repository, add it as a plugin marketplace and install Lucid:

```text
/plugin marketplace add lucidsoftware/lucid-mcp-server
/plugin install lucid@lucid
```

If Claude Code asks you to reload plugins, run `/reload-plugins`.

**Lucid** is also listed in Anthropic's public marketplace at [claude.com/marketplace/plugins/lucid](https://claude.com/marketplace/plugins/lucid), where you can discover it. In Claude Code (2.1.287 or later), run the following and search for Lucid:

```text
/plugin directory
```

## Authentication

The plugin connects to `https://mcp.lucid.app/mcp` over streamable HTTP.

- **Interactive OAuth 2.0.** On first use in Claude Code, open `/mcp`, select the Lucid server, and complete the OAuth sign-in flow when prompted.
- **Enterprise-managed authorization (cross-app access, or XAA).** Where your Claude client and identity provider support XAA, your organization can provision the connection so you can sign in with your work account. See [Authentication & data handling](../README.md#authentication--data-handling).

Team and Enterprise administrators must first enable MCP access under **Admin → Security → AI controls** in Lucid. Lucid MCP is not available for FedRAMP accounts.

## Local development

Load the plugin directory directly from the repository root:

```bash
claude --plugin-dir ./claude
```

Validate the plugin manifest and component layout:

```bash
claude plugin validate ./claude --strict
```

After changing the manifest, MCP configuration, or skill layout, run `/reload-plugins` in Claude Code.

## Layout

```text
claude/
├── .claude-plugin/
│   └── plugin.json       # plugin metadata (name, version, description, icon)
├── .mcp.json             # remote Lucid MCP server configuration
├── assets/               # plugin icon images
├── skills/               # copies of the shared skills in the repo root skills/ folder
│   ├── lucid/                                    # core Lucid workflow guidance
│   ├── visualizations/                           # entry point for diagram and visual requests
│   ├── lucid-create-flowchart/
│   ├── lucid-diagram-bpmn/
│   ├── lucid-diagram-cloud-architecture/
│   ├── lucid-diagram-code/                       # includes references/ for C4, sequence, UML, and call graphs
│   ├── lucid-diagram-enterprise-architecture/
│   └── lucid-entity-relationship-diagram/
├── README.md
└── TESTING.md
```

Only `plugin.json` belongs inside `.claude-plugin/`. Claude Code discovers skills and other plugin components relative to the plugin root.

## Data sent to other services

The bundled `lucid` skill uses the Lucid MCP connection. If a user asks it to submit feedback about Lucid MCP, it may call `lucid_submit_feedback`. That MCP tool sends the feedback title and text to Lucid's Airfocus feedback form. It also sends the Lucid user ID, account ID, and client user agent when available.

This happens only when the feedback tool is called. The skill does not send ordinary document searches or document content to Airfocus.

The Airfocus request is made by the MCP server tool, rather than by a direct network call in the skill.

## Support

- [Lucid MCP setup guide](https://help.lucid.co/hc/en-us/articles/42578801807508-Integrate-Lucid-with-AI-tools-using-the-Lucid-MCP-server)
- [Repository issues](https://github.com/lucidsoftware/lucid-mcp-server/issues)
- [Lucid support](https://lucid.co/support)

## Legal

Use of Lucid services is also governed by Lucid's legal terms:

- [Terms of Service](https://lucid.co/tos)
- [Privacy Policy](https://lucid.co/privacy)
- [Supplemental AI Terms](https://lucid.co/supplemental-AI-terms)
