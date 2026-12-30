# Check blocks (watch/readcheck.py). One entry per reading, appended, never edited after commit.

## 2026-11-10 06:40 NEO desk first read: JPL close-approach distance ranges stated from an earlier orbit solution against the latest solution, by lead, from archived copies since 2024
packs: P,O
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: PLAN.md committed 2314da1 at 06:07:37 -05:00 (sha256 1a571404, data/plan_seal.json), first comparison 11:14:08Z, plan file unchanged since. Same quantity both sides (dist, dist_min, dist_max in au from the same API, version 1.5 on all 58 used copies and the current record). The none is the same-solution row: 195 rows whose latest orbit_id equals the stated one, 195 agree to 1 part in 100,000. Drops by reason, all leads cell: same solution 161, edge 37, wide range 21, no record 1 (2024 BY15, JPL answers object not found), not yet 5,915. Statements outside the frame 27,031 and copied after the approach 3,503 are counted and not scored. None of the drop rules reads the outcome
- II: holds: every cell prints inside, farther and closer apart, never a net (all leads 465 inside, 8 farther, 6 closer of 479). Repeat floor: the same-solution rows show zero moves, so a move is a change of solution and not read noise. No chance figure is compared with the count of outside rows
- III: holds: outside rows keep their side and are dated: 8 above and 6 below, all in the cell stated more than 30 days ahead. The two shorter cells have none (193 of 193 and 100 of 100). Shift printed signed in stated sigma and in km
- V: holds: plan ruler is the latest solution's whole 3-sigma interval against the stated range, 95% Wilson, object counted once. Two other rulers computed after the data and not used for the outcome: latest nominal as a point (500 of 516 inside, 95.0 to 98.1 percent) and every row counted (623 of 645, 94.9 to 97.7 percent). All three read below for all leads and for more than 30 days. They differ on 8 to 30 days: object-once and the point ruler read cannot tell (100 of 100, 105 of 105), every-row reads below (155 of 161), where six later statements of approaches whose first statement was made earlier fall in that lead and read outside. The plan ruler decides
- VI: holds: four outcomes kept, both alternatives stated in the plan. Cells: all leads BELOW (95.2 to 98.2 percent against 99.7), 0 to 7 days CONSISTENT (193 of 193, lower bound 98.05), 8 to 30 days CANNOT_TELL (100 of 100, lower bound 96.3), more than 30 days BELOW (172 of 186, 87.8 to 95.5 percent). August 2026 subset CANNOT_TELL (14 of 14 scored, 7 cannot tell). The 99.7 percent is named as our reading. Size that matters: 11 of the 14 outside rows moved under 2,000 km on stated ranges 58 to 961 km wide, the other three moved 2,859, 24,116 and 338,072 km
- R: holds: counts read from summary_neo.json and data/neo.json of this run. Two rows read against raw text: 2007 DB61 stated in cad_20240209054243 (orbit 17, 0.0229416956781118, range 0.0229407728638919 to 0.022942618500816) and latest in cad_current.json under its number 887773 (orbit 32, 0.0229532982735211). 2017 WJ2 stated orbit 5, 0.0399993405263048, range 0.0381962016296112 to 0.0513871035773619, latest orbit 12, 0.0377394695502412. Reader gate rows are in data/known_good_rows.json, one replaced before the first full read because its copy was a Ceres query that the frame excludes. An earlier run stopped on a gate (reader) and printed every outcome as cannot tell, as designed
- P1: holds: the two API definitions and the CNEOS sentence ("Earth close-approach statistics for a given NEO can change (often by large amounts) as new data become available and the orbit is updated.") copied from the fetched pages ssd-api.jpl.nasa.gov/doc/cad.html and cneos.jpl.nasa.gov/ca/neo_ca_info.html on 10 Nov 2026
- P2: holds: page names the API and its version, links each outside row to its archived copy, and its figures live in summary_neo.json (cells, outside_range, august_rows) and data/neo.json (every row)
- P3: holds: nominal, minimum, maximum and 3-sigma as JPL prints them. "Farther" and "closer" are our words for above and below the stated range and the note defines them
- P4: holds: page says a later distance outside the range is a later distance outside the range and does not say why it moved. No ephemeris, force model, astrometry or weighting cause is named in the page, plan or summary
- P5: holds: every interval is labelled a 95% Wilson interval, the stated and latest ranges are labelled 3-sigma, the shift is labelled as nominal move over one sixth of the stated range
- P6: caught: the first draft said most rows come from the 9 February 2024 copy. That is true of rows read (14,667 of 15,283) and not of scored rows (170 of 479). The page now gives both the scored share and that the copy holds 13 of the 14 outside rows. Without that copy the scored rows are 308 of 309 inside (98.2 to 99.9 percent), stated in this file as an after-data check
- P7: n/a: not shipped by this agent. No ledger line, no site build edit, no tick bus edit. The operator places the page and ships through ship.sh
- P8: holds: neo.html parsed with every tag closed, 42 table rows, visible text read in full. It uses /style.css from the site, so the look is checked only when the site build places it
- P9: holds: lint_copy.py on neo.html gives 0 hits (no semicolons, no AI statements, no judgement words, no cause wording, no digits in headings). Heuremen LLC named, "our reading" and "this desk" for first person
- P10: holds: three additions after the data are labelled here and are display only: the move in km (addition 1), the count of scored and outside rows by copy day, and the two extra rulers in V. No rule, threshold, lead cell or outcome definition changed after the plan
- O1: cannot tell: the rider is not on the tick bus. The operator places it. No timer installed by this agent
- O2: holds: a failed fetch names its source in sources.stale and the run falls back to the last copy. A 400 from JPL is not retried. A failed gate turns every scored outcome into cannot tell and keeps the original
- O3: n/a: no GPU used, network reads and arithmetic on the CPU
- O4: holds: summary carries generated time, first and last stated copy times, own_first_copy, and data/neo_history.jsonl gets one line per run
- O5: holds: neo_tick.py chdirs to its own folder and every path is under it. Standard library only
- O6: n/a: no GPU job runs in this rider

## Data access and terms (scouted 10 Nov 2026)
- JPL SSD/CNEOS APIs (cad.api, sbdb.api, sentry.api, horizons.api), keyless. Fair use policy at https://ssd-api.jpl.nasa.gov/doc/index.php: requests limited to those reasonably necessary, cache and reuse, one request at a time, back off on errors, an application-specific User-Agent with product name, version and contact information, no embedding of the APIs in a website, check the version field. The rider sends heuremen-neo/0.1 (+https://indahl.ai/neo), one request at a time, 1.5 s apart. The contact in the User-Agent is the page address, which does not exist until the page ships.
- Earlier solutions: not served by JPL. cad.api is current only. sbdb.api returns one orbit and alt-orbits is empty for asteroids. Horizons prints one solution per asteroid. Sentry removed list has designation and removal time only.
- Internet Archive: 83 copies of cad.api responses since January 2024, 58 with usable Earth data, read through the CDX index and raw-copy addresses.
- Sentry: summary (2,242 objects) and removed list (3,597) stored once a day in data/snapshots, not scored.
- MPC: circulars carry dated elements and no close-approach range. Not used. Its terms page was not located at the addresses tried.
- Own copies: data/snapshots/cad_*.json.gz, at most one per 6 hours, tracked in git because they cannot be fetched again.

## 2026-11-10 08:55 NEO ship after the outside referee: referee fixes R1 and R3 to R6 in the page and the headline, ledger rows for the four lead cells and the dependence figures, page at /neo under ATLAS, feed /neo/live.json, rider publishing on the tick bus
packs: P,O
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: the none is unchanged from the first read (195 same-solution rows, 195 agree to 1 part in 100,000). The referee recount (neo_index_referee/code/recount.py, own reader, own aliasing, own Wilson) reproduces every row outcome and headline flag of data/neo.json, 0 differences in 15,283 rows. Drops by reason are the first read's
- II: holds: every cell still prints inside, farther and closer apart. The new dependence block prints each cell again without the copy of 9 February 2024 (all leads 308 of 309, 0 to 7 days 185 of 185, 8 to 30 days 99 of 99, more than 30 days 24 of 25) beside the plan reading, never in place of it
- III: holds: outside rows keep their side and are dated (8 farther, 6 closer, all stated more than 30 days ahead). Lopsided stated ranges are flagged by the code (2022 CE2 at 0.009 of its range, 1999 AO10 at 0.0044, 2017 WJ2 at 0.1367) and the page says why a small shift in stated sigma can still leave such a range
- V: holds: the plan ruler decides. Two more rulers are printed as display only: each cell against 98.9 percent (1 - exp(-4.5), the share of a two-dimensional normal inside its 3-sigma ellipse, from the CNEOS wording "based on the 3-sigma Earth target-plane error ellipse"), which gives the same outcome in all four cells, and the outcome a consistent cell at its floor would take with one row outside (0 to 7 days: cannot tell)
- VI: holds: four outcomes kept. Cells unchanged: all leads BELOW (465 of 479, 95.2 to 98.2 percent), 0 to 7 days CONSISTENT (193 of 193, lower bound 98.05), 8 to 30 days CANNOT_TELL (100 of 100), more than 30 days BELOW (172 of 186). Without the copy of 9 February 2024 all leads reads consistent and 0 to 7 days reads cannot tell, and the headline says the first of these
- R: holds: counts read from summary_neo.json of the offline run at 13:5x UTC on the same raw files as the first read (generated field). The dependence block, nominal_position and lopsided were added after the data at the referee and are labelled in summary_neo.json after_data_note
- P1: holds: API definitions and the CNEOS legend sentence rechecked on the fetched pages ssd-api.jpl.nasa.gov/doc/cad.html, cneos.jpl.nasa.gov/ca/ and cneos.jpl.nasa.gov/ca/neo_ca_info.html on 10 Nov 2026. The uncertainties page measures the minimum to Earth's surface where the table legend and the API say center. Noted here, not printed
- P2: holds: page figures come from summary_neo.json through build_page.py and neo_headline.py, the feed /neo/live.json is the same summary, every outside row links its archived copy, the ledger rows neo.* cite summary_neo.json
- P3: holds: nominal, minimum, maximum and 3-sigma as JPL prints them. Farther and closer defined on the page
- P4: holds: no cause named for any move. The lopsided note describes the stated range, not why the object moved. The independence sentence says rows from one copy share one moment of JPL's data and names no cause
- P5: holds: every interval labelled a 95% Wilson interval, the 98.9 percent labelled as the share inside a 3-sigma ellipse under a normal distribution
- P6: fixed: referee R4. The draft headline led with the pooled cell and kept the dependence at the bottom. The headline line now says all outside rows were stated more than 30 days ahead, 13 come from one archived copy of 9 February 2024 holding 161 of the 186 statements made that far ahead, without it 308 of 309 are inside, and the 0 to 7 day result with its one-row fragility. Referee R3: the 32 percent sentence is removed
- P7: holds: ledger rows written before the site edit, release through ledger/ship.sh only, live check after the ship
- P8: cannot tell: checked after the ship on the live page (recorded in the ship report)
- P9: holds: lint_copy.py 0 hits on neo.html, no semicolons, no digits in headings, Heuremen LLC named, our reading marked
- P10: holds: after-data additions are display only and labelled in summary_neo.json and in this entry. No rule, threshold, lead cell or outcome changed
- O1: holds: the rider was already on the tick bus every 60 ticks. It now runs with --publish and puts neo_live in the site KV. The worker serves it at /neo/live.json. TAPE and the activity tags list neo
- O2: holds: a failed KV put is logged as publish FAILED and added to sources.stale in the summary
- O3: n/a: no GPU used, network reads and arithmetic on the CPU only
- O4: holds: the feed carries updated and generated, the live_headline row reads it as stale after 9 h
- O5: holds: neo_tick.py chdirs to its own folder, wrangler is called by absolute path with PATH set as the WATER rider does
- O6: n/a: no GPU job runs in this rider

## 2026-11-11 06:54 NEO ship after second outside referee (11 Nov): once-per-object by latest designation, lead-split headline, three display additions, run lock
packs: P,O
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: the none is unchanged. Same-solution rows still agree on distance (gate join passed on the run). Second referee recount (neo_index_referee/recount.py, own reader) reproduced every row outcome, reason, copy and lead of data/neo.json, 0 differences in 15,299 rows, and 19 of 19 live JPL spot-checks matched to 1e-9 au
- II: holds: every cell still prints inside, farther and closer apart. Cell readings are unchanged: 0 to 7 days CONSISTENT (193 of 193, lower bound 98.05), 8 to 30 days CANNOT_TELL (100 of 100), more than 30 days BELOW (172 of 186). The dependence block still prints each cell without the copy of 9 February 2024 beside the plan reading
- III: holds: outside rows keep their side and date (8 farther, 6 closer, all stated more than 30 days ahead). Added after the data: 11 of the 14 stated ranges were under 1,000 km wide, computed in neo_tick.py (more.outside_under_1000km_wide)
- V: holds: the plan ruler decides. Added after the data and display only: the later nominal distance read alone against the stated range, counting rows that cross an edge, 500 of 516 inside, which reads the same as the plan ruler
- VI: fixed: post-seal bookkeeping fix, by the plan's own words "an object is counted once". neo_tick.py cell() and once_all() keyed the count on the stated designation, so 2014 FP47 and 671076 (one object under two names) were two rows in all leads. They are now keyed on the latest record designation (latest_des). Before: all leads 479 scored, 465 inside, 8 farther, 6 closer, 95.15 to 98.25, BELOW. After: all leads 478 scored, 464 inside, 8 farther, 6 closer, 95.1 to 98.2, BELOW (all leads BELOW (464 of 478, 95.1 to 98.2 percent)). The other three lead cells are unchanged because the two rows sit in different lead cells. No threshold, rule or outcome moved
- R: holds: every count on the page is read from summary_neo.json of the offline run on 11 Nov 2026 (generated field) over the same raw files. Cannot tell counts moved since the first ship because new own copies and new rows came in (all leads 227, 0 to 7 days 52, more than 30 days 166). Added after the data and marked on the page: the over-365-day split (the copy of 9 February 2024 gives 169 of the 478 scored rows and 13 of the 14 outside, and all 91 scored statements made more than 365 days ahead are from it, 80 inside, from other copies more than 30 days ahead 25 scored and 24 inside)
- P1: holds: quotes unchanged from the 10 Nov entry
- P2: holds: page figures come from summary_neo.json through build_page.py and neo_headline.py, the feed /neo/live.json is the same summary, the ledger rows neo.* cite this file
- P3: holds: nominal, minimum, maximum and 3-sigma as JPL prints them. Farther and closer defined on the page
- P4: holds: no cause named for any move. The new sentences describe the stated ranges and the copies, not why the object moved
- P5: holds: every interval labelled a 95% Wilson interval, the 98.9 percent labelled as the share inside a 3-sigma ellipse under a normal distribution
- P6: fixed: referee 2 item 6. The lead now opens with the lead-time split, the 0 to 7 day result first (193 of 193, consistent, one row outside would make it cannot tell), then the all-leads reading below, then that it rests mostly on the one copy of 9 February 2024 with the without-that-copy figure (308 of 309, consistent). The filler sentence about a later distance outside the range is deleted
- P7: holds: ledger rows written before the site edit, release through ledger/ship.sh inside ledger/site_lock.py only, live check after the ship
- P8: cannot tell: checked after the ship on the live page (recorded in the ship report)
- P9: holds: lint_copy.py 0 hits on neo.html, no semicolons, no counts of our own things in headings, Heuremen LLC named, our reading marked. The counts in the lead are JPL approaches, not our pages
- P10: holds: after-data additions are display only, each says it was added after the data on the page, and the after_data_note in summary_neo.json names them. No rule, threshold, lead cell or outcome changed
- O1: holds: the rider is already on the tick bus every 60 ticks with --publish. A run lock was added in neo_tick.py (fcntl non-blocking flock on neo_index/.neo_tick.lock, exit 0 quietly when held) because a run can take about 4 minutes. tick_bus.py is unchanged
- O2: holds: a failed KV put is logged as publish FAILED and added to sources.stale in the summary
- O3: n/a: no GPU used, network reads and arithmetic on the CPU only
- O4: holds: the feed carries updated and generated, the live_headline row reads it as stale after 9 h
- O5: holds: neo_tick.py chdirs to its own folder, the lock path is absolute from its own folder, wrangler is called by absolute path with PATH set
- O6: n/a: no GPU job runs in this rider

