#!/bin/bash
# usage: getset.sh name  -> /home/claude/shk/raw/name/
set -e; N=$1; D=/home/claude/shk/raw/$N; mkdir -p $D; cd $D
[ -f sources.json ] && exit 0
parts=$(gh api repos/Saurabh008malik/smalik-x-poster/contents/research/assets --jq ".[]|select(.name|startswith(\"$N.zip.part\"))|.name")
rm -f all.zip
for p in $parts; do gh api -H "Accept: application/vnd.github.raw" repos/Saurabh008malik/smalik-x-poster/contents/research/assets/$p > $p; cat $p >> all.zip; rm $p; done
unzip -q -o all.zip && rm all.zip; ls img | wc -l
