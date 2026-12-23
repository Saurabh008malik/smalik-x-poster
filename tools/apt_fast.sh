#!/usr/bin/env bash
# 23 Dec 2026: Ubuntu's download servers sometimes hang for many minutes, and a post waited for them until its slot was nearly over.
# This makes apt give up on a hanging server after 20 seconds and try again, up to 3 times. Safe to run more than once.
printf 'Acquire::http::Timeout "20";\nAcquire::https::Timeout "20";\nAcquire::Retries "3";\nDPkg::Lock::Timeout "60";\n' | sudo tee /etc/apt/apt.conf.d/99fast >/dev/null 2>&1
exit 0