## 2026-11-11 11:16 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-11T14:23:11Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-11T14:23:11Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-11T14:23:11Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9707, lo 0.9514, hi 0.9825, unit 464 of 478, outcome BELOW, as printed: all leads 478 464 8 6 97.1 95.1 to 98.2 below 228
row-record neo.cell.lead0_7: value 1.0, lo 0.9805, hi 1.0, unit 193 of 193, outcome CONSISTENT, as printed: 0 to 7 days 193 193 0 0 100.0 98.0 to 100.0 consistent 53
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 166
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 478 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 478 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9968, lo 0.9819, hi 0.9994, unit 308 of 309, outcome CONSISTENT, as printed: Without that copy 308 of 309 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 185 of 185 and reads cannot tell.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 500, lo None, hi None, unit of 516, outcome COUNT, as printed: 500 of 516 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-11 11:34 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-11T16:29:29Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-11T16:29:29Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-11T16:29:29Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9708, lo 0.9515, hi 0.9825, unit 465 of 479, outcome BELOW, as printed: all leads 479 465 8 6 97.1 95.2 to 98.2 below 228
row-record neo.cell.lead0_7: value 1.0, lo 0.9806, hi 1.0, unit 194 of 194, outcome CONSISTENT, as printed: 0 to 7 days 194 194 0 0 100.0 98.1 to 100.0 consistent 53
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 166
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 479 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 479 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9968, lo 0.982, hi 0.9994, unit 309 of 310, outcome CONSISTENT, as printed: Without that copy 309 of 310 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 186 of 186 and reads cannot tell.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 501, lo None, hi None, unit of 517, outcome COUNT, as printed: 501 of 517 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-11 20:19 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-12T01:17:33Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-12T01:17:33Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-12T01:17:33Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9709, lo 0.9517, hi 0.9826, unit 467 of 481, outcome BELOW, as printed: all leads 481 467 8 6 97.1 95.2 to 98.3 below 226
row-record neo.cell.lead0_7: value 1.0, lo 0.9808, hi 1.0, unit 196 of 196, outcome CONSISTENT, as printed: 0 to 7 days 196 196 0 0 100.0 98.1 to 100.0 consistent 51
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 166
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 481 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 481 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9968, lo 0.9821, hi 0.9994, unit 311 of 312, outcome CONSISTENT, as printed: Without that copy 311 of 312 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 188 of 188 and reads cannot tell.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 503, lo None, hi None, unit of 519, outcome COUNT, as printed: 503 of 519 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-12 01:52 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-12T05:43:09Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-12T05:43:09Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-12T05:43:09Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9709, lo 0.9517, hi 0.9826, unit 467 of 481, outcome BELOW, as printed: all leads 481 467 8 6 97.1 95.2 to 98.3 below 227
row-record neo.cell.lead0_7: value 1.0, lo 0.9808, hi 1.0, unit 196 of 196, outcome CONSISTENT, as printed: 0 to 7 days 196 196 0 0 100.0 98.1 to 100.0 consistent 52
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 166
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 481 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 481 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9968, lo 0.9821, hi 0.9994, unit 311 of 312, outcome CONSISTENT, as printed: Without that copy 311 of 312 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 188 of 188 and reads cannot tell.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 503, lo None, hi None, unit of 519, outcome COUNT, as printed: 503 of 519 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-12 05:36 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-12T10:24:43Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-12T10:24:43Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-12T10:24:43Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.971, lo 0.9518, hi 0.9826, unit 468 of 482, outcome BELOW, as printed: all leads 482 468 8 6 97.1 95.2 to 98.3 below 227
row-record neo.cell.lead0_7: value 1.0, lo 0.9809, hi 1.0, unit 197 of 197, outcome CONSISTENT, as printed: 0 to 7 days 197 197 0 0 100.0 98.1 to 100.0 consistent 52
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 166
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 482 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 482 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9968, lo 0.9821, hi 0.9994, unit 312 of 313, outcome CONSISTENT, as printed: Without that copy 312 of 313 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 189 of 189 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 504, lo None, hi None, unit of 520, outcome COUNT, as printed: 504 of 520 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-12 10:25 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-12T15:24:46Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-12T15:24:46Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-12T15:24:46Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.971, lo 0.9518, hi 0.9826, unit 468 of 482, outcome BELOW, as printed: all leads 482 468 8 6 97.1 95.2 to 98.3 below 228
row-record neo.cell.lead0_7: value 1.0, lo 0.9809, hi 1.0, unit 197 of 197, outcome CONSISTENT, as printed: 0 to 7 days 197 197 0 0 100.0 98.1 to 100.0 consistent 53
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 166
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 482 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 482 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9968, lo 0.9821, hi 0.9994, unit 312 of 313, outcome CONSISTENT, as printed: Without that copy 312 of 313 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 189 of 189 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 504, lo None, hi None, unit of 520, outcome COUNT, as printed: 504 of 520 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-12 10:26 Faults and Guards 2.0 migration: reason codes, REQ-13 line, edge convention, band for the CONSISTENT cell, addendum
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: n/a: no baseline or null is built by this change, PLAN.md is not edited and its seal in data/plan_seal.json still matches, the addendum is a new file committed as d32a397 before any reading under it
- II: n/a: no repeated item, one row per object per cell as before and the Wilson intervals are unchanged
- III: holds: farther and closer stay separate columns, every non-outcome number of summary_neo.json (scored, inside, above, below, share, lo, hi, cannot_tell and the by-why counts) compared equal in all 5 cells before and after the code change, 0 differences
- V: holds: the rule is named in PLAN_ADDENDUM_std2.md before any reading under it, ABOVE and BELOW against 0.9973 and CONSISTENT in the band 0.98 to 1.0 with closed edges, the band is the plan's own 0.98 floor with the cap of a share as its upper edge and no new tolerance
- VI: holds: four outcomes kept and every CANNOT_TELL carries one closed reason, 0 to 7 days stays CONSISTENT with interval 0.9809 to 1.0, all leads stays BELOW, 8 to 30 days stays CANNOT_TELL STRADDLES_EDGE, the both-alternatives test is not applied because the plan names no size that matters and the addendum says so
- R: holds: counts and reasons are read from summary_neo.json after re-running neo_tick.py offline, rule self-test and kit self-test passed, all leads 468 of 482, 0 to 7 days 197 of 197, row reasons 169 NO_INTERVAL_FORMABLE and 38 STRADDLES_EDGE and 21 TOO_WIDE_TO_RESOLVE in all leads, 5,930 NOTHING_RETURNED approaches not yet passed apart
- P1: n/a: no quotation of any source in this change
- P2: n/a: no new figure, every number keeps its source on the page
- P3: n/a: no setting labels of any source are touched by this change
- P4: holds: no cause is named, the added text says only which closed reason a CANNOT_TELL carries and what the edges are
- P5: holds: the Wilson 95 percent interval is still named beside each cell and the page note states the closed edges and the minimum of 10 scored rows as TOO_WIDE_TO_RESOLVE
- P6: holds: the headline line is the same sentences as before plus the reason beside cannot tell and the REQ-13 lines of the 0 to 7 day and all-leads cells read from the summary, no stronger than the reading
- P7: holds: no outcome moved so no ledger outcome changed, refresh_page.py run under the ledger lock refreshed 3 neo.* rows before any release and then 0, the owner ships with ship.sh
- P8: cannot tell: neo.html rebuilt by build_page.py and lint_copy.py reported 0 hits, but the page was not rendered in a browser or served because nothing is deployed from this session
- P9: holds: plain sentences without semicolons in the added page text, no count of our own things in any heading, lint_copy.py 0 hits
- P10: holds: the addendum is dated 12 Nov 2026 and written before any reading under the new rule, no rule set after the data

