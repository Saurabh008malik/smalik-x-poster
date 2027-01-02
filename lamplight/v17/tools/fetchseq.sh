#!/bin/bash
# dispatch fetch-assets sets one at a time
R=repos/Saurabh008malik/smalik-x-poster
for N in "$@"; do
  while [ "$(gh api "$R/actions/workflows/fetch-assets.yml/runs?per_page=5" --jq '[.workflow_runs[]|select(.status!="completed")]|length')" != "0" ]; do sleep 60; done
  gh api -X POST $R/actions/workflows/fetch-assets.yml/dispatches -f ref=main -f "inputs[name]=$N" -f "inputs[config]=$(cat /home/claude/lamp17/cfg/$N.json)" && echo "$(date -u +%H:%M) dispatched $N"
  sleep 90
done
while [ "$(gh api "$R/actions/workflows/fetch-assets.yml/runs?per_page=5" --jq '[.workflow_runs[]|select(.status!="completed")]|length')" != "0" ]; do sleep 60; done
echo "$(date -u +%H:%M) all done"
