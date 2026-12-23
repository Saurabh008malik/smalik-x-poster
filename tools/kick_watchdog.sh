#!/usr/bin/env bash
# 23 Dec 2026: starts the watchdog, unless it already ran in the last 25 minutes.
# GitHub's own timer started it only 19 times in a week instead of 119, so the safety net was asleep most of the day.
# Called at the end of the YouTube helper and the X flash runs, which a reliable outside timer starts every 30 minutes.
# Needs GH_TOKEN (actions: write) and GITHUB_REPOSITORY. Never fails the run that calls it.
SINCE=$(date -u -d '25 minutes ago' +%FT%TZ)
N=$(gh api "repos/$GITHUB_REPOSITORY/actions/workflows/watchdog.yml/runs?created=%3E%3D$SINCE&per_page=1" --jq '.total_count' 2>/dev/null)
if [ "${N:-0}" -gt 0 ] 2>/dev/null; then echo "Watchdog already ran in the last 25 minutes."; exit 0; fi
gh api -X POST "repos/$GITHUB_REPOSITORY/actions/workflows/watchdog.yml/dispatches" -f ref=main && echo "Watchdog started." || echo "::warning::Could not start the watchdog"
exit 0
