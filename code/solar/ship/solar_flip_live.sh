set -e
cd ~/forge/ledger
for id in solar.m1.skill solar.m1.bins solar.x1.skill solar.mid5_1.skill solar.mid6_1.skill solar.hi5_1.skill solar.hi6_1.skill solar.desc.estk5 solar.desc.gfzkp5 solar.join; do
  python3 ledger.py set $id --field status --to live --why "SOLAR /solar page placed in build_site.py in this ship (site_lock run)" --evidence solar_index/CHECKS.md
done
