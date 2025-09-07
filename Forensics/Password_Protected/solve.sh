#!/bin/bash

# get libc from libc.blukkat.me, the one with the correct CRC is the one
zip libc.zip libc.so.6
# install bkcrack from https://github.com/kimci86/bkcrack
KEYS=$(bkcrack -C encrypted.zip -c libc.so.6 -P libc.zip -p libc.so.6 2>&1 | tail -1)
rm libc.zip
# sets the password of the new zip to "password"
bkcrack -C encrypted.zip -k $KEYS -U unlocked.zip password
unzip -P password unlocked.zip -d unlocked
cat unlocked/flag.txt
rm -rf unlocked.zip unlocked
