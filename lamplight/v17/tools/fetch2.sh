#!/bin/bash
until grep -q "all done" /home/claude/lamp17/log/fetch.log; do sleep 60; done
/home/claude/lamp17/tools/fetchseq.sh jon6 jon7 jon8 jon9
