#!/bin/bash
# the owner pastes the OpenAlex key at a hidden prompt. It is tested against OpenAlex BEFORE it is saved, so a bad paste never lands. Never shown.
read -rsp "Paste OpenAlex key, then Enter: " k; echo
k=$(printf %s "$k" | tr -d '[:space:]')
c=$(curl -s -o /dev/null -w "%{http_code}" "https://api.openalex.org/works?filter=fulltext.search:ibm_fez&per-page=200&page=2&select=id&api_key=$k")
[ "$c" = "200" ] || { echo "OpenAlex says $c for that key (${#k} characters). Not saved. Copy it again from openalex.org/settings/api"; exit 1; }
security add-generic-password -U -s openalex-api-key -a heuremen -w "$k" && echo "Saved and working (${#k} characters)."
