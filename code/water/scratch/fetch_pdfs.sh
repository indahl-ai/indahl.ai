#!/bin/zsh
# Download every 24-Month Study report RISE lists (keyless public files), 4 at a time, skipping files already present.
cd ~/forge/water_index/data/raw/24ms || exit 1
cat ~/forge/water_index/scratch/pdf_urls.txt | xargs -P 4 -I{} sh -c 'f=$(basename "{}"); [ -s "$f" ] || curl -s -m 300 --retry 2 -A "heuremen-water/0.1 (+https://indahl.ai/water)" -o "$f" "{}"'
ls | wc -l
du -sh .
