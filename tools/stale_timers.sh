#!/usr/bin/env bash
# 23 Dec 2026: part of the watchdog. If one of the outside timers (cron-job.org) stops, its job is started from here,
# so the slots keep filling until the timer is back. A job with nothing due only does a quick check.
# Needs GH_TOKEN (actions: write) and GITHUB_REPOSITORY. DRY=yes only prints what it would start.
R="repos/$GITHUB_REPOSITORY/actions/workflows"
NOW=$(date -u +%s); H=$((10#$(date -u +%H)))
age () {  # minutes since the last run of workflow $1 was created (99999 = could not be read / never)
  T=$(gh api "$R/$1/runs?per_page=1" --jq '.workflow_runs[0].created_at // empty' 2>/dev/null) || return 1
  [ -z "$T" ] && return 1
  echo $(( (NOW - $(date -u -d "$T" +%s)) / 60 ))
}
start () { W=$1; shift; echo "::warning::$W has not run for $A minutes - starting it here (is its cron-job.org timer still on?)"
  [ "$DRY" = "yes" ] && return 0
  gh api -X POST "$R/$W/dispatches" -f ref=main "$@" || echo "Could not start $W"; }
# X accounts Wall St Pulse + The Inference: slots from 7:00 AM to about 10:30 PM New York time
if [ "$H" -ge 11 ] || [ "$H" -le 3 ]; then A=$(age xacc.yml) && [ "$A" -gt 45 ] && start xacc.yml -f 'inputs[account]=wsp' -f 'inputs[dry_run]=false'; fi
# X @Smalik_wc + Cricket Ki Baat flashes: 7:30 AM to 11:15 PM IST
if [ "$H" -ge 2 ] && [ "$H" -le 17 ]; then A=$(age xflash.yml) && [ "$A" -gt 45 ] && start xflash.yml -f 'inputs[dry_run]=false'; fi
# YouTube helper (Lamplight Scripture + The Sleepy Biographer): all day
A=$(age ytq.yml) && [ "$A" -gt 75 ] && start ytq.yml -f 'inputs[action]=run'
# Facebook / Instagram posts that are due but still wait in a queue: start the publisher 20 to 80 minutes after their time
DUE=$(python3 - <<'P'
import datetime as dt, glob, json
now, n = dt.datetime.now(dt.timezone.utc), 0
for f in glob.glob("money/queue/*.json") + glob.glob("adda/queue/*.json") + glob.glob("usfin/*/queue/*.json"):
    try:
        late = (now - dt.datetime.fromisoformat(json.load(open(f))["publish_at"])).total_seconds() / 60
    except Exception:
        continue
    n += 20 <= late <= 80
print(n)
P
)
if [ "${DUE:-0}" -gt 0 ]; then A=$(age money-publish.yml) && [ "$A" -gt 8 ] && start money-publish.yml -f 'inputs[mode]=post'; fi
echo "Timer check finished (posts waiting: ${DUE:-?})."
exit 0
