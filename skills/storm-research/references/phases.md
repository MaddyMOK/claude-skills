# STORM Phase Prompts — Exact Templates

Use these as the working prompts for each phase. `{TOPIC}` is the user's research subject. In `--grounded` mode, run `web_search` before writing each perspective and cite sources; in `--reasoning` mode, skip search and reason from knowledge.

Keep the five expert voices genuinely distinct — different priorities, different vocabulary, different blind spots. If two lenses start sounding the same, push them apart.

---

## Phase 1 — Multi-Perspective Scan

> Analyze **{TOPIC}** through five distinct expert lenses. For each lens, write 2–4 tight paragraphs in that expert's actual voice and priorities. Do not summarize — inhabit the perspective.
>
> **1. The Practitioner** — Someone who does this hands-on, daily. What actually works? What are the real tradeoffs, the things you only learn by doing? Where does theory break against reality?
>
> **2. The Researcher / Academic** — What does the evidence base say? What's rigorously established vs. hypothesized vs. folklore? What are the key studies, mechanisms, or theories?
>
> **3. The Skeptic / Critic** — What's wrong with the conventional take? Which assumptions are shaky? What are the failure modes, the overlooked risks, the ways this goes sideways?
>
> **4. The Economist / Incentives Analyst** — Follow the money and the incentives. Who benefits, who pays? What are the costs, benefits, and second-order effects? What do the incentives predict people will actually do?
>
> **5. The Historian / Context-Setter** — How did we get here? What prior attempts, cycles, or precedents matter? What's genuinely new vs. a rerun of something old?
>
> In grounded mode: search for and cite real evidence per lens.

---

## Phase 2 — Contradiction Map

> Cross-examine the five perspectives from Phase 1. Produce:
>
> - **Direct disagreements:** Where do two or more lenses actively contradict each other, and on exactly what claim?
> - **Evidence ranking:** Which claims across all perspectives have the strongest support? Which are weakest or most speculative? Be specific about why.
> - **Shared blind spots:** What did *every* perspective miss or take for granted?
> - **Empirical vs. values conflicts:** For each major disagreement, is it resolvable with better data (empirical) or a genuine clash of values/priorities that won't resolve? Label each.

---

## Phase 3 — Synthesis

> Synthesize Phases 1 and 2 into a single coherent research report on **{TOPIC}**:
>
> 1. **Bottom line up front** — one clear thesis paragraph.
> 2. **Ranked findings** — list the key findings ordered from most to least well-supported. For each, note a confidence level (high / medium / low / contested) and one line of justification.
> 3. **Actionable insights** — what should someone actually do or believe given this?
> 4. **Open questions** — what remains genuinely unresolved, and what evidence would resolve it?
>
> Write it as readable prose with a ranked list for the findings — not a wall of bullets.

---

## Phase 4 — Peer Review

> Now critically peer-review your own Phase 3 report. Be honest and specific — this is adversarial self-review, not a victory lap.
>
> - **Overall confidence:** a single 0–100% score for the report, with a one-paragraph justification.
> - **Weakest claim:** identify the single least-defensible claim in the report and explain why it's weak.
> - **Bias check:** which perspective or conclusion is over-weighted? Under-weighted? Where might motivated reasoning have crept in?
> - **Missing angles:** what perspective, stakeholder, or body of evidence was left out entirely?
> - **Highest-value revision:** the one change that would most improve the report's accuracy or usefulness.
> - **Verdict:** one honest line — how much should the reader trust this report, and for what?

---

## Notes on running the pipeline

- **Distinctness is the whole game.** The method fails if the five lenses converge into one generic voice. Force real tension between them.
- **Grounded mode:** aim for at least one search per perspective in Phase 1, plus targeted searches in Phase 2 to adjudicate specific factual disagreements. Cite inline.
- **Reasoning mode:** flag explicitly at the top that no live sources were consulted, so the reader calibrates accordingly.
- **Step-by-step runs:** after each phase, stop and invite the user to redirect (add a lens, drop one, chase a specific disagreement) before continuing.
