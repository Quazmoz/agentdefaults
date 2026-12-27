---
name: mra-tools
description: Call the local mobile-release-automation (MRA) MCP server correctly from GitHub Copilot for Google Play releases, promotions, listings, screenshots and pricing, RevenueCat catalog wiring, and AdMob inventory and reports. Use whenever a task touches an MRA tool (doctor, approval_policy, profile_*, android_*, play_*, rc_*, admob_*, mra_*) or asks to publish, promote, audit, or reconcile a mobile app with MRA.
---

# MRA tools for GitHub Copilot

Read [skills/mra-mcp-tool-usage.md](../../../skills/mra-mcp-tool-usage.md) before calling any MRA tool. It holds the full tool catalog, risk tiers, dry-run rules, recipes, and failure handling. For task ownership and authority, use the [Mobile Release and Monetization Automation agent](../../agents/mobile-release-automation-engineer.agent.md).

## Connect the server in VS Code

Add the local stdio server to `.vscode/mcp.json` (or your user MCP configuration) after following [INSTALL.md](../../../tools/mobile-release-automation/INSTALL.md):

```json
{
  "servers": {
    "mobile-release-automation": {
      "type": "stdio",
      "command": "${workspaceFolder}/tools/mobile-release-automation/.venv/bin/mra-agent-mcp"
    }
  }
}
```

Copilot CLI and other local clients register the same command as a local stdio server. Never point a client at the legacy `python -m mra.mcp_server`.

## Copilot-specific rules

- MRA works only in a local Copilot session (VS Code agent mode or Copilot CLI) on the operator's Mac. The cloud Copilot coding agent has no Keychain, Bitwarden session, or approval dialog: do not attempt MRA there; report that it is blocked.
- VS Code's own Allow prompt for an MCP tool call is not MRA approval. The native macOS dialog opened by the server is the only approval gate for high-risk writes.
- VS Code may show tool names with a server prefix. The names in the canonical catalog are the server's own names.
- Start every session with `doctor`, `approval_policy`, and `profile_get(profile)`.
- For screenshots, use the `google_play_images` field in `doctor` or `play_image_capabilities`. Foldable screenshots have **no public Play API backend**, including inventory, dry-run, upload, replacement and verification. Treat `unsupported_by_api` as non-retryable; stage native captures and use authorized browser automation in the dedicated Google Play Console section, outside MRA. Verify the exact app, locale, saved images and order in the UI. Hand off manually only when browser access, files, identity or authorization is blocked; never substitute phone/tablet screenshots, call private endpoints or bypass permissions/approval.
- Leave `dry_run` at its default `true` until the operator has authorized the exact write, then pass `dry_run=false` and read the result back.
- Never chain committed Play writes for one app (several locales, several carousels, phone plus Wear promotion). After the first commit sends changes to review, the rest are refused as `changes_in_review`.
- If a result has `status: human_approval_required`, stop and tell the operator. Do not retry or route around it.
- In agent mode you can run terminal commands. Use `mra --yes` only for an exact action the operator's current message authorizes, and never call `bws`, `security`, keyring, or `rc` token commands directly.
