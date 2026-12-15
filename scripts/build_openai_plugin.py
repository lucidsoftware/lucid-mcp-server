#!/usr/bin/env python3
"""Build the OpenAI mixed-auth ZIP from the portable Lucid plugin."""

import argparse
import json
import subprocess
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

SOURCE = Path(__file__).resolve().parents[1] / "lucid"
OUTPUT = SOURCE.parent / "dist" / "lucid-openai.zip"


def openai_mcp_config(source: Path) -> str:
    config = json.loads((source / "mcp.json").read_text(encoding="utf-8"))
    server = config["mcpServers"]["lucid"]
    if server["url"] != "https://mcp.lucid.app/mcp":
        raise ValueError("Review OpenAI OAuth endpoints before changing the Lucid MCP URL")
    extension = server.setdefault("extensions", {}).setdefault("com.openai", {})
    # Explicit empty scopes and false preserve live settings during a portal update.
    extension["auth"] = {
        "type": "mixed",
        "client": {"mode": "dcr"},
        "authorizationUrl": "https://mcp.lucid.app/oauth/authorize",
        "tokenUrl": "https://mcp.lucid.app/oauth/token",
        "defaultScopes": [],
        "baseScopes": [],
        "scopesSupported": ["offline_access"],
        "registrationUrl": "https://mcp.lucid.app/oauth/register",
        "revocationUrl": "https://mcp.lucid.app/oauth/revoke",
        "resource": server["url"],
        "tokenEndpointAuthMethodsSupported": ["client_secret_post", "none"],
        "authorizationServerBase": "https://mcp.lucid.app",
        "oidcEnabled": False,
    }
    return json.dumps(config, indent=2) + "\n"


def build(source: Path, output: Path) -> None:
    # Keep local scratch files out of the public package.
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=source, text=True)
    names = tracked.rstrip("\0").split("\0")
    if not {"plugin.json", "mcp.json"}.issubset(names):
        raise ValueError("Expected tracked plugin.json and mcp.json in the plugin root")

    manifest = json.loads((source / "plugin.json").read_text(encoding="utf-8"))
    manifest["name"] = "app-69c597eebdd4819194fd9c4d03acedb6"
    interface = manifest["extensions"]["com.openai"]["interface"]
    logo = Path(interface["logo"]).as_posix()
    if logo not in names:
        raise ValueError(f"Expected tracked OpenAI logo at {logo}")

    config = openai_mcp_config(source)
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        archive.writestr("plugin.json", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        archive.writestr("mcp.json", config)
        for name in names:
            if name in {"plugin.json", "mcp.json"} or (name.startswith("assets/") and name != logo):
                continue
            archive.write(source / name, name)


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    build(SOURCE, OUTPUT)
    print(f"Created {OUTPUT}")