## 2026-11-12 21:19 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-13T01:15:54Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-13T01:15:54Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-13T01:15:54Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.971, lo 0.9518, hi 0.9826, unit 468 of 482, outcome BELOW, as printed: all leads 482 468 8 6 97.1 95.2 to 98.3 below 228
row-record neo.cell.lead0_7: value 1.0, lo 0.9809, hi 1.0, unit 197 of 197, outcome CONSISTENT, as printed: 0 to 7 days 197 197 0 0 100.0 98.1 to 100.0 consistent 53
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 166
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 482 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 482 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9968, lo 0.9821, hi 0.9994, unit 312 of 313, outcome CONSISTENT, as printed: Without that copy 312 of 313 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 189 of 189 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 506, lo None, hi None, unit of 522, outcome COUNT, as printed: 506 of 522 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-13 00:38 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-13T03:25:41Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-13T03:25:41Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-13T03:25:41Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.971, lo 0.9519, hi 0.9827, unit 469 of 483, outcome BELOW, as printed: all leads 483 469 8 6 97.1 95.2 to 98.3 below 229
row-record neo.cell.lead0_7: value 1.0, lo 0.981, hi 1.0, unit 198 of 198, outcome CONSISTENT, as printed: 0 to 7 days 198 198 0 0 100.0 98.1 to 100.0 consistent 53
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 483 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 483 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9968, lo 0.9822, hi 0.9994, unit 313 of 314, outcome CONSISTENT, as printed: Without that copy 313 of 314 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 190 of 190 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 507, lo None, hi None, unit of 523, outcome COUNT, as printed: 507 of 523 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-13 03:52 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-13T07:43:44Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-13T07:43:44Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-13T07:43:44Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9711, lo 0.952, hi 0.9827, unit 470 of 484, outcome BELOW, as printed: all leads 484 470 8 6 97.1 95.2 to 98.3 below 229
row-record neo.cell.lead0_7: value 1.0, lo 0.9811, hi 1.0, unit 199 of 199, outcome CONSISTENT, as printed: 0 to 7 days 199 199 0 0 100.0 98.1 to 100.0 consistent 53
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 484 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 484 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9968, lo 0.9822, hi 0.9994, unit 314 of 315, outcome CONSISTENT, as printed: Without that copy 314 of 315 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 191 of 191 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 508, lo None, hi None, unit of 524, outcome COUNT, as printed: 508 of 524 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-13 08:11 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-13T11:59:38Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-13T11:59:38Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-13T11:59:38Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9711, lo 0.9521, hi 0.9827, unit 471 of 485, outcome BELOW, as printed: all leads 485 471 8 6 97.1 95.2 to 98.3 below 230
row-record neo.cell.lead0_7: value 1.0, lo 0.9812, hi 1.0, unit 200 of 200, outcome CONSISTENT, as printed: 0 to 7 days 200 200 0 0 100.0 98.1 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 485 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 485 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9968, lo 0.9823, hi 0.9994, unit 315 of 316, outcome CONSISTENT, as printed: Without that copy 315 of 316 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 192 of 192 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 509, lo None, hi None, unit of 525, outcome COUNT, as printed: 509 of 525 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-13 11:27 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-13T16:19:23Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-13T16:19:23Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-13T16:19:23Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9713, lo 0.9523, hi 0.9828, unit 473 of 487, outcome BELOW, as printed: all leads 487 473 8 6 97.1 95.2 to 98.3 below 230
row-record neo.cell.lead0_7: value 1.0, lo 0.9813, hi 1.0, unit 202 of 202, outcome CONSISTENT, as printed: 0 to 7 days 202 202 0 0 100.0 98.1 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 487 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 487 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9969, lo 0.9824, hi 0.9994, unit 317 of 318, outcome CONSISTENT, as printed: Without that copy 317 of 318 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 194 of 194 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 511, lo None, hi None, unit of 527, outcome COUNT, as printed: 511 of 527 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-13 20:27 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-14T01:17:56Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-14T01:17:56Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-14T01:17:56Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9713, lo 0.9524, hi 0.9828, unit 474 of 488, outcome BELOW, as printed: all leads 488 474 8 6 97.1 95.2 to 98.3 below 229
row-record neo.cell.lead0_7: value 1.0, lo 0.9814, hi 1.0, unit 203 of 203, outcome CONSISTENT, as printed: 0 to 7 days 203 203 0 0 100.0 98.1 to 100.0 consistent 53
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 488 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 488 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9969, lo 0.9825, hi 0.9994, unit 318 of 319, outcome CONSISTENT, as printed: Without that copy 318 of 319 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 195 of 195 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 512, lo None, hi None, unit of 528, outcome COUNT, as printed: 512 of 528 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-14 03:57 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-14T07:40:48Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-14T07:40:48Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-14T07:40:48Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9713, lo 0.9524, hi 0.9828, unit 474 of 488, outcome BELOW, as printed: all leads 488 474 8 6 97.1 95.2 to 98.3 below 230
row-record neo.cell.lead0_7: value 1.0, lo 0.9814, hi 1.0, unit 203 of 203, outcome CONSISTENT, as printed: 0 to 7 days 203 203 0 0 100.0 98.1 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 488 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 488 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9969, lo 0.9825, hi 0.9994, unit 318 of 319, outcome CONSISTENT, as printed: Without that copy 318 of 319 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 195 of 195 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 512, lo None, hi None, unit of 528, outcome COUNT, as printed: 512 of 528 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-14 09:40 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-14T14:27:04Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-14T14:27:04Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-14T14:27:04Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9713, lo 0.9524, hi 0.9828, unit 474 of 488, outcome BELOW, as printed: all leads 488 474 8 6 97.1 95.2 to 98.3 below 231
row-record neo.cell.lead0_7: value 1.0, lo 0.9814, hi 1.0, unit 203 of 203, outcome CONSISTENT, as printed: 0 to 7 days 203 203 0 0 100.0 98.1 to 100.0 consistent 55
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 488 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 488 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9969, lo 0.9825, hi 0.9994, unit 318 of 319, outcome CONSISTENT, as printed: Without that copy 318 of 319 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 195 of 195 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 513, lo None, hi None, unit of 529, outcome COUNT, as printed: 513 of 529 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-14 13:44 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-14T18:37:56Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-14T18:37:56Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-14T18:37:56Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9714, lo 0.9525, hi 0.9829, unit 475 of 489, outcome BELOW, as printed: all leads 489 475 8 6 97.1 95.2 to 98.3 below 231
row-record neo.cell.lead0_7: value 1.0, lo 0.9815, hi 1.0, unit 204 of 204, outcome CONSISTENT, as printed: 0 to 7 days 204 204 0 0 100.0 98.2 to 100.0 consistent 55
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 489 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 489 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9969, lo 0.9825, hi 0.9994, unit 319 of 320, outcome CONSISTENT, as printed: Without that copy 319 of 320 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 196 of 196 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 514, lo None, hi None, unit of 530, outcome COUNT, as printed: 514 of 530 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-15 00:02 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-15T03:56:33Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-15T03:56:33Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-15T03:56:33Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9715, lo 0.9527, hi 0.9829, unit 477 of 491, outcome BELOW, as printed: all leads 491 477 8 6 97.2 95.3 to 98.3 below 230
row-record neo.cell.lead0_7: value 1.0, lo 0.9817, hi 1.0, unit 206 of 206, outcome CONSISTENT, as printed: 0 to 7 days 206 206 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9247, lo 0.8776, hi 0.9546, unit 172 of 186, outcome BELOW, as printed: more than 30 days 186 172 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 491 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 491 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9969, lo 0.9826, hi 0.9995, unit 321 of 322, outcome CONSISTENT, as printed: Without that copy 321 of 322 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 198 of 198 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 516, lo None, hi None, unit of 532, outcome COUNT, as printed: 516 of 532 are inside, which reads the same.
row-record neo.more.other30: value 24, lo None, hi None, unit of 25, outcome COUNT, as printed: From other copies more than 30 days ahead: 25 scored, 24 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-15 21:16 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-16T01:07:36Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-16T01:07:36Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-16T01:07:36Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9716, lo 0.9529, hi 0.983, unit 479 of 493, outcome BELOW, as printed: all leads 493 479 8 6 97.2 95.3 to 98.3 below 229
row-record neo.cell.lead0_7: value 1.0, lo 0.9818, hi 1.0, unit 207 of 207, outcome CONSISTENT, as printed: 0 to 7 days 207 207 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 166
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 493 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 493 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9969, lo 0.9827, hi 0.9995, unit 323 of 324, outcome CONSISTENT, as printed: Without that copy 323 of 324 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 199 of 199 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 518, lo None, hi None, unit of 534, outcome COUNT, as printed: 518 of 534 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-16 08:03 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-16T11:57:34Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-16T11:57:34Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-16T11:57:34Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9717, lo 0.953, hi 0.983, unit 480 of 494, outcome BELOW, as printed: all leads 494 480 8 6 97.2 95.3 to 98.3 below 229
row-record neo.cell.lead0_7: value 1.0, lo 0.9819, hi 1.0, unit 208 of 208, outcome CONSISTENT, as printed: 0 to 7 days 208 208 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 166
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 494 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 494 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9969, lo 0.9828, hi 0.9995, unit 324 of 325, outcome CONSISTENT, as printed: Without that copy 324 of 325 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 200 of 200 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 519, lo None, hi None, unit of 535, outcome COUNT, as printed: 519 of 535 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-16 15:25 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-16T19:15:42Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-16T19:15:42Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-16T19:15:42Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9717, lo 0.9531, hi 0.9831, unit 481 of 495, outcome BELOW, as printed: all leads 495 481 8 6 97.2 95.3 to 98.3 below 229
row-record neo.cell.lead0_7: value 1.0, lo 0.982, hi 1.0, unit 209 of 209, outcome CONSISTENT, as printed: 0 to 7 days 209 209 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 166
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 495 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 495 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9969, lo 0.9828, hi 0.9995, unit 325 of 326, outcome CONSISTENT, as printed: Without that copy 325 of 326 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 201 of 201 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 520, lo None, hi None, unit of 536, outcome COUNT, as printed: 520 of 536 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-17 08:00 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-17T11:38:05Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-17T11:38:05Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-17T11:38:05Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9718, lo 0.9532, hi 0.9831, unit 482 of 496, outcome BELOW, as printed: all leads 496 482 8 6 97.2 95.3 to 98.3 below 231
row-record neo.cell.lead0_7: value 1.0, lo 0.982, hi 1.0, unit 210 of 210, outcome CONSISTENT, as printed: 0 to 7 days 210 210 0 0 100.0 98.2 to 100.0 consistent 55
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 496 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 496 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9969, lo 0.9829, hi 0.9995, unit 326 of 327, outcome CONSISTENT, as printed: Without that copy 326 of 327 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 202 of 202 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 521, lo None, hi None, unit of 537, outcome COUNT, as printed: 521 of 537 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-17 11:34 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-17T14:16:08Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-17T14:16:08Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-17T14:16:08Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9719, lo 0.9535, hi 0.9832, unit 485 of 499, outcome BELOW, as printed: all leads 499 485 8 6 97.2 95.3 to 98.3 below 229
row-record neo.cell.lead0_7: value 1.0, lo 0.9823, hi 1.0, unit 213 of 213, outcome CONSISTENT, as printed: 0 to 7 days 213 213 0 0 100.0 98.2 to 100.0 consistent 53
row-record neo.cell.lead8_30: value 1.0, lo 0.963, hi 1.0, unit 100 of 100, outcome CANNOT_TELL, as printed: 8 to 30 days 100 100 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 499 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 499 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.983, hi 0.9995, unit 329 of 330, outcome CONSISTENT, as printed: Without that copy 329 of 330 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 205 of 205 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 523, lo None, hi None, unit of 539, outcome COUNT, as printed: 523 of 539 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-17 15:03 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-17T16:34:20Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-17T16:34:20Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-17T16:34:20Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.972, lo 0.9536, hi 0.9832, unit 486 of 500, outcome BELOW, as printed: all leads 500 486 8 6 97.2 95.4 to 98.3 below 229
row-record neo.cell.lead0_7: value 1.0, lo 0.9823, hi 1.0, unit 213 of 213, outcome CONSISTENT, as printed: 0 to 7 days 213 213 0 0 100.0 98.2 to 100.0 consistent 53
row-record neo.cell.lead8_30: value 1.0, lo 0.9634, hi 1.0, unit 101 of 101, outcome CANNOT_TELL, as printed: 8 to 30 days 101 101 0 0 100.0 96.3 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 500 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 500 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9831, hi 0.9995, unit 330 of 331, outcome CONSISTENT, as printed: Without that copy 330 of 331 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 205 of 205 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 524, lo None, hi None, unit of 540, outcome COUNT, as printed: 524 of 540 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-18 03:02 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-18T06:56:50Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-18T06:56:50Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-18T06:56:50Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9721, lo 0.9536, hi 0.9833, unit 487 of 501, outcome BELOW, as printed: all leads 501 487 8 6 97.2 95.4 to 98.3 below 229
row-record neo.cell.lead0_7: value 1.0, lo 0.9823, hi 1.0, unit 213 of 213, outcome CONSISTENT, as printed: 0 to 7 days 213 213 0 0 100.0 98.2 to 100.0 consistent 53
row-record neo.cell.lead8_30: value 1.0, lo 0.9637, hi 1.0, unit 102 of 102, outcome CANNOT_TELL, as printed: 8 to 30 days 102 102 0 0 100.0 96.4 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 501 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 501 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9831, hi 0.9995, unit 331 of 332, outcome CONSISTENT, as printed: Without that copy 331 of 332 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 205 of 205 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 527, lo None, hi None, unit of 543, outcome COUNT, as printed: 527 of 543 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-18 11:24 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-18T15:53:53Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-18T15:53:53Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-18T15:53:53Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9721, lo 0.9536, hi 0.9833, unit 487 of 501, outcome BELOW, as printed: all leads 501 487 8 6 97.2 95.4 to 98.3 below 230
row-record neo.cell.lead0_7: value 1.0, lo 0.9823, hi 1.0, unit 213 of 213, outcome CONSISTENT, as printed: 0 to 7 days 213 213 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.9637, hi 1.0, unit 102 of 102, outcome CANNOT_TELL, as printed: 8 to 30 days 102 102 0 0 100.0 96.4 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 167
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 501 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 501 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9831, hi 0.9995, unit 331 of 332, outcome CONSISTENT, as printed: Without that copy 331 of 332 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 205 of 205 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 527, lo None, hi None, unit of 543, outcome COUNT, as printed: 527 of 543 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-18 16:24 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-18T20:22:51Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-18T20:22:51Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-18T20:22:51Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9721, lo 0.9537, hi 0.9833, unit 488 of 502, outcome BELOW, as printed: all leads 502 488 8 6 97.2 95.4 to 98.3 below 231
row-record neo.cell.lead0_7: value 1.0, lo 0.9824, hi 1.0, unit 214 of 214, outcome CONSISTENT, as printed: 0 to 7 days 214 214 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.9637, hi 1.0, unit 102 of 102, outcome CANNOT_TELL, as printed: 8 to 30 days 102 102 0 0 100.0 96.4 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 502 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 502 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9832, hi 0.9995, unit 332 of 333, outcome CONSISTENT, as printed: Without that copy 332 of 333 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 206 of 206 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 528, lo None, hi None, unit of 544, outcome COUNT, as printed: 528 of 544 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-18 23:11 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-19T03:06:43Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-19T03:06:43Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-19T03:06:43Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9721, lo 0.9537, hi 0.9833, unit 488 of 502, outcome BELOW, as printed: all leads 502 488 8 6 97.2 95.4 to 98.3 below 232
row-record neo.cell.lead0_7: value 1.0, lo 0.9824, hi 1.0, unit 214 of 214, outcome CONSISTENT, as printed: 0 to 7 days 214 214 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.9637, hi 1.0, unit 102 of 102, outcome CANNOT_TELL, as printed: 8 to 30 days 102 102 0 0 100.0 96.4 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 502 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 502 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9832, hi 0.9995, unit 332 of 333, outcome CONSISTENT, as printed: Without that copy 332 of 333 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 206 of 206 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 528, lo None, hi None, unit of 544, outcome COUNT, as printed: 528 of 544 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-19 05:39 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-19T09:33:01Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-19T09:33:01Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-19T09:33:01Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9721, lo 0.9537, hi 0.9833, unit 488 of 502, outcome BELOW, as printed: all leads 502 488 8 6 97.2 95.4 to 98.3 below 233
row-record neo.cell.lead0_7: value 1.0, lo 0.9824, hi 1.0, unit 214 of 214, outcome CONSISTENT, as printed: 0 to 7 days 214 214 0 0 100.0 98.2 to 100.0 consistent 55
row-record neo.cell.lead8_30: value 1.0, lo 0.9637, hi 1.0, unit 102 of 102, outcome CANNOT_TELL, as printed: 8 to 30 days 102 102 0 0 100.0 96.4 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 502 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 502 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9832, hi 0.9995, unit 332 of 333, outcome CONSISTENT, as printed: Without that copy 332 of 333 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 206 of 206 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 528, lo None, hi None, unit of 544, outcome COUNT, as printed: 528 of 544 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-19 08:56 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-19T11:45:24Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-19T11:45:24Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-19T11:45:24Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9722, lo 0.9538, hi 0.9833, unit 489 of 503, outcome BELOW, as printed: all leads 503 489 8 6 97.2 95.4 to 98.3 below 233
row-record neo.cell.lead0_7: value 1.0, lo 0.9824, hi 1.0, unit 214 of 214, outcome CONSISTENT, as printed: 0 to 7 days 214 214 0 0 100.0 98.2 to 100.0 consistent 55
row-record neo.cell.lead8_30: value 1.0, lo 0.964, hi 1.0, unit 103 of 103, outcome CANNOT_TELL, as printed: 8 to 30 days 103 103 0 0 100.0 96.4 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 503 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 503 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9832, hi 0.9995, unit 333 of 334, outcome CONSISTENT, as printed: Without that copy 333 of 334 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 206 of 206 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 529, lo None, hi None, unit of 545, outcome COUNT, as printed: 529 of 545 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-19 12:15 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-19T16:12:08Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-19T16:12:08Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-19T16:12:08Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9722, lo 0.9539, hi 0.9834, unit 490 of 504, outcome BELOW, as printed: all leads 504 490 8 6 97.2 95.4 to 98.3 below 232
row-record neo.cell.lead0_7: value 1.0, lo 0.9824, hi 1.0, unit 215 of 215, outcome CONSISTENT, as printed: 0 to 7 days 215 215 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.964, hi 1.0, unit 103 of 103, outcome CANNOT_TELL, as printed: 8 to 30 days 103 103 0 0 100.0 96.4 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 504 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 504 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9833, hi 0.9995, unit 334 of 335, outcome CONSISTENT, as printed: Without that copy 334 of 335 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 207 of 207 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 530, lo None, hi None, unit of 546, outcome COUNT, as printed: 530 of 546 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-19 19:17 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-19T23:05:44Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-19T23:05:44Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-19T23:05:44Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9723, lo 0.954, hi 0.9834, unit 491 of 505, outcome BELOW, as printed: all leads 505 491 8 6 97.2 95.4 to 98.3 below 232
row-record neo.cell.lead0_7: value 1.0, lo 0.9824, hi 1.0, unit 215 of 215, outcome CONSISTENT, as printed: 0 to 7 days 215 215 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.9644, hi 1.0, unit 104 of 104, outcome CANNOT_TELL, as printed: 8 to 30 days 104 104 0 0 100.0 96.4 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 505 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 505 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9833, hi 0.9995, unit 335 of 336, outcome CONSISTENT, as printed: Without that copy 335 of 336 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 207 of 207 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 531, lo None, hi None, unit of 547, outcome COUNT, as printed: 531 of 547 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-19 22:41 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-20T01:25:30Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-20T01:25:30Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-20T01:25:30Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9723, lo 0.954, hi 0.9834, unit 491 of 505, outcome BELOW, as printed: all leads 505 491 8 6 97.2 95.4 to 98.3 below 232
row-record neo.cell.lead0_7: value 1.0, lo 0.9824, hi 1.0, unit 215 of 215, outcome CONSISTENT, as printed: 0 to 7 days 215 215 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.9644, hi 1.0, unit 104 of 104, outcome CANNOT_TELL, as printed: 8 to 30 days 104 104 0 0 100.0 96.4 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 505 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 505 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9833, hi 0.9995, unit 335 of 336, outcome CONSISTENT, as printed: Without that copy 335 of 336 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 207 of 207 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 532, lo None, hi None, unit of 548, outcome COUNT, as printed: 532 of 548 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-20 09:01 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-20T12:53:49Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-20T12:53:49Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-20T12:53:49Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9723, lo 0.9541, hi 0.9834, unit 492 of 506, outcome BELOW, as printed: all leads 506 492 8 6 97.2 95.4 to 98.3 below 232
row-record neo.cell.lead0_7: value 1.0, lo 0.9824, hi 1.0, unit 215 of 215, outcome CONSISTENT, as printed: 0 to 7 days 215 215 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.9647, hi 1.0, unit 105 of 105, outcome CANNOT_TELL, as printed: 8 to 30 days 105 105 0 0 100.0 96.5 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 506 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 506 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9834, hi 0.9995, unit 336 of 337, outcome CONSISTENT, as printed: Without that copy 336 of 337 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 207 of 207 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 533, lo None, hi None, unit of 549, outcome COUNT, as printed: 533 of 549 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-21 05:18 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-21T09:13:57Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-21T09:13:57Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-21T09:13:57Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9724, lo 0.9542, hi 0.9835, unit 493 of 507, outcome BELOW, as printed: all leads 507 493 8 6 97.2 95.4 to 98.4 below 232
row-record neo.cell.lead0_7: value 1.0, lo 0.9824, hi 1.0, unit 215 of 215, outcome CONSISTENT, as printed: 0 to 7 days 215 215 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.965, hi 1.0, unit 106 of 106, outcome CANNOT_TELL, as printed: 8 to 30 days 106 106 0 0 100.0 96.5 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 507 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 507 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.997, lo 0.9834, hi 0.9995, unit 337 of 338, outcome CONSISTENT, as printed: Without that copy 337 of 338 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 207 of 207 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 534, lo None, hi None, unit of 550, outcome COUNT, as printed: 534 of 550 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-21 15:47 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-21T20:38:08Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-21T20:38:08Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-21T20:38:08Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9724, lo 0.9543, hi 0.9835, unit 494 of 508, outcome BELOW, as printed: all leads 508 494 8 6 97.2 95.4 to 98.4 below 232
row-record neo.cell.lead0_7: value 1.0, lo 0.9825, hi 1.0, unit 216 of 216, outcome CONSISTENT, as printed: 0 to 7 days 216 216 0 0 100.0 98.2 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.965, hi 1.0, unit 106 of 106, outcome CANNOT_TELL, as printed: 8 to 30 days 106 106 0 0 100.0 96.5 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 508 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 508 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9835, hi 0.9995, unit 338 of 339, outcome CONSISTENT, as printed: Without that copy 338 of 339 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 208 of 208 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 535, lo None, hi None, unit of 551, outcome COUNT, as printed: 535 of 551 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-21 17:56 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-21T22:47:58Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-21T22:47:58Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-21T22:47:58Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9725, lo 0.9545, hi 0.9836, unit 496 of 510, outcome BELOW, as printed: all leads 510 496 8 6 97.2 95.5 to 98.4 below 232
row-record neo.cell.lead0_7: value 1.0, lo 0.9826, hi 1.0, unit 217 of 217, outcome CONSISTENT, as printed: 0 to 7 days 217 217 0 0 100.0 98.3 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.9653, hi 1.0, unit 107 of 107, outcome CANNOT_TELL, as printed: 8 to 30 days 107 107 0 0 100.0 96.5 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 510 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 510 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9836, hi 0.9995, unit 340 of 341, outcome CONSISTENT, as printed: Without that copy 340 of 341 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 209 of 209 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 537, lo None, hi None, unit of 553, outcome COUNT, as printed: 537 of 553 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-21 20:21 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-22T01:01:43Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-22T01:01:43Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-22T01:01:43Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9726, lo 0.9545, hi 0.9836, unit 497 of 511, outcome BELOW, as printed: all leads 511 497 8 6 97.3 95.5 to 98.4 below 232
row-record neo.cell.lead0_7: value 1.0, lo 0.9826, hi 1.0, unit 217 of 217, outcome CONSISTENT, as printed: 0 to 7 days 217 217 0 0 100.0 98.3 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.9657, hi 1.0, unit 108 of 108, outcome CANNOT_TELL, as printed: 8 to 30 days 108 108 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 511 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 511 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9836, hi 0.9995, unit 341 of 342, outcome CONSISTENT, as printed: Without that copy 341 of 342 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 209 of 209 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 538, lo None, hi None, unit of 554, outcome COUNT, as printed: 538 of 554 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-22 01:40 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-22T05:42:40Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-22T05:42:40Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-22T05:42:40Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9727, lo 0.9546, hi 0.9836, unit 498 of 512, outcome BELOW, as printed: all leads 512 498 8 6 97.3 95.5 to 98.4 below 232
row-record neo.cell.lead0_7: value 1.0, lo 0.9827, hi 1.0, unit 218 of 218, outcome CONSISTENT, as printed: 0 to 7 days 218 218 0 0 100.0 98.3 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.9657, hi 1.0, unit 108 of 108, outcome CANNOT_TELL, as printed: 8 to 30 days 108 108 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 512 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 512 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9837, hi 0.9995, unit 342 of 343, outcome CONSISTENT, as printed: Without that copy 342 of 343 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 210 of 210 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 539, lo None, hi None, unit of 555, outcome COUNT, as printed: 539 of 555 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-22 21:43 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-23T02:08:28Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-23T02:08:28Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-23T02:08:28Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9727, lo 0.9547, hi 0.9837, unit 499 of 513, outcome BELOW, as printed: all leads 513 499 8 6 97.3 95.5 to 98.4 below 232
row-record neo.cell.lead0_7: value 1.0, lo 0.9828, hi 1.0, unit 219 of 219, outcome CONSISTENT, as printed: 0 to 7 days 219 219 0 0 100.0 98.3 to 100.0 consistent 54
row-record neo.cell.lead8_30: value 1.0, lo 0.9657, hi 1.0, unit 108 of 108, outcome CANNOT_TELL, as printed: 8 to 30 days 108 108 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 513 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 513 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9837, hi 0.9995, unit 343 of 344, outcome CONSISTENT, as printed: Without that copy 343 of 344 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 211 of 211 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 540, lo None, hi None, unit of 556, outcome COUNT, as printed: 540 of 556 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-23 05:24 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-23T08:54:21Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-23T08:54:21Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-23T08:54:21Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9727, lo 0.9547, hi 0.9837, unit 499 of 513, outcome BELOW, as printed: all leads 513 499 8 6 97.3 95.5 to 98.4 below 233
row-record neo.cell.lead0_7: value 1.0, lo 0.9828, hi 1.0, unit 219 of 219, outcome CONSISTENT, as printed: 0 to 7 days 219 219 0 0 100.0 98.3 to 100.0 consistent 55
row-record neo.cell.lead8_30: value 1.0, lo 0.9657, hi 1.0, unit 108 of 108, outcome CANNOT_TELL, as printed: 8 to 30 days 108 108 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 9
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 513 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 513 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9837, hi 0.9995, unit 343 of 344, outcome CONSISTENT, as printed: Without that copy 343 of 344 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 211 of 211 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 540, lo None, hi None, unit of 556, outcome COUNT, as printed: 540 of 556 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-23 06:29 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-23T11:06:29Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-23T11:06:29Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-23T11:06:29Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9727, lo 0.9547, hi 0.9837, unit 499 of 513, outcome BELOW, as printed: all leads 513 499 8 6 97.3 95.5 to 98.4 below 234
row-record neo.cell.lead0_7: value 1.0, lo 0.9828, hi 1.0, unit 219 of 219, outcome CONSISTENT, as printed: 0 to 7 days 219 219 0 0 100.0 98.3 to 100.0 consistent 55
row-record neo.cell.lead8_30: value 1.0, lo 0.9657, hi 1.0, unit 108 of 108, outcome CANNOT_TELL, as printed: 8 to 30 days 108 108 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 10
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 513 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 513 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9837, hi 0.9995, unit 343 of 344, outcome CONSISTENT, as printed: Without that copy 343 of 344 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 211 of 211 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 541, lo None, hi None, unit of 557, outcome COUNT, as printed: 541 of 557 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-23 15:14 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-23T19:51:55Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-23T19:51:55Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-23T19:51:55Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9728, lo 0.9548, hi 0.9837, unit 500 of 514, outcome BELOW, as printed: all leads 514 500 8 6 97.3 95.5 to 98.4 below 234
row-record neo.cell.lead0_7: value 1.0, lo 0.9828, hi 1.0, unit 220 of 220, outcome CONSISTENT, as printed: 0 to 7 days 220 220 0 0 100.0 98.3 to 100.0 consistent 55
row-record neo.cell.lead8_30: value 1.0, lo 0.9657, hi 1.0, unit 108 of 108, outcome CANNOT_TELL, as printed: 8 to 30 days 108 108 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 10
row-record neo.cell.lead30: value 0.9251, lo 0.8783, hi 0.9549, unit 173 of 187, outcome BELOW, as printed: more than 30 days 187 173 8 6 92.5 87.8 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 169, lo None, hi None, unit of 514 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 169 of the 514 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9838, hi 0.9995, unit 344 of 345, outcome CONSISTENT, as printed: Without that copy 344 of 345 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 212 of 212 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 542, lo None, hi None, unit of 558, outcome COUNT, as printed: 542 of 558 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 80, lo None, hi None, unit of 91, outcome COUNT, as printed: All 91 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 80 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-24 11:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-24T15:52:16Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-24T15:52:16Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-24T15:52:16Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9728, lo 0.9549, hi 0.9837, unit 501 of 515, outcome BELOW, as printed: all leads 515 501 8 6 97.3 95.5 to 98.4 below 233
row-record neo.cell.lead0_7: value 1.0, lo 0.9828, hi 1.0, unit 220 of 220, outcome CONSISTENT, as printed: 0 to 7 days 220 220 0 0 100.0 98.3 to 100.0 consistent 55
row-record neo.cell.lead8_30: value 1.0, lo 0.9657, hi 1.0, unit 108 of 108, outcome CANNOT_TELL, as printed: 8 to 30 days 108 108 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 10
row-record neo.cell.lead30: value 0.9255, lo 0.8789, hi 0.9551, unit 174 of 188, outcome BELOW, as printed: more than 30 days 188 174 8 6 92.5 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 170, lo None, hi None, unit of 515 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 170 of the 515 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9838, hi 0.9995, unit 344 of 345, outcome CONSISTENT, as printed: Without that copy 344 of 345 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 212 of 212 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 543, lo None, hi None, unit of 559, outcome COUNT, as printed: 543 of 559 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 81, lo None, hi None, unit of 92, outcome COUNT, as printed: All 92 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 81 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-25 18:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-25T21:52:43Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-25T21:52:43Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-25T21:52:43Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9729, lo 0.955, hi 0.9838, unit 502 of 516, outcome BELOW, as printed: all leads 516 502 8 6 97.3 95.5 to 98.4 below 234
row-record neo.cell.lead0_7: value 1.0, lo 0.9828, hi 1.0, unit 220 of 220, outcome CONSISTENT, as printed: 0 to 7 days 220 220 0 0 100.0 98.3 to 100.0 consistent 55
row-record neo.cell.lead8_30: value 1.0, lo 0.966, hi 1.0, unit 109 of 109, outcome CANNOT_TELL, as printed: 8 to 30 days 109 109 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9255, lo 0.8789, hi 0.9551, unit 174 of 188, outcome BELOW, as printed: more than 30 days 188 174 8 6 92.5 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 170, lo None, hi None, unit of 516 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 170 of the 516 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9838, hi 0.9995, unit 345 of 346, outcome CONSISTENT, as printed: Without that copy 345 of 346 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 212 of 212 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 545, lo None, hi None, unit of 561, outcome COUNT, as printed: 545 of 561 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 81, lo None, hi None, unit of 92, outcome COUNT, as printed: All 92 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 81 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-26 05:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-26T09:52:09Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-26T09:52:09Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-26T09:52:09Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9729, lo 0.9551, hi 0.9838, unit 503 of 517, outcome BELOW, as printed: all leads 517 503 8 6 97.3 95.5 to 98.4 below 234
row-record neo.cell.lead0_7: value 1.0, lo 0.9828, hi 1.0, unit 220 of 220, outcome CONSISTENT, as printed: 0 to 7 days 220 220 0 0 100.0 98.3 to 100.0 consistent 55
row-record neo.cell.lead8_30: value 1.0, lo 0.9663, hi 1.0, unit 110 of 110, outcome CANNOT_TELL, as printed: 8 to 30 days 110 110 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9255, lo 0.8789, hi 0.9551, unit 174 of 188, outcome BELOW, as printed: more than 30 days 188 174 8 6 92.5 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 170, lo None, hi None, unit of 517 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 170 of the 517 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9839, hi 0.9995, unit 346 of 347, outcome CONSISTENT, as printed: Without that copy 346 of 347 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 212 of 212 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 546, lo None, hi None, unit of 562, outcome COUNT, as printed: 546 of 562 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 81, lo None, hi None, unit of 92, outcome COUNT, as printed: All 92 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 81 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-26 19:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-26T23:51:47Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-26T23:51:47Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-26T23:51:47Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9729, lo 0.9551, hi 0.9838, unit 503 of 517, outcome BELOW, as printed: all leads 517 503 8 6 97.3 95.5 to 98.4 below 235
row-record neo.cell.lead0_7: value 1.0, lo 0.9828, hi 1.0, unit 220 of 220, outcome CONSISTENT, as printed: 0 to 7 days 220 220 0 0 100.0 98.3 to 100.0 consistent 56
row-record neo.cell.lead8_30: value 1.0, lo 0.9663, hi 1.0, unit 110 of 110, outcome CANNOT_TELL, as printed: 8 to 30 days 110 110 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9255, lo 0.8789, hi 0.9551, unit 174 of 188, outcome BELOW, as printed: more than 30 days 188 174 8 6 92.5 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 170, lo None, hi None, unit of 517 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 170 of the 517 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9839, hi 0.9995, unit 346 of 347, outcome CONSISTENT, as printed: Without that copy 346 of 347 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 212 of 212 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 546, lo None, hi None, unit of 562, outcome COUNT, as printed: 546 of 562 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 81, lo None, hi None, unit of 92, outcome COUNT, as printed: All 92 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 81 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-27 01:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-27T05:52:31Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-27T05:52:31Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-27T05:52:31Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9729, lo 0.9551, hi 0.9838, unit 503 of 517, outcome BELOW, as printed: all leads 517 503 8 6 97.3 95.5 to 98.4 below 236
row-record neo.cell.lead0_7: value 1.0, lo 0.9828, hi 1.0, unit 220 of 220, outcome CONSISTENT, as printed: 0 to 7 days 220 220 0 0 100.0 98.3 to 100.0 consistent 57
row-record neo.cell.lead8_30: value 1.0, lo 0.9663, hi 1.0, unit 110 of 110, outcome CANNOT_TELL, as printed: 8 to 30 days 110 110 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9255, lo 0.8789, hi 0.9551, unit 174 of 188, outcome BELOW, as printed: more than 30 days 188 174 8 6 92.5 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 170, lo None, hi None, unit of 517 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 170 of the 517 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9839, hi 0.9995, unit 346 of 347, outcome CONSISTENT, as printed: Without that copy 346 of 347 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 212 of 212 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 546, lo None, hi None, unit of 562, outcome COUNT, as printed: 546 of 562 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 81, lo None, hi None, unit of 92, outcome COUNT, as printed: All 92 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 81 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-28 08:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-28T11:52:03Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-28T11:52:03Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-28T11:52:03Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9729, lo 0.9551, hi 0.9838, unit 503 of 517, outcome BELOW, as printed: all leads 517 503 8 6 97.3 95.5 to 98.4 below 237
row-record neo.cell.lead0_7: value 1.0, lo 0.9828, hi 1.0, unit 220 of 220, outcome CONSISTENT, as printed: 0 to 7 days 220 220 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9663, hi 1.0, unit 110 of 110, outcome CANNOT_TELL, as printed: 8 to 30 days 110 110 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9255, lo 0.8789, hi 0.9551, unit 174 of 188, outcome BELOW, as printed: more than 30 days 188 174 8 6 92.5 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 170, lo None, hi None, unit of 517 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 170 of the 517 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9839, hi 0.9995, unit 346 of 347, outcome CONSISTENT, as printed: Without that copy 346 of 347 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 212 of 212 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 546, lo None, hi None, unit of 562, outcome COUNT, as printed: 546 of 562 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 81, lo None, hi None, unit of 92, outcome COUNT, as printed: All 92 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 81 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-28 21:18 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-29T01:52:37Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-29T01:52:37Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-29T01:52:37Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.973, lo 0.9551, hi 0.9838, unit 504 of 518, outcome BELOW, as printed: all leads 518 504 8 6 97.3 95.5 to 98.4 below 236
row-record neo.cell.lead0_7: value 1.0, lo 0.9829, hi 1.0, unit 221 of 221, outcome CONSISTENT, as printed: 0 to 7 days 221 221 0 0 100.0 98.3 to 100.0 consistent 57
row-record neo.cell.lead8_30: value 1.0, lo 0.9663, hi 1.0, unit 110 of 110, outcome CANNOT_TELL, as printed: 8 to 30 days 110 110 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9255, lo 0.8789, hi 0.9551, unit 174 of 188, outcome BELOW, as printed: more than 30 days 188 174 8 6 92.5 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 170, lo None, hi None, unit of 518 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 170 of the 518 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9839, hi 0.9995, unit 347 of 348, outcome CONSISTENT, as printed: Without that copy 347 of 348 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 213 of 213 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 547, lo None, hi None, unit of 563, outcome COUNT, as printed: 547 of 563 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 81, lo None, hi None, unit of 92, outcome COUNT, as printed: All 92 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 81 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-30 01:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-30T05:51:52Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-30T05:51:52Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-30T05:51:52Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.973, lo 0.9551, hi 0.9838, unit 504 of 518, outcome BELOW, as printed: all leads 518 504 8 6 97.3 95.5 to 98.4 below 237
row-record neo.cell.lead0_7: value 1.0, lo 0.9829, hi 1.0, unit 221 of 221, outcome CONSISTENT, as printed: 0 to 7 days 221 221 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9663, hi 1.0, unit 110 of 110, outcome CANNOT_TELL, as printed: 8 to 30 days 110 110 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9255, lo 0.8789, hi 0.9551, unit 174 of 188, outcome BELOW, as printed: more than 30 days 188 174 8 6 92.5 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 170, lo None, hi None, unit of 518 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 170 of the 518 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9839, hi 0.9995, unit 347 of 348, outcome CONSISTENT, as printed: Without that copy 347 of 348 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 213 of 213 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 547, lo None, hi None, unit of 563, outcome COUNT, as printed: 547 of 563 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 81, lo None, hi None, unit of 92, outcome COUNT, as printed: All 92 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 81 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-30 15:10 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-11-30T19:52:31Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-11-30T19:52:31Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-11-30T19:52:31Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.973, lo 0.9551, hi 0.9838, unit 504 of 518, outcome BELOW, as printed: all leads 518 504 8 6 97.3 95.5 to 98.4 below 238
row-record neo.cell.lead0_7: value 1.0, lo 0.9829, hi 1.0, unit 221 of 221, outcome CONSISTENT, as printed: 0 to 7 days 221 221 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9663, hi 1.0, unit 110 of 110, outcome CANNOT_TELL, as printed: 8 to 30 days 110 110 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9255, lo 0.8789, hi 0.9551, unit 174 of 188, outcome BELOW, as printed: more than 30 days 188 174 8 6 92.5 87.9 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 170, lo None, hi None, unit of 518 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 170 of the 518 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9839, hi 0.9995, unit 347 of 348, outcome CONSISTENT, as printed: Without that copy 347 of 348 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 213 of 213 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 547, lo None, hi None, unit of 563, outcome COUNT, as printed: 547 of 563 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 81, lo None, hi None, unit of 92, outcome COUNT, as printed: All 92 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 81 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-11-30 23:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-01T03:52:27Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-01T03:52:27Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-01T03:52:27Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.973, lo 0.9551, hi 0.9838, unit 504 of 518, outcome BELOW, as printed: all leads 518 504 8 6 97.3 95.5 to 98.4 below 238
row-record neo.cell.lead0_7: value 1.0, lo 0.9829, hi 1.0, unit 221 of 221, outcome CONSISTENT, as printed: 0 to 7 days 221 221 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9663, hi 1.0, unit 110 of 110, outcome CANNOT_TELL, as printed: 8 to 30 days 110 110 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9255, lo 0.8789, hi 0.9551, unit 174 of 188, outcome BELOW, as printed: more than 30 days 188 174 8 6 92.5 87.9 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 170, lo None, hi None, unit of 518 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 170 of the 518 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9839, hi 0.9995, unit 347 of 348, outcome CONSISTENT, as printed: Without that copy 347 of 348 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 213 of 213 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 548, lo None, hi None, unit of 564, outcome COUNT, as printed: 548 of 564 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 81, lo None, hi None, unit of 92, outcome COUNT, as printed: All 92 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 81 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-01 03:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-01T07:51:55Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-01T07:51:55Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-01T07:51:55Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.973, lo 0.9552, hi 0.9839, unit 505 of 519, outcome BELOW, as printed: all leads 519 505 8 6 97.3 95.5 to 98.4 below 237
row-record neo.cell.lead0_7: value 1.0, lo 0.9829, hi 1.0, unit 221 of 221, outcome CONSISTENT, as printed: 0 to 7 days 221 221 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9663, hi 1.0, unit 110 of 110, outcome CANNOT_TELL, as printed: 8 to 30 days 110 110 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 519 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 519 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.9839, hi 0.9995, unit 347 of 348, outcome CONSISTENT, as printed: Without that copy 347 of 348 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 213 of 213 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 549, lo None, hi None, unit of 565, outcome COUNT, as printed: 549 of 565 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-01 15:47 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-01T19:52:19Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-01T19:52:19Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-01T19:52:19Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9731, lo 0.9553, hi 0.9839, unit 506 of 520, outcome BELOW, as printed: all leads 520 506 8 6 97.3 95.5 to 98.4 below 237
row-record neo.cell.lead0_7: value 1.0, lo 0.983, hi 1.0, unit 222 of 222, outcome CONSISTENT, as printed: 0 to 7 days 222 222 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9663, hi 1.0, unit 110 of 110, outcome CANNOT_TELL, as printed: 8 to 30 days 110 110 0 0 100.0 96.6 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 520 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 520 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.984, hi 0.9995, unit 348 of 349, outcome CONSISTENT, as printed: Without that copy 348 of 349 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 214 of 214 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 550, lo None, hi None, unit of 566, outcome COUNT, as printed: 550 of 566 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-03 07:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-03T11:52:04Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-03T11:52:04Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-03T11:52:04Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9731, lo 0.9554, hi 0.9839, unit 507 of 521, outcome BELOW, as printed: all leads 521 507 8 6 97.3 95.5 to 98.4 below 237
row-record neo.cell.lead0_7: value 1.0, lo 0.983, hi 1.0, unit 222 of 222, outcome CONSISTENT, as printed: 0 to 7 days 222 222 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 521 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 521 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9971, lo 0.984, hi 0.9995, unit 349 of 350, outcome CONSISTENT, as printed: Without that copy 349 of 350 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 214 of 214 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 551, lo None, hi None, unit of 567, outcome COUNT, as printed: 551 of 567 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-03 14:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-03T17:52:45Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-03T17:52:45Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-03T17:52:45Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9732, lo 0.9555, hi 0.984, unit 508 of 522, outcome BELOW, as printed: all leads 522 508 8 6 97.3 95.5 to 98.4 below 237
row-record neo.cell.lead0_7: value 1.0, lo 0.9831, hi 1.0, unit 223 of 223, outcome CONSISTENT, as printed: 0 to 7 days 223 223 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 522 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 522 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.984, hi 0.9995, unit 350 of 351, outcome CONSISTENT, as printed: Without that copy 350 of 351 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 215 of 215 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 552, lo None, hi None, unit of 568, outcome COUNT, as printed: 552 of 568 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-03 20:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-03T23:52:30Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-03T23:52:30Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-03T23:52:30Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9732, lo 0.9556, hi 0.984, unit 509 of 523, outcome BELOW, as printed: all leads 523 509 8 6 97.3 95.6 to 98.4 below 237
row-record neo.cell.lead0_7: value 1.0, lo 0.9831, hi 1.0, unit 224 of 224, outcome CONSISTENT, as printed: 0 to 7 days 224 224 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 168
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 523 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 523 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9841, hi 0.9995, unit 351 of 352, outcome CONSISTENT, as printed: Without that copy 351 of 352 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 216 of 216 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 553, lo None, hi None, unit of 569, outcome COUNT, as printed: 553 of 569 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-04 00:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-04T03:51:59Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-04T03:51:59Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-04T03:51:59Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9732, lo 0.9556, hi 0.984, unit 509 of 523, outcome BELOW, as printed: all leads 523 509 8 6 97.3 95.6 to 98.4 below 238
row-record neo.cell.lead0_7: value 1.0, lo 0.9831, hi 1.0, unit 224 of 224, outcome CONSISTENT, as printed: 0 to 7 days 224 224 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 523 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 523 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9841, hi 0.9995, unit 351 of 352, outcome CONSISTENT, as printed: Without that copy 351 of 352 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 216 of 216 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 553, lo None, hi None, unit of 569, outcome COUNT, as printed: 553 of 569 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-04 03:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-04T07:52:28Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-04T07:52:28Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-04T07:52:28Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9733, lo 0.9557, hi 0.984, unit 510 of 524, outcome BELOW, as printed: all leads 524 510 8 6 97.3 95.6 to 98.4 below 238
row-record neo.cell.lead0_7: value 1.0, lo 0.9832, hi 1.0, unit 225 of 225, outcome CONSISTENT, as printed: 0 to 7 days 225 225 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 524 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 524 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9841, hi 0.9995, unit 352 of 353, outcome CONSISTENT, as printed: Without that copy 352 of 353 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 217 of 217 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 554, lo None, hi None, unit of 570, outcome COUNT, as printed: 554 of 570 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-04 07:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-04T11:51:57Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-04T11:51:57Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-04T11:51:57Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9733, lo 0.9557, hi 0.9841, unit 511 of 525, outcome BELOW, as printed: all leads 525 511 8 6 97.3 95.6 to 98.4 below 238
row-record neo.cell.lead0_7: value 1.0, lo 0.9833, hi 1.0, unit 226 of 226, outcome CONSISTENT, as printed: 0 to 7 days 226 226 0 0 100.0 98.3 to 100.0 consistent 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 525 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 525 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9842, hi 0.9995, unit 353 of 354, outcome CONSISTENT, as printed: Without that copy 353 of 354 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 218 of 218 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 555, lo None, hi None, unit of 571, outcome COUNT, as printed: 555 of 571 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-04 20:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-04T23:52:25Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-04T23:52:25Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-04T23:52:25Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9734, lo 0.9558, hi 0.9841, unit 512 of 526, outcome BELOW, as printed: all leads 526 512 8 6 97.3 95.6 to 98.4 below 239
row-record neo.cell.lead0_7: value 1.0, lo 0.9834, hi 1.0, unit 227 of 227, outcome CONSISTENT, as printed: 0 to 7 days 227 227 0 0 100.0 98.3 to 100.0 consistent 59
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 526 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 526 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9842, hi 0.9995, unit 354 of 355, outcome CONSISTENT, as printed: Without that copy 354 of 355 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 219 of 219 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 556, lo None, hi None, unit of 572, outcome COUNT, as printed: 556 of 572 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-05 03:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-05T07:52:24Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-05T07:52:24Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-05T07:52:24Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9734, lo 0.9559, hi 0.9841, unit 513 of 527, outcome BELOW, as printed: all leads 527 513 8 6 97.3 95.6 to 98.4 below 239
row-record neo.cell.lead0_7: value 1.0, lo 0.9834, hi 1.0, unit 228 of 228, outcome CONSISTENT, as printed: 0 to 7 days 228 228 0 0 100.0 98.3 to 100.0 consistent 59
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 527 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 527 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9843, hi 0.9995, unit 355 of 356, outcome CONSISTENT, as printed: Without that copy 355 of 356 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 220 of 220 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 557, lo None, hi None, unit of 573, outcome COUNT, as printed: 557 of 573 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-05 10:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-05T13:52:07Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-05T13:52:07Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-05T13:52:07Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9734, lo 0.9559, hi 0.9841, unit 513 of 527, outcome BELOW, as printed: all leads 527 513 8 6 97.3 95.6 to 98.4 below 239
row-record neo.cell.lead0_7: value 1.0, lo 0.9834, hi 1.0, unit 228 of 228, outcome CONSISTENT, as printed: 0 to 7 days 228 228 0 0 100.0 98.3 to 100.0 consistent 59
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 527 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 527 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9843, hi 0.9995, unit 355 of 356, outcome CONSISTENT, as printed: Without that copy 355 of 356 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 220 of 220 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 558, lo None, hi None, unit of 574, outcome COUNT, as printed: 558 of 574 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-05 13:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-05T17:52:36Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-05T17:52:36Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-05T17:52:36Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9734, lo 0.9559, hi 0.9841, unit 513 of 527, outcome BELOW, as printed: all leads 527 513 8 6 97.3 95.6 to 98.4 below 240
row-record neo.cell.lead0_7: value 1.0, lo 0.9834, hi 1.0, unit 228 of 228, outcome CONSISTENT, as printed: 0 to 7 days 228 228 0 0 100.0 98.3 to 100.0 consistent 60
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 527 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 527 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9843, hi 0.9995, unit 355 of 356, outcome CONSISTENT, as printed: Without that copy 355 of 356 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 220 of 220 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 558, lo None, hi None, unit of 574, outcome COUNT, as printed: 558 of 574 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-06 10:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-06T13:52:02Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-06T13:52:02Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-06T13:52:02Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9735, lo 0.956, hi 0.9841, unit 514 of 528, outcome BELOW, as printed: all leads 528 514 8 6 97.4 95.6 to 98.4 below 240
row-record neo.cell.lead0_7: value 1.0, lo 0.9835, hi 1.0, unit 229 of 229, outcome CONSISTENT, as printed: 0 to 7 days 229 229 0 0 100.0 98.4 to 100.0 consistent 60
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 528 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 528 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9843, hi 0.9995, unit 356 of 357, outcome CONSISTENT, as printed: Without that copy 356 of 357 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 221 of 221 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 560, lo None, hi None, unit of 576, outcome COUNT, as printed: 560 of 576 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-06 13:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-06T17:52:31Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-06T17:52:31Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-06T17:52:31Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9735, lo 0.9561, hi 0.9842, unit 515 of 529, outcome BELOW, as printed: all leads 529 515 8 6 97.4 95.6 to 98.4 below 240
row-record neo.cell.lead0_7: value 1.0, lo 0.9836, hi 1.0, unit 230 of 230, outcome CONSISTENT, as printed: 0 to 7 days 230 230 0 0 100.0 98.4 to 100.0 consistent 60
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 169
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 529 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 529 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9843, hi 0.9995, unit 357 of 358, outcome CONSISTENT, as printed: Without that copy 357 of 358 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 222 of 222 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 561, lo None, hi None, unit of 577, outcome COUNT, as printed: 561 of 577 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-06 17:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-06T21:51:59Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-06T21:51:59Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-06T21:51:59Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9735, lo 0.9561, hi 0.9842, unit 515 of 529, outcome BELOW, as printed: all leads 529 515 8 6 97.4 95.6 to 98.4 below 241
row-record neo.cell.lead0_7: value 1.0, lo 0.9836, hi 1.0, unit 230 of 230, outcome CONSISTENT, as printed: 0 to 7 days 230 230 0 0 100.0 98.4 to 100.0 consistent 60
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 529 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 529 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9843, hi 0.9995, unit 357 of 358, outcome CONSISTENT, as printed: Without that copy 357 of 358 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 222 of 222 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 561, lo None, hi None, unit of 577, outcome COUNT, as printed: 561 of 577 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-07 01:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-07T05:51:59Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-07T05:51:59Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-07T05:51:59Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9736, lo 0.9562, hi 0.9842, unit 516 of 530, outcome BELOW, as printed: all leads 530 516 8 6 97.4 95.6 to 98.4 below 241
row-record neo.cell.lead0_7: value 1.0, lo 0.9836, hi 1.0, unit 231 of 231, outcome CONSISTENT, as printed: 0 to 7 days 231 231 0 0 100.0 98.4 to 100.0 consistent 60
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 530 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 530 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9844, hi 0.9995, unit 358 of 359, outcome CONSISTENT, as printed: Without that copy 358 of 359 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 223 of 223 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 562, lo None, hi None, unit of 578, outcome COUNT, as printed: 562 of 578 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-07 08:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-07T11:52:45Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-07T11:52:45Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-07T11:52:45Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9736, lo 0.9562, hi 0.9842, unit 517 of 531, outcome BELOW, as printed: all leads 531 517 8 6 97.4 95.6 to 98.4 below 241
row-record neo.cell.lead0_7: value 1.0, lo 0.9837, hi 1.0, unit 232 of 232, outcome CONSISTENT, as printed: 0 to 7 days 232 232 0 0 100.0 98.4 to 100.0 consistent 60
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 531 scored, 13 of 14 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 531 scored rows and 13 of the 14 rows outside the range.
row-record neo.dep.without: value 0.9972, lo 0.9844, hi 0.9995, unit 359 of 360, outcome CONSISTENT, as printed: Without that copy 359 of 360 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 224 of 224 and reads consistent.
row-record neo.more.narrow: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: 11 of the 14 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 563, lo None, hi None, unit of 579, outcome COUNT, as printed: 563 of 579 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 14, outcome COUNT, as printed: In 11 of these 14 rows the nominal distance moved by less than 2,000 km.

