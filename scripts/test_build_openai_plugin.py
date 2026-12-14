"""Verify the OpenAI archive against the portable plugin."""

import json
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from scripts.build_openai_plugin import SOURCE, build


class OpenAIPluginTests(unittest.TestCase):
    def test_openai_archive_includes_only_the_logo_from_assets_and_adds_mixed_auth(self):
        original = (SOURCE / "mcp.json").read_bytes()
        original_manifest = (SOURCE / "plugin.json").read_bytes()
        manifest = json.loads(original_manifest)
        manifest["name"] = "app-69c597eebdd4819194fd9c4d03acedb6"
        interface = manifest["extensions"]["com.openai"]["interface"]
        logo = Path(interface["logo"]).as_posix()
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "dist" / "lucid-openai.zip"
            build(SOURCE, output)
            with ZipFile(output) as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual(json.loads(archive.read("plugin.json")), manifest)
                self.assertTrue(any(name.endswith("/SKILL.md") for name in archive.namelist()))
                self.assertEqual([name for name in archive.namelist() if name.startswith("assets/")], [logo])
                for name in archive.namelist():
                    if name not in {"plugin.json", "mcp.json"}:
                        self.assertEqual(archive.read(name), (SOURCE / name).read_bytes(), name)
                config = json.loads(archive.read("mcp.json"))

        self.assertEqual((SOURCE / "mcp.json").read_bytes(), original)
        self.assertEqual((SOURCE / "plugin.json").read_bytes(), original_manifest)
        extensions = config["mcpServers"]["lucid"].pop("extensions")
        self.assertEqual(config, json.loads(original))
        self.assertEqual(extensions["com.openai"]["auth"], {
            "type": "mixed",
            "client": {"mode": "dcr"},
            "defaultScopes": [],
            "baseScopes": [],
            "scopesSupported": ["offline_access"],
            "registrationUrl": "https://mcp.lucid.app/oauth/register",
            "revocationUrl": "https://mcp.lucid.app/oauth/revoke",
            "resource": "https://mcp.lucid.app/mcp",
            "tokenEndpointAuthMethodsSupported": ["client_secret_post", "none"],
            "authorizationServerBase": "https://mcp.lucid.app",
            "oidcEnabled": False,
            "authorizationUrl": "https://mcp.lucid.app/oauth/authorize",
            "tokenUrl": "https://mcp.lucid.app/oauth/token",
        })
