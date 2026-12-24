#!/bin/bash
# Browser binary for flow-mcp (FLOW_MCP_CHROME) that makes Vivaldi usable over CDP.
#
# The first CDP client to attach to a Vivaldi tab before Vivaldi's own UI has settled hangs
# that tab for good, and flow-mcp attaches as soon as <profile>/DevToolsActivePort exists.
# Vivaldi only writes that file for port 0, so start it on a chosen port and write the file
# here once the UI is up. Never probe the tab itself: an early probe causes the same hang.
# flow-mcp waits about 15 seconds for the file. Do not use flow-mcp's --cdp-port.
set -euo pipefail

VIVALDI="/Applications/Vivaldi.app/Contents/MacOS/Vivaldi"
SETTLE_SECS=5 # 2 was enough when measured on Vivaldi 8.3
profile="" ephemeral=0 args=()
for arg in "$@"; do
  case "$arg" in
    --remote-debugging-port=0) ephemeral=1; continue ;;
    --user-data-dir=*) profile="${arg#*=}" ;;
  esac
  args+=("$arg")
done

# Sign-in and --version runs do not use CDP.
if [[ $ephemeral -eq 0 || -z "$profile" ]]; then exec "$VIVALDI" "$@"; fi

port="$(node -e 'const s=require("net").createServer().listen(0,"127.0.0.1",()=>{console.log(s.address().port);s.close()})')"
port_file="$profile/DevToolsActivePort"
rm -f "$port_file"
# Vivaldi reopens the last session's tabs. flow-mcp prefers an existing Flow tab, and a
# restored background tab never answers CDP. Sign-in is stored in cookies, not here.
rm -f "$profile"/Default/Sessions/{Session,Tabs}_*

(
  for _ in {1..40}; do
    if curl -s -m 1 "http://127.0.0.1:$port/json/list" | grep -q '/window\.html"'; then
      sleep "$SETTLE_SECS"
      echo "$port" > "$port_file.tmp" && mv "$port_file.tmp" "$port_file"
      break
    fi
    sleep 0.2
  done
) >/dev/null 2>&1 &

exec "$VIVALDI" "--remote-debugging-port=$port" "${args[@]}"
