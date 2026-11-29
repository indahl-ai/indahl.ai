# Brief: one sample report per demonstration (29 Nov 2026)

The owner wants one sample report per industry on quantumidleaudit.com. Each one is built from one of our own recorded demonstration runs. The model is the live finance sample, `indahl-ai/qia_template/QIA-2026-002.json` (run 19 Nov, issued 20 Nov). Copy its shape exactly: keys, labels style, sections, and row numbering 1..N across all three sections.

## Your job
Write `indahl-ai/qia_template/<CASE>.json` for your demonstration, then render it:
`cd ~/forge/indahl-ai/qia_template && python3 render_bill.py <CASE>.json`
The renderer refuses on house-style breaks. Fix the JSON until it renders. Do not edit render_bill.py, head.html, QIA-2026-002.*, or any other file.

## Hard rules
1. **Every number comes from the record.** Use only figures printed in these sources:
   - your demonstration's entry in `calibrations/site/demos.json`, which is the published page and already passed review
   - its `lanes/sagar_lane/demos/final/<N>_<name>/CHECKS.md`
   - its PLAN files
   - `lanes/sagar_lane/demos/final/MORNING.md`

   Never compute a new headline figure, round differently from the page, or invent a value. Where demos.json and CHECKS.md disagree, demos.json wins, because the page is what readers already see. Note the disagreement in your final report to me.
2. **Outcome words** are ABOVE, BELOW, CONSISTENT and CANNOT_TELL, exactly as the page uses them. Never fold one into another. Where the page says CONSISTENT or calls a gap inside the margin, the report says the same.
3. **Date line format:** `Calibrated run report · <industry phrase> · run <run date(s) from the record> · issued 29 November 2026`. The report is made after the run, and the issued date says so. Take the run dates from CHECKS.md or the job records, never from memory.
4. **Sections:**
   - **deviations:** their run against ours, per chip and run, from demos.json chips plus replicate.
   - **record_notes:** the figures the run depended on, IBM's stated value against what was measured that day, from CHECKS.md. If CHECKS.md has no such per-chip measured figures, use fewer rows rather than inventing any. The section needs at least one row.
   - **effects:** what we changed, from demos.json `changed`, `vs_stated` and `outcome`.
   - **method line:** what ran, copies, dates, which interval, and "Job records for every run: quantumidleaudit.com/demo-<slug>."
5. **Style:**
   - American spelling. No semicolons. No "we", "you", "our", "us" in row text: write "ours" only as the column label style used in 002.
   - Curly apostrophes (’).
   - Ranges written "a to b".
   - No money figures, no AI or Claude words, no hashes.
   - Short plain sentences. No hedging. No method restating beyond the method line.
6. Keep the report to the same length as 002: 2 pages, the renderer fits them.
7. **Layout controls:** marrakesh, or any chip the page calls a control, is labeled a control exactly as the page does. Never quote it as a calibrated result.

## Report back
Reply in plain text with:
- the case number and the PDF path
- the page count the renderer printed
- each row's numbers, each with the source file and line where you read it
- any disagreement you found between demos.json and CHECKS.md