## 2026-12-07 13:08 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-07T17:52:24Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-07T17:52:24Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-07T17:52:24Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9718, lo 0.954, hi 0.9828, unit 517 of 532, outcome BELOW, as printed: all leads 532 517 8 7 97.2 95.4 to 98.3 below 240
row-record neo.cell.lead0_7: value 0.9957, lo 0.9761, hi 0.9992, unit 232 of 233, outcome CANNOT_TELL, as printed: 0 to 7 days 233 232 0 1 99.6 97.6 to 99.9 cannot tell (STRADDLES_EDGE) 59
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9259, lo 0.8795, hi 0.9554, unit 175 of 189, outcome BELOW, as printed: more than 30 days 189 175 8 6 92.6 87.9 to 95.5 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 171, lo None, hi None, unit of 532 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 171 of the 532 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9945, lo 0.98, hi 0.9985, unit 359 of 361, outcome CONSISTENT, as printed: Without that copy 359 of 361 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 224 of 225 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 562, lo None, hi None, unit of 579, outcome COUNT, as printed: 562 of 579 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 82, lo None, hi None, unit of 93, outcome COUNT, as printed: All 93 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 82 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-07 22:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-08T01:53:00Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-08T01:53:00Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-08T01:53:00Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9719, lo 0.9542, hi 0.9829, unit 519 of 534, outcome BELOW, as printed: all leads 534 519 8 7 97.2 95.4 to 98.3 below 240
row-record neo.cell.lead0_7: value 0.9957, lo 0.9762, hi 0.9992, unit 233 of 234, outcome CANNOT_TELL, as printed: 0 to 7 days 234 233 0 1 99.6 97.6 to 99.9 cannot tell (STRADDLES_EDGE) 59
row-record neo.cell.lead8_30: value 1.0, lo 0.9665, hi 1.0, unit 111 of 111, outcome CANNOT_TELL, as printed: 8 to 30 days 111 111 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9263, lo 0.8801, hi 0.9556, unit 176 of 190, outcome BELOW, as printed: more than 30 days 190 176 8 6 92.6 88.0 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 172, lo None, hi None, unit of 534 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 172 of the 534 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9945, lo 0.9801, hi 0.9985, unit 360 of 362, outcome CONSISTENT, as printed: Without that copy 360 of 362 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 225 of 226 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 564, lo None, hi None, unit of 581, outcome COUNT, as printed: 564 of 581 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 83, lo None, hi None, unit of 94, outcome COUNT, as printed: All 94 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 83 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-08 02:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-08T05:52:27Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-08T05:52:27Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-08T05:52:27Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.972, lo 0.9543, hi 0.9829, unit 520 of 535, outcome BELOW, as printed: all leads 535 520 8 7 97.2 95.4 to 98.3 below 240
row-record neo.cell.lead0_7: value 0.9957, lo 0.9762, hi 0.9992, unit 233 of 234, outcome CANNOT_TELL, as printed: 0 to 7 days 234 233 0 1 99.6 97.6 to 99.9 cannot tell (STRADDLES_EDGE) 59
row-record neo.cell.lead8_30: value 1.0, lo 0.9668, hi 1.0, unit 112 of 112, outcome CANNOT_TELL, as printed: 8 to 30 days 112 112 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9263, lo 0.8801, hi 0.9556, unit 176 of 190, outcome BELOW, as printed: more than 30 days 190 176 8 6 92.6 88.0 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 172, lo None, hi None, unit of 535 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 172 of the 535 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9945, lo 0.9801, hi 0.9985, unit 361 of 363, outcome CONSISTENT, as printed: Without that copy 361 of 363 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 225 of 226 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 565, lo None, hi None, unit of 582, outcome COUNT, as printed: 565 of 582 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 83, lo None, hi None, unit of 94, outcome COUNT, as printed: All 94 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 83 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-08 06:18 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-08T09:51:51Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-08T09:51:51Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-08T09:51:51Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9721, lo 0.9544, hi 0.983, unit 522 of 537, outcome BELOW, as printed: all leads 537 522 8 7 97.2 95.4 to 98.3 below 240
row-record neo.cell.lead0_7: value 0.9958, lo 0.9764, hi 0.9993, unit 235 of 236, outcome CANNOT_TELL, as printed: 0 to 7 days 236 235 0 1 99.6 97.6 to 99.9 cannot tell (STRADDLES_EDGE) 59
row-record neo.cell.lead8_30: value 1.0, lo 0.9668, hi 1.0, unit 112 of 112, outcome CANNOT_TELL, as printed: 8 to 30 days 112 112 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9263, lo 0.8801, hi 0.9556, unit 176 of 190, outcome BELOW, as printed: more than 30 days 190 176 8 6 92.6 88.0 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 172, lo None, hi None, unit of 537 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 172 of the 537 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9945, lo 0.9802, hi 0.9985, unit 363 of 365, outcome CONSISTENT, as printed: Without that copy 363 of 365 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 227 of 228 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 567, lo None, hi None, unit of 584, outcome COUNT, as printed: 567 of 584 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 83, lo None, hi None, unit of 94, outcome COUNT, as printed: All 94 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 83 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-08 10:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-08T13:52:34Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-08T13:52:34Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-08T13:52:34Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9721, lo 0.9545, hi 0.983, unit 523 of 538, outcome BELOW, as printed: all leads 538 523 8 7 97.2 95.5 to 98.3 below 239
row-record neo.cell.lead0_7: value 0.9958, lo 0.9765, hi 0.9993, unit 236 of 237, outcome CANNOT_TELL, as printed: 0 to 7 days 237 236 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9668, hi 1.0, unit 112 of 112, outcome CANNOT_TELL, as printed: 8 to 30 days 112 112 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9263, lo 0.8801, hi 0.9556, unit 176 of 190, outcome BELOW, as printed: more than 30 days 190 176 8 6 92.6 88.0 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 172, lo None, hi None, unit of 538 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 172 of the 538 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9945, lo 0.9803, hi 0.9985, unit 364 of 366, outcome CONSISTENT, as printed: Without that copy 364 of 366 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 228 of 229 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 567, lo None, hi None, unit of 584, outcome COUNT, as printed: 567 of 584 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 83, lo None, hi None, unit of 94, outcome COUNT, as printed: All 94 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 83 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-08 17:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-08T21:52:02Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-08T21:52:02Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-08T21:52:02Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9722, lo 0.9546, hi 0.9831, unit 524 of 539, outcome BELOW, as printed: all leads 539 524 8 7 97.2 95.5 to 98.3 below 239
row-record neo.cell.lead0_7: value 0.9958, lo 0.9765, hi 0.9993, unit 236 of 237, outcome CANNOT_TELL, as printed: 0 to 7 days 237 236 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9668, hi 1.0, unit 112 of 112, outcome CANNOT_TELL, as printed: 8 to 30 days 112 112 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9267, lo 0.8807, hi 0.9558, unit 177 of 191, outcome BELOW, as printed: more than 30 days 191 177 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 539 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 539 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9945, lo 0.9803, hi 0.9985, unit 364 of 366, outcome CONSISTENT, as printed: Without that copy 364 of 366 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 228 of 229 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 568, lo None, hi None, unit of 585, outcome COUNT, as printed: 568 of 585 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-08 22:54 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-09T03:52:07Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-09T03:52:07Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-09T03:52:07Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9722, lo 0.9547, hi 0.9831, unit 525 of 540, outcome BELOW, as printed: all leads 540 525 8 7 97.2 95.5 to 98.3 below 239
row-record neo.cell.lead0_7: value 0.9958, lo 0.9766, hi 0.9993, unit 237 of 238, outcome CANNOT_TELL, as printed: 0 to 7 days 238 237 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 58
row-record neo.cell.lead8_30: value 1.0, lo 0.9668, hi 1.0, unit 112 of 112, outcome CANNOT_TELL, as printed: 8 to 30 days 112 112 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9267, lo 0.8807, hi 0.9558, unit 177 of 191, outcome BELOW, as printed: more than 30 days 191 177 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 540 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 540 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9946, lo 0.9804, hi 0.9985, unit 365 of 367, outcome CONSISTENT, as printed: Without that copy 365 of 367 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 229 of 230 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 569, lo None, hi None, unit of 586, outcome COUNT, as printed: 569 of 586 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-09 07:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-09T11:52:16Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-09T11:52:16Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-09T11:52:16Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9723, lo 0.9548, hi 0.9832, unit 527 of 542, outcome BELOW, as printed: all leads 542 527 8 7 97.2 95.5 to 98.3 below 240
row-record neo.cell.lead0_7: value 0.9958, lo 0.9768, hi 0.9993, unit 239 of 240, outcome CANNOT_TELL, as printed: 0 to 7 days 240 239 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 59
row-record neo.cell.lead8_30: value 1.0, lo 0.9668, hi 1.0, unit 112 of 112, outcome CANNOT_TELL, as printed: 8 to 30 days 112 112 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9267, lo 0.8807, hi 0.9558, unit 177 of 191, outcome BELOW, as printed: more than 30 days 191 177 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 542 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 542 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9946, lo 0.9805, hi 0.9985, unit 367 of 369, outcome CONSISTENT, as printed: Without that copy 367 of 369 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 231 of 232 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 572, lo None, hi None, unit of 589, outcome COUNT, as printed: 572 of 589 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-09 17:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-09T21:52:34Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-09T21:52:34Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-09T21:52:34Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9723, lo 0.9548, hi 0.9832, unit 527 of 542, outcome BELOW, as printed: all leads 542 527 8 7 97.2 95.5 to 98.3 below 241
row-record neo.cell.lead0_7: value 0.9958, lo 0.9768, hi 0.9993, unit 239 of 240, outcome CANNOT_TELL, as printed: 0 to 7 days 240 239 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 1.0, lo 0.9668, hi 1.0, unit 112 of 112, outcome CANNOT_TELL, as printed: 8 to 30 days 112 112 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9267, lo 0.8807, hi 0.9558, unit 177 of 191, outcome BELOW, as printed: more than 30 days 191 177 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 542 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 542 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9946, lo 0.9805, hi 0.9985, unit 367 of 369, outcome CONSISTENT, as printed: Without that copy 367 of 369 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 231 of 232 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 572, lo None, hi None, unit of 589, outcome COUNT, as printed: 572 of 589 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-09 21:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-10T01:52:04Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-10T01:52:04Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-10T01:52:04Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9724, lo 0.955, hi 0.9832, unit 529 of 544, outcome BELOW, as printed: all leads 544 529 8 7 97.2 95.5 to 98.3 below 241
row-record neo.cell.lead0_7: value 0.9959, lo 0.977, hi 0.9993, unit 241 of 242, outcome CANNOT_TELL, as printed: 0 to 7 days 242 241 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 1.0, lo 0.9668, hi 1.0, unit 112 of 112, outcome CANNOT_TELL, as printed: 8 to 30 days 112 112 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9267, lo 0.8807, hi 0.9558, unit 177 of 191, outcome BELOW, as printed: more than 30 days 191 177 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 544 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 544 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9946, lo 0.9806, hi 0.9985, unit 369 of 371, outcome CONSISTENT, as printed: Without that copy 369 of 371 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 233 of 234 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 574, lo None, hi None, unit of 591, outcome COUNT, as printed: 574 of 591 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-10 00:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-10T03:52:19Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-10T03:52:19Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-10T03:52:19Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9725, lo 0.9551, hi 0.9833, unit 530 of 545, outcome BELOW, as printed: all leads 545 530 8 7 97.2 95.5 to 98.3 below 241
row-record neo.cell.lead0_7: value 0.9959, lo 0.977, hi 0.9993, unit 241 of 242, outcome CANNOT_TELL, as printed: 0 to 7 days 242 241 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 1.0, lo 0.9671, hi 1.0, unit 113 of 113, outcome CANNOT_TELL, as printed: 8 to 30 days 113 113 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9267, lo 0.8807, hi 0.9558, unit 177 of 191, outcome BELOW, as printed: more than 30 days 191 177 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 545 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 545 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9946, lo 0.9806, hi 0.9985, unit 370 of 372, outcome CONSISTENT, as printed: Without that copy 370 of 372 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 233 of 234 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 575, lo None, hi None, unit of 592, outcome COUNT, as printed: 575 of 592 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-10 17:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-10T21:52:36Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-10T21:52:36Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-10T21:52:36Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9725, lo 0.9552, hi 0.9833, unit 531 of 546, outcome BELOW, as printed: all leads 546 531 8 7 97.2 95.5 to 98.3 below 241
row-record neo.cell.lead0_7: value 0.9959, lo 0.977, hi 0.9993, unit 241 of 242, outcome CANNOT_TELL, as printed: 0 to 7 days 242 241 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 1.0, lo 0.9674, hi 1.0, unit 114 of 114, outcome CANNOT_TELL, as printed: 8 to 30 days 114 114 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9267, lo 0.8807, hi 0.9558, unit 177 of 191, outcome BELOW, as printed: more than 30 days 191 177 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 546 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 546 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9946, lo 0.9807, hi 0.9985, unit 371 of 373, outcome CONSISTENT, as printed: Without that copy 371 of 373 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 233 of 234 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 576, lo None, hi None, unit of 593, outcome COUNT, as printed: 576 of 593 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-11 04:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-11T07:51:51Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-11T07:51:51Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-11T07:51:51Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9726, lo 0.9553, hi 0.9833, unit 532 of 547, outcome BELOW, as printed: all leads 547 532 8 7 97.3 95.5 to 98.3 below 241
row-record neo.cell.lead0_7: value 0.9959, lo 0.9771, hi 0.9993, unit 242 of 243, outcome CANNOT_TELL, as printed: 0 to 7 days 243 242 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 1.0, lo 0.9674, hi 1.0, unit 114 of 114, outcome CANNOT_TELL, as printed: 8 to 30 days 114 114 0 0 100.0 96.7 to 100.0 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9267, lo 0.8807, hi 0.9558, unit 177 of 191, outcome BELOW, as printed: more than 30 days 191 177 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 547 scored, 13 of 15 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 547 scored rows and 13 of the 15 rows outside the range.
row-record neo.dep.without: value 0.9947, lo 0.9807, hi 0.9985, unit 372 of 374, outcome CONSISTENT, as printed: Without that copy 372 of 374 scored rows are inside and the first row reads consistent, and the 0 to 7 day cell holds 234 of 235 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: 11 of the 15 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 577, lo None, hi None, unit of 594, outcome COUNT, as printed: 577 of 594 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 15, outcome COUNT, as printed: In 11 of these 15 rows the nominal distance moved by less than 2,000 km.

