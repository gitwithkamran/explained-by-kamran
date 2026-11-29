#!/usr/bin/env bash
# Reproduces the terminal demo from "Git and GitHub for Beginners (With Animations)".
# Fixed name, email and dates make the commit IDs match the video. Safe: works in a new folder only.
set -e
mkdir my-website && cd my-website
export GIT_AUTHOR_DATE="2026-12-01T10:00:00" GIT_COMMITTER_DATE="2026-12-01T10:00:00"
G="git -c user.name=Ana -c user.email=ana@example.com -c init.defaultBranch=main -c core.autocrlf=false"
$G init
printf '<h1>Hello</h1>\n' > index.html
$G status --short
$G add index.html && $G commit -m "Add home page"
printf 'body{font-family:sans-serif}\n' > style.css
$G add . && $G commit -m "Add styles"
$G log --oneline
$G switch -c dark-mode
printf 'body{background:#111;color:#eee}\n' >> style.css
$G commit -am "Dark mode"
$G switch main && $G merge dark-mode
$G log --oneline
