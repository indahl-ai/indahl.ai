<h2 id="2026-11-27">27 November 2026: Heuremen launches QuantumIdleAudit.com</h2>
<p class="meta">For release: 27 November 2026 &middot; Published on <a href="https://www.businesswire.com/news/home/20261126916080/en/Heuremen-Launches-QuantumIdleAudit.com-Check-the-Hardware-Before-You-Trust-the-Answer">Business Wire</a></p>
<p class="meta">Also published by <a href="https://businessnewsthisweek.com/technology/heuremen-launches-quantumidleaudit-com/">Business News This Week</a></p>
<p>Heuremen LLC launches <a href="https://quantumidleaudit.com">quantumidleaudit.com</a>, a calibration service for teams running on commercial cloud quantum processors.</p>
<p>Quantum processors change from day to day. Their published error figures miss some of that change. A research team plans a run on those figures, pays for the shots and never learns what the hardware actually did.</p>
<p>Quantum Idle Audit closes that gap. One short measurement job runs before the client&rsquo;s run. It reads what the processor actually delivers that day: gate error, readout error and the disturbance a readout causes on nearby qubits. Then the service calibrates the client&rsquo;s own circuit to those numbers. The client keeps its code, its algorithm and its processor.</p>
<p>Heuremen tested the service in two rounds on three commercial cloud quantum processors. Against the default run in each industry, the calibrated run:</p>
<ul>
<li>cut option-pricing error 2.5 to 15 times</li>
<li>cut molecular energy error 3.6 to 3.9 times, and more than 5 times on the best processor</li>
<li>shrank the gap to the noiseless logistics answer 1.4 to 2 times</li>
<li>brought physics simulations 1.3 to 3.8 times closer to the exact answer</li>
<li>cut logical error in error correction by up to 1.7 times</li>
</ul>
<p>More shots don&rsquo;t fix the default option price. Pooling every shot from 32 repeat runs still left it 6 to 23 percent off. The calibrated price landed within 4.4 percent.</p>
<p>The measurement also caught what the published figures missed. One qubit in a demonstration layout misread about one reading in 20, in both rounds. Its published figure said one in 1,000.</p>
<p>Machine-learning teams face a budget surprise too. At 40 qubits, a quantum kernel classifier needs 3.6 to 12 times the shots a plan from published gate errors budgets for. A 23-second check tells the team the real bill before it spends.</p>
<p>Heuremen means &ldquo;we found it.&rdquo; We found these effects on real hardware, not in a simulator. Every number in this release links to its job records and checks at <a href="https://quantumidleaudit.com">quantumidleaudit.com</a>, so anyone can check our work.</p>
<p class="meta">Clarification, 27 Nov 2026. In the finance demonstration, a correction built from IBM&rsquo;s published gate figures, run through the same method and given its own scale by the same rule, priced better than one built from our same-day measurement on ibm_kingston in run 1 (price error 0.079 against 0.209) and tied it in the other three runs. The gains against the default run reported above are unchanged. Details: <a href="https://quantumidleaudit.com/demo-finance">quantumidleaudit.com/demo-finance</a>.</p>
<p class="meta">Clarification, 27 Nov 2026. The machine-learning figure (3.6 to 12 times the shots) compares against a plan built from IBM&rsquo;s published gate and readout errors, not gate errors alone. It uses a shot formula settled after the data, at a typical kernel value of 0.5. The formula written before the run overstates the bill. Details: <a href="https://quantumidleaudit.com/demo-ai">quantumidleaudit.com/demo-ai</a>.</p>
<h2>About Heuremen LLC</h2>
<p>Heuremen LLC builds independent measurement tools for research and computing. Quantum Idle Audit is its quantum calibration service.</p>
<p>Media inquiries: <a href="#inquiries">the form at the top of this page</a>.</p>
<h2 id="2026-10-29">29 October 2026: IBM processors delivered more gate error than IBM states in every run made on 23 and 24 October</h2>
<p class="meta">For release: 29 October 2026</p>
<p>Heuremen LLC reported today that every gate-error run it made on IBM quantum processors on 23 and 24 October measured above the figures IBM publishes for them.</p>
<p>Single-qubit gate error ran 1.17 to 1.93 times the stated figure. Two-qubit (CZ) gate error ran 1.18 to 1.62 times. The 95 percent interval on each of the 16 runs, on seven processors, excludes 1.0. Each figure is a median over qubits or edges, and in every run 8 to 34 percent of them did better than stated.</p>
<p class="meta">Corrected 10 November 2026: this release first said 14 runs. Two ibm_kingston runs of 24 October, made with the same design, had been left out. Both measured above, and the ranges did not change.</p>
<p>The same audit, QIA (Quantum Idle Audit), found two more things in IBM&rsquo;s published calibration records:</p>
<ul>
<li>A T1 value on ibm_marrakesh dated 895 hours before the record that carried it, and a T2 value on ibm_kingston dated 2,332 hours before its record.</li>
<li>4,204 of 4,204 T1 and T2 entries unchanged under a new &ldquo;last calibration&rdquo; stamp, across 14 record pairs from 16 September to 23 October.</li>
</ul>
<p>Eleven of the 16 runs share an IBM record with another run and were fired 4 to 111 minutes apart, so they are repeats inside one calibration, not 16 separate calibrations.</p>
<p>QIA has indexed 1,523 published quantum studies and recounted 196 of them against their own data. Each has its own page.</p>
<p>The reports, data and code are at <a href="/qia">indahl.ai/qia</a> and on <a href="https://github.com/indahl-ai/indahl.ai">GitHub</a> under Heuremen-LLC. Each plan was committed before the data it describes.</p>
<p class="sign"><b>Heuremen LLC</b><br>&ldquo;We found it.&rdquo;</p>

<p class="meta">Earlier release: <a href="/media/2026-10-26">26 October 2026</a></p>