## 2026-12-11 07:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-11T11:52:21Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-11T11:52:21Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-11T11:52:21Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9708, lo 0.9531, hi 0.9819, unit 532 of 548, outcome BELOW, as printed: all leads 548 532 9 7 97.1 95.3 to 98.2 below 241
row-record neo.cell.lead0_7: value 0.9959, lo 0.9771, hi 0.9993, unit 242 of 243, outcome CANNOT_TELL, as printed: 0 to 7 days 243 242 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9913, lo 0.9524, hi 0.9985, unit 114 of 115, outcome CANNOT_TELL, as printed: 8 to 30 days 115 114 1 0 99.1 95.2 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9267, lo 0.8807, hi 0.9558, unit 177 of 191, outcome BELOW, as printed: more than 30 days 191 177 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 548 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 548 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.992, lo 0.9767, hi 0.9973, unit 372 of 375, outcome BELOW, as printed: Without that copy 372 of 375 scored rows are inside and the first row reads below, and the 0 to 7 day cell holds 234 of 235 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 577, lo None, hi None, unit of 595, outcome COUNT, as printed: 577 of 595 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-11 08:56 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-11T13:52:36Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-11T13:52:36Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-11T13:52:36Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9709, lo 0.9532, hi 0.982, unit 533 of 549, outcome BELOW, as printed: all leads 549 533 9 7 97.1 95.3 to 98.2 below 241
row-record neo.cell.lead0_7: value 0.9959, lo 0.9772, hi 0.9993, unit 243 of 244, outcome CANNOT_TELL, as printed: 0 to 7 days 244 243 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9913, lo 0.9524, hi 0.9985, unit 114 of 115, outcome CANNOT_TELL, as printed: 8 to 30 days 115 114 1 0 99.1 95.2 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9267, lo 0.8807, hi 0.9558, unit 177 of 191, outcome BELOW, as printed: more than 30 days 191 177 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 549 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 549 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.992, lo 0.9768, hi 0.9973, unit 373 of 376, outcome BELOW, as printed: Without that copy 373 of 376 scored rows are inside and the first row reads below, and the 0 to 7 day cell holds 235 of 236 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 578, lo None, hi None, unit of 596, outcome COUNT, as printed: 578 of 596 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-12 04:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-12T07:51:56Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-12T07:51:56Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-12T07:51:56Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.971, lo 0.9534, hi 0.9821, unit 536 of 552, outcome BELOW, as printed: all leads 552 536 9 7 97.1 95.3 to 98.2 below 241
row-record neo.cell.lead0_7: value 0.9959, lo 0.9773, hi 0.9993, unit 245 of 246, outcome CANNOT_TELL, as printed: 0 to 7 days 246 245 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9913, lo 0.9524, hi 0.9985, unit 114 of 115, outcome CANNOT_TELL, as printed: 8 to 30 days 115 114 1 0 99.1 95.2 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9271, lo 0.8813, hi 0.9561, unit 178 of 192, outcome BELOW, as printed: more than 30 days 192 178 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 174, lo None, hi None, unit of 552 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 174 of the 552 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9921, lo 0.9769, hi 0.9973, unit 375 of 378, outcome BELOW, as printed: Without that copy 375 of 378 scored rows are inside and the first row reads below, and the 0 to 7 day cell holds 237 of 238 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 581, lo None, hi None, unit of 599, outcome COUNT, as printed: 581 of 599 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 85, lo None, hi None, unit of 96, outcome COUNT, as printed: All 96 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 85 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-12 14:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-12T17:52:17Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-12T17:52:17Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-12T17:52:17Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9711, lo 0.9535, hi 0.9821, unit 537 of 553, outcome BELOW, as printed: all leads 553 537 9 7 97.1 95.3 to 98.2 below 241
row-record neo.cell.lead0_7: value 0.996, lo 0.9774, hi 0.9993, unit 246 of 247, outcome CANNOT_TELL, as printed: 0 to 7 days 247 246 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9913, lo 0.9524, hi 0.9985, unit 114 of 115, outcome CANNOT_TELL, as printed: 8 to 30 days 115 114 1 0 99.1 95.2 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9271, lo 0.8813, hi 0.9561, unit 178 of 192, outcome BELOW, as printed: more than 30 days 192 178 8 6 92.7 88.1 to 95.6 below 170
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 174, lo None, hi None, unit of 553 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 174 of the 553 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9921, lo 0.977, hi 0.9973, unit 376 of 379, outcome CANNOT_TELL, as printed: Without that copy 376 of 379 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 238 of 239 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 582, lo None, hi None, unit of 600, outcome COUNT, as printed: 582 of 600 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 85, lo None, hi None, unit of 96, outcome COUNT, as printed: All 96 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 85 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-12 21:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-13T01:52:17Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-13T01:52:17Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-13T01:52:17Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9711, lo 0.9535, hi 0.9821, unit 537 of 553, outcome BELOW, as printed: all leads 553 537 9 7 97.1 95.3 to 98.2 below 242
row-record neo.cell.lead0_7: value 0.996, lo 0.9774, hi 0.9993, unit 246 of 247, outcome CANNOT_TELL, as printed: 0 to 7 days 247 246 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9913, lo 0.9524, hi 0.9985, unit 114 of 115, outcome CANNOT_TELL, as printed: 8 to 30 days 115 114 1 0 99.1 95.2 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9271, lo 0.8813, hi 0.9561, unit 178 of 192, outcome BELOW, as printed: more than 30 days 192 178 8 6 92.7 88.1 to 95.6 below 171
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 174, lo None, hi None, unit of 553 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 174 of the 553 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9921, lo 0.977, hi 0.9973, unit 376 of 379, outcome CANNOT_TELL, as printed: Without that copy 376 of 379 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 238 of 239 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 582, lo None, hi None, unit of 600, outcome COUNT, as printed: 582 of 600 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 85, lo None, hi None, unit of 96, outcome COUNT, as printed: All 96 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 85 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-13 04:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-13T07:52:01Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-13T07:52:01Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-13T07:52:01Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9711, lo 0.9536, hi 0.9821, unit 538 of 554, outcome BELOW, as printed: all leads 554 538 9 7 97.1 95.4 to 98.2 below 242
row-record neo.cell.lead0_7: value 0.996, lo 0.9774, hi 0.9993, unit 246 of 247, outcome CANNOT_TELL, as printed: 0 to 7 days 247 246 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9914, lo 0.9528, hi 0.9985, unit 115 of 116, outcome CANNOT_TELL, as printed: 8 to 30 days 116 115 1 0 99.1 95.3 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9271, lo 0.8813, hi 0.9561, unit 178 of 192, outcome BELOW, as printed: more than 30 days 192 178 8 6 92.7 88.1 to 95.6 below 171
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 174, lo None, hi None, unit of 554 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 174 of the 554 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9921, lo 0.977, hi 0.9973, unit 377 of 380, outcome CANNOT_TELL, as printed: Without that copy 377 of 380 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 238 of 239 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 583, lo None, hi None, unit of 601, outcome COUNT, as printed: 583 of 601 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 85, lo None, hi None, unit of 96, outcome COUNT, as printed: All 96 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 85 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-13 07:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-13T11:52:31Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-13T11:52:31Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-13T11:52:31Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9712, lo 0.9537, hi 0.9822, unit 539 of 555, outcome BELOW, as printed: all leads 555 539 9 7 97.1 95.4 to 98.2 below 242
row-record neo.cell.lead0_7: value 0.996, lo 0.9774, hi 0.9993, unit 246 of 247, outcome CANNOT_TELL, as printed: 0 to 7 days 247 246 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9915, lo 0.9532, hi 0.9985, unit 116 of 117, outcome CANNOT_TELL, as printed: 8 to 30 days 117 116 1 0 99.2 95.3 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9271, lo 0.8813, hi 0.9561, unit 178 of 192, outcome BELOW, as printed: more than 30 days 192 178 8 6 92.7 88.1 to 95.6 below 171
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 174, lo None, hi None, unit of 555 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 174 of the 555 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9921, lo 0.9771, hi 0.9973, unit 378 of 381, outcome CANNOT_TELL, as printed: Without that copy 378 of 381 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 238 of 239 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 584, lo None, hi None, unit of 602, outcome COUNT, as printed: 584 of 602 are inside, which reads the same.
row-record neo.more.other30: value 25, lo None, hi None, unit of 26, outcome COUNT, as printed: From other copies more than 30 days ahead: 26 scored, 25 inside.
row-record neo.more.over365: value 85, lo None, hi None, unit of 96, outcome COUNT, as printed: All 96 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 85 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-13 10:22 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-13T13:52:45Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-13T13:52:45Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-13T13:52:45Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9712, lo 0.9538, hi 0.9822, unit 540 of 556, outcome BELOW, as printed: all leads 556 540 9 7 97.1 95.4 to 98.2 below 242
row-record neo.cell.lead0_7: value 0.996, lo 0.9774, hi 0.9993, unit 246 of 247, outcome CANNOT_TELL, as printed: 0 to 7 days 247 246 0 1 99.6 97.7 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9915, lo 0.9532, hi 0.9985, unit 116 of 117, outcome CANNOT_TELL, as printed: 8 to 30 days 117 116 1 0 99.2 95.3 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 171
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 174, lo None, hi None, unit of 556 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 174 of the 556 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9921, lo 0.9772, hi 0.9973, unit 379 of 382, outcome CANNOT_TELL, as printed: Without that copy 379 of 382 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 238 of 239 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 585, lo None, hi None, unit of 603, outcome COUNT, as printed: 585 of 603 are inside, which reads the same.
row-record neo.more.other30: value 26, lo None, hi None, unit of 27, outcome COUNT, as printed: From other copies more than 30 days ahead: 27 scored, 26 inside.
row-record neo.more.over365: value 85, lo None, hi None, unit of 96, outcome COUNT, as printed: All 96 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 85 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-13 21:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-14T01:52:14Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-14T01:52:14Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-14T01:52:14Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9713, lo 0.9539, hi 0.9822, unit 541 of 557, outcome BELOW, as printed: all leads 557 541 9 7 97.1 95.4 to 98.2 below 242
row-record neo.cell.lead0_7: value 0.996, lo 0.9775, hi 0.9993, unit 247 of 248, outcome CANNOT_TELL, as printed: 0 to 7 days 248 247 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9915, lo 0.9532, hi 0.9985, unit 116 of 117, outcome CANNOT_TELL, as printed: 8 to 30 days 117 116 1 0 99.2 95.3 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 171
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 174, lo None, hi None, unit of 557 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 174 of the 557 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9922, lo 0.9772, hi 0.9973, unit 380 of 383, outcome CANNOT_TELL, as printed: Without that copy 380 of 383 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 239 of 240 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 586, lo None, hi None, unit of 604, outcome COUNT, as printed: 586 of 604 are inside, which reads the same.
row-record neo.more.other30: value 26, lo None, hi None, unit of 27, outcome COUNT, as printed: From other copies more than 30 days ahead: 27 scored, 26 inside.
row-record neo.more.over365: value 85, lo None, hi None, unit of 96, outcome COUNT, as printed: All 96 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 85 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-14 04:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-14T07:52:02Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-14T07:52:02Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-14T07:52:02Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9713, lo 0.9539, hi 0.9823, unit 542 of 558, outcome BELOW, as printed: all leads 558 542 9 7 97.1 95.4 to 98.2 below 242
row-record neo.cell.lead0_7: value 0.996, lo 0.9775, hi 0.9993, unit 247 of 248, outcome CANNOT_TELL, as printed: 0 to 7 days 248 247 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9915, lo 0.9536, hi 0.9985, unit 117 of 118, outcome CANNOT_TELL, as printed: 8 to 30 days 118 117 1 0 99.2 95.4 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 171
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 174, lo None, hi None, unit of 558 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 174 of the 558 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9922, lo 0.9773, hi 0.9973, unit 381 of 384, outcome CANNOT_TELL, as printed: Without that copy 381 of 384 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 239 of 240 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 587, lo None, hi None, unit of 605, outcome COUNT, as printed: 587 of 605 are inside, which reads the same.
row-record neo.more.other30: value 26, lo None, hi None, unit of 27, outcome COUNT, as printed: From other copies more than 30 days ahead: 27 scored, 26 inside.
row-record neo.more.over365: value 85, lo None, hi None, unit of 96, outcome COUNT, as printed: All 96 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 85 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-14 07:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-14T11:52:35Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-14T11:52:35Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-14T11:52:35Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9714, lo 0.954, hi 0.9823, unit 543 of 559, outcome BELOW, as printed: all leads 559 543 9 7 97.1 95.4 to 98.2 below 242
row-record neo.cell.lead0_7: value 0.996, lo 0.9775, hi 0.9993, unit 247 of 248, outcome CANNOT_TELL, as printed: 0 to 7 days 248 247 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9916, lo 0.9539, hi 0.9985, unit 118 of 119, outcome CANNOT_TELL, as printed: 8 to 30 days 119 118 1 0 99.2 95.4 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 171
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 174, lo None, hi None, unit of 559 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 174 of the 559 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9922, lo 0.9773, hi 0.9973, unit 382 of 385, outcome CANNOT_TELL, as printed: Without that copy 382 of 385 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 239 of 240 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 588, lo None, hi None, unit of 606, outcome COUNT, as printed: 588 of 606 are inside, which reads the same.
row-record neo.more.other30: value 26, lo None, hi None, unit of 27, outcome COUNT, as printed: From other copies more than 30 days ahead: 27 scored, 26 inside.
row-record neo.more.over365: value 85, lo None, hi None, unit of 96, outcome COUNT, as printed: All 96 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 85 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-14 11:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-14T15:52:07Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-14T15:52:07Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-14T15:52:07Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9714, lo 0.954, hi 0.9823, unit 543 of 559, outcome BELOW, as printed: all leads 559 543 9 7 97.1 95.4 to 98.2 below 243
row-record neo.cell.lead0_7: value 0.996, lo 0.9775, hi 0.9993, unit 247 of 248, outcome CANNOT_TELL, as printed: 0 to 7 days 248 247 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9916, lo 0.9539, hi 0.9985, unit 118 of 119, outcome CANNOT_TELL, as printed: 8 to 30 days 119 118 1 0 99.2 95.4 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 559 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 559 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9922, lo 0.9774, hi 0.9974, unit 383 of 386, outcome CANNOT_TELL, as printed: Without that copy 383 of 386 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 239 of 240 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 589, lo None, hi None, unit of 607, outcome COUNT, as printed: 589 of 607 are inside, which reads the same.
row-record neo.more.other30: value 27, lo None, hi None, unit of 28, outcome COUNT, as printed: From other copies more than 30 days ahead: 28 scored, 27 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-15 01:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-15T05:51:55Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-15T05:51:55Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-15T05:51:55Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9714, lo 0.9541, hi 0.9823, unit 544 of 560, outcome BELOW, as printed: all leads 560 544 9 7 97.1 95.4 to 98.2 below 243
row-record neo.cell.lead0_7: value 0.996, lo 0.9775, hi 0.9993, unit 247 of 248, outcome CANNOT_TELL, as printed: 0 to 7 days 248 247 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9917, lo 0.9543, hi 0.9985, unit 119 of 120, outcome CANNOT_TELL, as printed: 8 to 30 days 120 119 1 0 99.2 95.4 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 560 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 560 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9922, lo 0.9775, hi 0.9974, unit 384 of 387, outcome CANNOT_TELL, as printed: Without that copy 384 of 387 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 239 of 240 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 590, lo None, hi None, unit of 608, outcome COUNT, as printed: 590 of 608 are inside, which reads the same.
row-record neo.more.other30: value 27, lo None, hi None, unit of 28, outcome COUNT, as printed: From other copies more than 30 days ahead: 28 scored, 27 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-16 01:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-16T05:51:57Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-16T05:51:57Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-16T05:51:57Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9715, lo 0.9542, hi 0.9824, unit 545 of 561, outcome BELOW, as printed: all leads 561 545 9 7 97.2 95.4 to 98.2 below 243
row-record neo.cell.lead0_7: value 0.996, lo 0.9775, hi 0.9993, unit 247 of 248, outcome CANNOT_TELL, as printed: 0 to 7 days 248 247 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 561 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 561 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9923, lo 0.9775, hi 0.9974, unit 385 of 388, outcome CANNOT_TELL, as printed: Without that copy 385 of 388 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 239 of 240 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 591, lo None, hi None, unit of 609, outcome COUNT, as printed: 591 of 609 are inside, which reads the same.
row-record neo.more.other30: value 27, lo None, hi None, unit of 28, outcome COUNT, as printed: From other copies more than 30 days ahead: 28 scored, 27 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-16 11:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-16T15:52:08Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-16T15:52:08Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-16T15:52:08Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9715, lo 0.9543, hi 0.9824, unit 546 of 562, outcome BELOW, as printed: all leads 562 546 9 7 97.2 95.4 to 98.2 below 243
row-record neo.cell.lead0_7: value 0.996, lo 0.9776, hi 0.9993, unit 248 of 249, outcome CANNOT_TELL, as printed: 0 to 7 days 249 248 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 562 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 562 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9923, lo 0.9776, hi 0.9974, unit 386 of 389, outcome CANNOT_TELL, as printed: Without that copy 386 of 389 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 240 of 241 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 592, lo None, hi None, unit of 610, outcome COUNT, as printed: 592 of 610 are inside, which reads the same.
row-record neo.more.other30: value 27, lo None, hi None, unit of 28, outcome COUNT, as printed: From other copies more than 30 days ahead: 28 scored, 27 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-16 16:59 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-16T21:51:50Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-16T21:51:50Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-16T21:51:50Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9716, lo 0.9543, hi 0.9824, unit 547 of 563, outcome BELOW, as printed: all leads 563 547 9 7 97.2 95.4 to 98.2 below 243
row-record neo.cell.lead0_7: value 0.996, lo 0.9777, hi 0.9993, unit 249 of 250, outcome CANNOT_TELL, as printed: 0 to 7 days 250 249 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 60
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 563 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 563 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9923, lo 0.9776, hi 0.9974, unit 387 of 390, outcome CANNOT_TELL, as printed: Without that copy 387 of 390 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 241 of 242 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 593, lo None, hi None, unit of 611, outcome COUNT, as printed: 593 of 611 are inside, which reads the same.
row-record neo.more.other30: value 27, lo None, hi None, unit of 28, outcome COUNT, as printed: From other copies more than 30 days ahead: 28 scored, 27 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-16 21:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-17T01:52:19Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-17T01:52:19Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-17T01:52:19Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9716, lo 0.9543, hi 0.9824, unit 547 of 563, outcome BELOW, as printed: all leads 563 547 9 7 97.2 95.4 to 98.2 below 244
row-record neo.cell.lead0_7: value 0.996, lo 0.9777, hi 0.9993, unit 249 of 250, outcome CANNOT_TELL, as printed: 0 to 7 days 250 249 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 61
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 563 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 563 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9923, lo 0.9776, hi 0.9974, unit 387 of 390, outcome CANNOT_TELL, as printed: Without that copy 387 of 390 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 241 of 242 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 593, lo None, hi None, unit of 611, outcome COUNT, as printed: 593 of 611 are inside, which reads the same.
row-record neo.more.other30: value 27, lo None, hi None, unit of 28, outcome COUNT, as printed: From other copies more than 30 days ahead: 28 scored, 27 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-17 04:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-17T07:52:02Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-17T07:52:02Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-17T07:52:02Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9716, lo 0.9543, hi 0.9824, unit 547 of 563, outcome BELOW, as printed: all leads 563 547 9 7 97.2 95.4 to 98.2 below 245
row-record neo.cell.lead0_7: value 0.996, lo 0.9777, hi 0.9993, unit 249 of 250, outcome CANNOT_TELL, as printed: 0 to 7 days 250 249 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 62
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 563 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 563 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9923, lo 0.9776, hi 0.9974, unit 387 of 390, outcome CANNOT_TELL, as printed: Without that copy 387 of 390 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 241 of 242 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 593, lo None, hi None, unit of 611, outcome COUNT, as printed: 593 of 611 are inside, which reads the same.
row-record neo.more.other30: value 27, lo None, hi None, unit of 28, outcome COUNT, as printed: From other copies more than 30 days ahead: 28 scored, 27 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-17 12:56 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-17T17:52:13Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-17T17:52:13Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-17T17:52:13Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9715, lo 0.9543, hi 0.9824, unit 546 of 562, outcome BELOW, as printed: all leads 562 546 9 7 97.2 95.4 to 98.2 below 246
row-record neo.cell.lead0_7: value 0.996, lo 0.9776, hi 0.9993, unit 248 of 249, outcome CANNOT_TELL, as printed: 0 to 7 days 249 248 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 63
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 562 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 562 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9923, lo 0.9776, hi 0.9974, unit 386 of 389, outcome CANNOT_TELL, as printed: Without that copy 386 of 389 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 240 of 241 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 594, lo None, hi None, unit of 612, outcome COUNT, as printed: 594 of 612 are inside, which reads the same.
row-record neo.more.other30: value 27, lo None, hi None, unit of 28, outcome COUNT, as printed: From other copies more than 30 days ahead: 28 scored, 27 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-17 15:05 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-17T19:52:28Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-17T19:52:28Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-17T19:52:28Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9716, lo 0.9543, hi 0.9824, unit 547 of 563, outcome BELOW, as printed: all leads 563 547 9 7 97.2 95.4 to 98.2 below 246
row-record neo.cell.lead0_7: value 0.996, lo 0.9777, hi 0.9993, unit 249 of 250, outcome CANNOT_TELL, as printed: 0 to 7 days 250 249 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 63
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 563 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 563 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9923, lo 0.9776, hi 0.9974, unit 387 of 390, outcome CANNOT_TELL, as printed: Without that copy 387 of 390 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 241 of 242 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 595, lo None, hi None, unit of 613, outcome COUNT, as printed: 595 of 613 are inside, which reads the same.
row-record neo.more.other30: value 27, lo None, hi None, unit of 28, outcome COUNT, as printed: From other copies more than 30 days ahead: 28 scored, 27 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-17 20:55 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-18T01:52:12Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-18T01:52:12Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-18T01:52:12Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9716, lo 0.9544, hi 0.9825, unit 548 of 564, outcome BELOW, as printed: all leads 564 548 9 7 97.2 95.4 to 98.2 below 246
row-record neo.cell.lead0_7: value 0.996, lo 0.9778, hi 0.9993, unit 250 of 251, outcome CANNOT_TELL, as printed: 0 to 7 days 251 250 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 63
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9275, lo 0.8819, hi 0.9563, unit 179 of 193, outcome BELOW, as printed: more than 30 days 193 179 8 6 92.8 88.2 to 95.6 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 564 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 564 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9923, lo 0.9777, hi 0.9974, unit 388 of 391, outcome CANNOT_TELL, as printed: Without that copy 388 of 391 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 242 of 243 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 596, lo None, hi None, unit of 614, outcome COUNT, as printed: 596 of 614 are inside, which reads the same.
row-record neo.more.other30: value 27, lo None, hi None, unit of 28, outcome COUNT, as printed: From other copies more than 30 days ahead: 28 scored, 27 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-18 03:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-18T07:51:54Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-18T07:51:54Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-18T07:51:54Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9717, lo 0.9545, hi 0.9825, unit 549 of 565, outcome BELOW, as printed: all leads 565 549 9 7 97.2 95.5 to 98.2 below 246
row-record neo.cell.lead0_7: value 0.996, lo 0.9778, hi 0.9993, unit 250 of 251, outcome CANNOT_TELL, as printed: 0 to 7 days 251 250 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 63
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9278, lo 0.8825, hi 0.9565, unit 180 of 194, outcome BELOW, as printed: more than 30 days 194 180 8 6 92.8 88.2 to 95.7 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 565 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 565 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9923, lo 0.9777, hi 0.9974, unit 389 of 392, outcome CANNOT_TELL, as printed: Without that copy 389 of 392 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 242 of 243 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 597, lo None, hi None, unit of 615, outcome COUNT, as printed: 597 of 615 are inside, which reads the same.
row-record neo.more.other30: value 28, lo None, hi None, unit of 29, outcome COUNT, as printed: From other copies more than 30 days ahead: 29 scored, 28 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-18 09:15 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-18T13:52:36Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-18T13:52:36Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-18T13:52:36Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9717, lo 0.9546, hi 0.9825, unit 550 of 566, outcome BELOW, as printed: all leads 566 550 9 7 97.2 95.5 to 98.2 below 245
row-record neo.cell.lead0_7: value 0.996, lo 0.9779, hi 0.9993, unit 251 of 252, outcome CANNOT_TELL, as printed: 0 to 7 days 252 251 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 62
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9278, lo 0.8825, hi 0.9565, unit 180 of 194, outcome BELOW, as printed: more than 30 days 194 180 8 6 92.8 88.2 to 95.7 below 172
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 566 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 566 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9924, lo 0.9778, hi 0.9974, unit 390 of 393, outcome CANNOT_TELL, as printed: Without that copy 390 of 393 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 243 of 244 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 598, lo None, hi None, unit of 616, outcome COUNT, as printed: 598 of 616 are inside, which reads the same.
row-record neo.more.other30: value 28, lo None, hi None, unit of 29, outcome COUNT, as printed: From other copies more than 30 days ahead: 29 scored, 28 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-18 21:29 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-19T01:51:59Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-19T01:51:59Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-19T01:51:59Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9717, lo 0.9546, hi 0.9825, unit 550 of 566, outcome BELOW, as printed: all leads 566 550 9 7 97.2 95.5 to 98.2 below 246
row-record neo.cell.lead0_7: value 0.996, lo 0.9779, hi 0.9993, unit 251 of 252, outcome CANNOT_TELL, as printed: 0 to 7 days 252 251 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 62
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9278, lo 0.8825, hi 0.9565, unit 180 of 194, outcome BELOW, as printed: more than 30 days 194 180 8 6 92.8 88.2 to 95.7 below 173
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 566 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 566 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9924, lo 0.9778, hi 0.9974, unit 390 of 393, outcome CANNOT_TELL, as printed: Without that copy 390 of 393 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 243 of 244 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 599, lo None, hi None, unit of 617, outcome COUNT, as printed: 599 of 617 are inside, which reads the same.
row-record neo.more.other30: value 28, lo None, hi None, unit of 29, outcome COUNT, as printed: From other copies more than 30 days ahead: 29 scored, 28 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-19 05:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-19T09:51:56Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-19T09:51:56Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-19T09:51:56Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9718, lo 0.9547, hi 0.9826, unit 551 of 567, outcome BELOW, as printed: all leads 567 551 9 7 97.2 95.5 to 98.3 below 246
row-record neo.cell.lead0_7: value 0.996, lo 0.978, hi 0.9993, unit 252 of 253, outcome CANNOT_TELL, as printed: 0 to 7 days 253 252 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 62
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9278, lo 0.8825, hi 0.9565, unit 180 of 194, outcome BELOW, as printed: more than 30 days 194 180 8 6 92.8 88.2 to 95.7 below 173
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 567 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 567 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9924, lo 0.9779, hi 0.9974, unit 391 of 394, outcome CANNOT_TELL, as printed: Without that copy 391 of 394 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 244 of 245 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 600, lo None, hi None, unit of 618, outcome COUNT, as printed: 600 of 618 are inside, which reads the same.
row-record neo.more.other30: value 28, lo None, hi None, unit of 29, outcome COUNT, as printed: From other copies more than 30 days ahead: 29 scored, 28 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-19 12:47 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-19T15:52:39Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-19T15:52:39Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-19T15:52:39Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9718, lo 0.9547, hi 0.9826, unit 551 of 567, outcome BELOW, as printed: all leads 567 551 9 7 97.2 95.5 to 98.3 below 247
row-record neo.cell.lead0_7: value 0.996, lo 0.978, hi 0.9993, unit 252 of 253, outcome CANNOT_TELL, as printed: 0 to 7 days 253 252 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 63
row-record neo.cell.lead8_30: value 0.9917, lo 0.9547, hi 0.9985, unit 120 of 121, outcome CANNOT_TELL, as printed: 8 to 30 days 121 120 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9278, lo 0.8825, hi 0.9565, unit 180 of 194, outcome BELOW, as printed: more than 30 days 194 180 8 6 92.8 88.2 to 95.7 below 173
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 567 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 567 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9924, lo 0.9779, hi 0.9974, unit 391 of 394, outcome CANNOT_TELL, as printed: Without that copy 391 of 394 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 244 of 245 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 601, lo None, hi None, unit of 619, outcome COUNT, as printed: 601 of 619 are inside, which reads the same.
row-record neo.more.other30: value 28, lo None, hi None, unit of 29, outcome COUNT, as printed: From other copies more than 30 days ahead: 29 scored, 28 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-20 01:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-20T05:52:22Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-20T05:52:22Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-20T05:52:22Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9719, lo 0.9548, hi 0.9826, unit 553 of 569, outcome BELOW, as printed: all leads 569 553 9 7 97.2 95.5 to 98.3 below 247
row-record neo.cell.lead0_7: value 0.9961, lo 0.978, hi 0.9993, unit 253 of 254, outcome CANNOT_TELL, as printed: 0 to 7 days 254 253 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 63
row-record neo.cell.lead8_30: value 0.9918, lo 0.955, hi 0.9986, unit 121 of 122, outcome CANNOT_TELL, as printed: 8 to 30 days 122 121 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9278, lo 0.8825, hi 0.9565, unit 180 of 194, outcome BELOW, as printed: more than 30 days 194 180 8 6 92.8 88.2 to 95.7 below 173
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 569 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 569 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9924, lo 0.978, hi 0.9974, unit 393 of 396, outcome CANNOT_TELL, as printed: Without that copy 393 of 396 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 245 of 246 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 603, lo None, hi None, unit of 621, outcome COUNT, as printed: 603 of 621 are inside, which reads the same.
row-record neo.more.other30: value 28, lo None, hi None, unit of 29, outcome COUNT, as printed: From other copies more than 30 days ahead: 29 scored, 28 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-21 08:48 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-21T11:51:56Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-21T11:51:56Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-21T11:51:56Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.972, lo 0.955, hi 0.9827, unit 555 of 571, outcome BELOW, as printed: all leads 571 555 9 7 97.2 95.5 to 98.3 below 247
row-record neo.cell.lead0_7: value 0.9961, lo 0.9782, hi 0.9993, unit 255 of 256, outcome CANNOT_TELL, as printed: 0 to 7 days 256 255 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 63
row-record neo.cell.lead8_30: value 0.9918, lo 0.955, hi 0.9986, unit 121 of 122, outcome CANNOT_TELL, as printed: 8 to 30 days 122 121 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9278, lo 0.8825, hi 0.9565, unit 180 of 194, outcome BELOW, as printed: more than 30 days 194 180 8 6 92.8 88.2 to 95.7 below 173
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 571 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 571 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9925, lo 0.9781, hi 0.9974, unit 395 of 398, outcome CANNOT_TELL, as printed: Without that copy 395 of 398 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 247 of 248 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 605, lo None, hi None, unit of 623, outcome COUNT, as printed: 605 of 623 are inside, which reads the same.
row-record neo.more.other30: value 28, lo None, hi None, unit of 29, outcome COUNT, as printed: From other copies more than 30 days ahead: 29 scored, 28 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-22 13:14 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-22T17:52:37Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-22T17:52:37Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-22T17:52:37Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.972, lo 0.955, hi 0.9827, unit 556 of 572, outcome BELOW, as printed: all leads 572 556 9 7 97.2 95.5 to 98.3 below 247
row-record neo.cell.lead0_7: value 0.9961, lo 0.9782, hi 0.9993, unit 255 of 256, outcome CANNOT_TELL, as printed: 0 to 7 days 256 255 0 1 99.6 97.8 to 99.9 cannot tell (STRADDLES_EDGE) 63
row-record neo.cell.lead8_30: value 0.9919, lo 0.9554, hi 0.9986, unit 122 of 123, outcome CANNOT_TELL, as printed: 8 to 30 days 123 122 1 0 99.2 95.5 to 99.9 cannot tell (STRADDLES_EDGE) 11
row-record neo.cell.lead30: value 0.9278, lo 0.8825, hi 0.9565, unit 180 of 194, outcome BELOW, as printed: more than 30 days 194 180 8 6 92.8 88.2 to 95.7 below 173
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 572 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 572 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9925, lo 0.9781, hi 0.9974, unit 396 of 399, outcome CANNOT_TELL, as printed: Without that copy 396 of 399 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 247 of 248 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 606, lo None, hi None, unit of 624, outcome COUNT, as printed: 606 of 624 are inside, which reads the same.
row-record neo.more.other30: value 28, lo None, hi None, unit of 29, outcome COUNT, as printed: From other copies more than 30 days ahead: 29 scored, 28 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.

