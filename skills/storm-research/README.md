# STORM Research — a Claude Skill

Turn Claude into a rigorous multi-perspective researcher. Instead of giving one flat answer, STORM interrogates a topic through five distinct expert lenses, maps where they contradict each other, synthesizes a single ranked report, and then peer-reviews its own work.

Inspired by Stanford OVAL Lab's [STORM paper](https://arxiv.org/abs/2402.14207) (Shao et al., NAACL 2024), adapted into a repeatable prompt pipeline you can drop into any Claude conversation.

## The four phases

1. **Multi-Perspective Scan** — analyze the topic as five experts: Practitioner, Researcher, Skeptic, Economist, Historian.
2. **Contradiction Map** — surface where they disagree, rank the evidence, find shared blind spots.
3. **Synthesis** — one report with a clear thesis and findings ranked by confidence.
4. **Peer Review** — Claude grades its own report: confidence score, weakest claim, bias check, missing angles.

## Two modes

- **Grounded** (default) — runs a web search per perspective and cites sources. Best for current, empirical, or contested topics.
- **Reasoning** — no browsing, faster, for conceptual or timeless topics.

## Phase control

- **Auto** — all four phases in one pass.
- **Step-by-step** — pauses between phases so you can steer.

## Usage

Once installed as a skill, just ask Claude to research something in depth, e.g.:

> Use STORM to research whether daily creatine supplementation is worth it.

or

> Give me a full multi-perspective analysis of remote work productivity, step by step, grounded.

## Files

```
storm-research/
├── SKILL.md              # the skill definition Claude loads
├── README.md             # this file
└── references/
    └── phases.md         # exact prompt templates for each phase
```

## Install

Drop the `storm-research/` folder into your skills directory, or install the packaged `storm-research.skill` file via Claude's skill installer.

## Credit

Method concept popularized by [@heynavtoor](https://x.com/heynavtoor). Underlying research: Stanford OVAL Lab, STORM (2024). This skill is an independent adaptation.

## License

MIT
