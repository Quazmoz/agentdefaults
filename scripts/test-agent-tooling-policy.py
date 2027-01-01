#!/usr/bin/env python3
"""Guard portable opt-in agent tooling and exercise the native hook without external packages."""
from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SIDECAR = ".agent-tools/ponytail-graft"
LAUNCHER = f"{SIDECAR}/bin/graft.cjs"
HOOK = ROOT / SIDECAR / "bin/ponytail-hook.cjs"

class ToolingTests(unittest.TestCase):
    def test_trail_mcp_and_portable_hooks(self):
        for path in (".cursor/mcp.json", ".kiro/settings/mcp.json"):
            servers = json.loads((ROOT / path).read_text())["mcpServers"]
            self.assertEqual(servers["trail"], {"command": "trail", "args": ["mcp"]})
            self.assertNotIn("graft", servers)
        cursor = json.loads((ROOT / ".cursor/hooks.json").read_text())["hooks"]
        self.assertEqual(set(cursor), {"postToolUse", "afterMCPExecution", "sessionEnd", "sessionStart"})
        for entries in cursor.values():
            for entry in entries:
                self.assertIn('node ".cursor/hooks/trail-hooks.cjs"', entry["command"])
        claude = json.loads((ROOT / ".claude/settings.json").read_text())["hooks"]
        self.assertEqual(sum(".trail/hook.cjs" in json.dumps(e) for e in claude["SessionStart"]), 1)
        self.assertEqual((ROOT / ".trail/hook.cjs").read_bytes(), (ROOT / ".cursor/hooks/trail-hooks.cjs").read_bytes())
        for path in (".cursor/hooks.json", ".claude/settings.json"):
            raw = (ROOT / path).read_text()
            for fragment in ("/Users/", "/home/"):
                self.assertNotIn(fragment, raw)

    def test_compact_generated_policy_and_hashes(self):
        core = (ROOT / SIDECAR / "bootstrap-core.cjs").read_text()
        body = core.split("const PONYTAIL_FENCE_BODY = `", 1)[1].split("`;", 1)[0]
        self.assertLess(len(body), 900)
        for path in ("AGENTS.md", "CLAUDE.md", ".github/copilot-instructions.md"):
            raw = (ROOT / path).read_text()
            if path != "CLAUDE.md":
                self.assertIn("<!-- trail:start -->", raw)
                self.assertIn("<!-- trail:end -->", raw)
            self.assertEqual(raw.split("<!-- ponytail:start -->", 1)[1].split("<!-- ponytail:end -->", 1)[0].strip(), body)
        manifest = json.loads((ROOT / SIDECAR / "skills-manifest.json").read_text())
        for path in (".cursor/rules/ponytail.mdc", ".kiro/steering/ponytail.md"):
            raw = (ROOT / path).read_bytes()
            self.assertTrue(raw.decode().endswith(body + "\n"))
            self.assertEqual(hashlib.sha256(raw).hexdigest(), manifest["rules"][path])

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable; Trail hook runtime unverified")
    def test_trail_offline_learning_fallback(self):
        node = shutil.which("node")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            hook = root / ".trail/hook.cjs"
            notes = root / ".trail/learnings"
            notes.mkdir(parents=True)
            shutil.copyfile(ROOT / ".trail/hook.cjs", hook)
            (notes / "2026-01-01-example.md").write_text("---\ntitle: Example active learning\nid: example\ndate: 2026-01-01\nstatus: active\n---\n")
            env = {**os.environ, "CLAUDE_PROJECT_DIR": str(root), "TRAIL_HOME": str(root / "empty-home"), "PATH": "", "HOME": str(root)}
            # Use a copy of the executable so global packages beside the real
            # Node installation cannot be selected by the upstream shim.
            local_node = root / Path(node).name
            shutil.copyfile(node, local_node)
            local_node.chmod(0o755)
            for event in ("session-start", "cursor-session-start"):
                result = subprocess.run([str(local_node), str(hook), event], env=env, cwd=root, capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, 0, result.stderr)
                output = json.loads(result.stdout)
                context = output["additional_context"] if event.startswith("cursor") else output["hookSpecificOutput"]["additionalContext"]
                self.assertIn("Example active learning", context)

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable; native hook runtime unverified")
    def test_hook_opt_in_and_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()  # Node reports real paths; macOS temp dirs are symlinks
            hook = root / SIDECAR / "bin/ponytail-hook.cjs"
            hook.parent.mkdir(parents=True)
            shutil.copyfile(HOOK, hook)
            env = os.environ.copy()
            env.pop("AGENTDEFAULTS_PONYTAIL_NATIVE", None)
            def run(action, enabled=False):
                return subprocess.run(["node", str(hook), action], env={**env, **({"AGENTDEFAULTS_PONYTAIL_NATIVE": "1"} if enabled else {})}, capture_output=True, text=True, timeout=10)
            for action in ("activate", "track", "subagent"):
                result = run(action)
                self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))
            self.assertFalse((root / SIDECAR / "state").exists())
            self.assertNotEqual(run("../bad").returncode, 0)
            self.assertNotEqual(run("activate", True).returncode, 0)
            pkg = root / SIDECAR / "node_modules/@dietrichgebert/ponytail"
            (pkg / "hooks").mkdir(parents=True)
            (pkg / "package.json").write_text("{}")
            (pkg / "hooks/ponytail-activate.js").write_text("process.stdout.write(JSON.stringify([process.env.CLAUDE_CONFIG_DIR,process.env.XDG_CONFIG_HOME,process.env.PLUGIN_DATA ?? null]))")
            result = run("activate", True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout), [str(root / ".claude"), str(root / SIDECAR / "state/config"), None])

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable; bootstrap guard unverified")
    def test_bootstrap_refuses_a_trail_checkout_before_changing_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            shutil.copytree(ROOT / SIDECAR, root / SIDECAR, ignore=shutil.ignore_patterns("node_modules", "state"))
            (root / ".trail").mkdir()
            before = sorted(root.rglob("*"))
            result = subprocess.run(["node", str(root / SIDECAR / "bootstrap.cjs")], capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode, 1)
            self.assertIn("managed by Trail", result.stderr)
            self.assertEqual(sorted(root.rglob("*")), before)

if __name__ == "__main__":
    unittest.main()