## 2026-12-30 10:47 NEO desk refresh record: the rows as shipped, recomputed from the run of 2026-12-30T13:52:46Z and the page built from it (durable source for the neo.* ledger rows)
packs: P
(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)
- I: holds: every line below is read from summary_neo.json of the run at 2026-12-30T13:52:46Z, the same run neo.html prints, and the printed text is found in the rendered page (make_rows.py asserts it)
- II: n/a: no comparison between two runs, numbers copied as printed
- III: holds: farther and closer are separate columns in the cell lines, cannot tell is never folded into a share
- V: holds: one ruler, the stated 3-sigma range against the later range, read against 99.7 percent on a 95 percent Wilson interval as the plan states
- VI: holds: outcomes as the plan states them, counts of cannot tell sit beside each cell
- R: holds: counts from the summary of 2026-12-30T13:52:46Z, no number typed by hand, after-data additions keep their after-the-data label in the claim
- X: holds: no earlier reading corrected, a scheduled refresh from new source data replaces rows that were right for their own run
- P1: n/a: no quoted text in this record
- P2: holds: each line names the cell or the display count and the page names the run date
- P3: holds: labels as the page prints them
- P4: holds: no cause named
- P5: holds: every share has its 95 percent Wilson interval in the line
- P6: holds: the lines say what the page says and nothing stronger
- P7: holds: ledger rows updated before the page ships, release through ledger/ship.sh
- P8: holds: rows compared with the rendered page text by check_ledger.py at the gate
- P9: holds: plain lines, no semicolons
- P10: n/a: no rule set after the data in this record
row-record neo.cell.all: value 0.9728, lo 0.9563, hi 0.9832, unit 572 of 588, outcome BELOW, as printed: all leads 588 572 9 7 97.3 95.6 to 98.3 below 251
row-record neo.cell.lead0_7: value 0.9962, lo 0.9788, hi 0.9993, unit 262 of 263, outcome CANNOT_TELL, as printed: 0 to 7 days 263 262 0 1 99.6 97.9 to 99.9 cannot tell (STRADDLES_EDGE) 65
row-record neo.cell.lead8_30: value 0.9924, lo 0.9583, hi 0.9987, unit 131 of 132, outcome CANNOT_TELL, as printed: 8 to 30 days 132 131 1 0 99.2 95.8 to 99.9 cannot tell (STRADDLES_EDGE) 12
row-record neo.cell.lead30: value 0.9278, lo 0.8825, hi 0.9565, unit 180 of 194, outcome BELOW, as printed: more than 30 days 194 180 8 6 92.8 88.2 to 95.7 below 174
row-record neo.august2026: value 1.0, lo 0.7847, hi 1.0, unit 14 of 14, outcome CANNOT_TELL, as printed: 14 rows are scored, 14 inside, 0 farther and 0 closer, and 7 cannot tell.
row-record neo.dep.copy20240209: value 173, lo None, hi None, unit of 588 scored, 13 of 16 outside, outcome COUNT, as printed: It was made on 9 February 2024 and it gives 173 of the 588 scored rows and 13 of the 16 rows outside the range.
row-record neo.dep.without: value 0.9928, lo 0.979, hi 0.9975, unit 412 of 415, outcome CANNOT_TELL, as printed: Without that copy 412 of 415 scored rows are inside and the first row reads cannot tell (STRADDLES EDGE), and the 0 to 7 day cell holds 254 of 255 and reads cannot tell (STRADDLES EDGE).
row-record neo.more.narrow: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: 11 of the 16 stated ranges were under 1,000 km wide.
row-record neo.more.nominal: value 622, lo None, hi None, unit of 640, outcome COUNT, as printed: 622 of 640 are inside, which reads the same.
row-record neo.more.other30: value 28, lo None, hi None, unit of 29, outcome COUNT, as printed: From other copies more than 30 days ahead: 29 scored, 28 inside.
row-record neo.more.over365: value 84, lo None, hi None, unit of 95, outcome COUNT, as printed: All 95 scored statements made more than 365 days ahead are from the 9 February 2024 copy, and 84 are inside.
row-record neo.outside.small: value 11, lo None, hi None, unit of 16, outcome COUNT, as printed: In 11 of these 16 rows the nominal distance moved by less than 2,000 km.
