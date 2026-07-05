# Claude Skills

A collection of [Claude skills](https://docs.claude.com) — reusable capabilities that Claude loads on demand. Each skill lives in its own folder under `skills/`, defined by a `SKILL.md` with YAML frontmatter and any supporting reference files.

Goal: 100 skills. This repo is the canonical source; installable `.skill` files are built from these folders and attached to [Releases](../../releases).

## Using a skill

- **Install:** download the `.skill` file for a skill from the latest [Release](../../releases) and add it to your Claude profile, **or**
- **Copy the folder:** drop a `skills/<name>/` folder into your own skills directory.

## Repo structure

```
claude-skills/
├── skills/            # one folder per skill (SKILL.md + references/)
├── scripts/
│   ├── build_index.py # regenerates the catalog below from frontmatter
│   └── package.py     # validates + builds .skill files into dist/
├── dist/              # build output (gitignored)
└── .github/workflows/ # CI: validate skills + keep the catalog fresh
```

## Adding a skill

Fastest path: copy the starter template.
```bash
cp -r skills/_template skills/<your-skill-name>
```
Then rename the folder's `name:` to match, fill in the frontmatter and body, and delete the author notes. Folders starting with `_` (like `_template`) are ignored by the scripts — they never ship or appear in the catalog.

From scratch instead:

1. Create `skills/<your-skill-name>/SKILL.md`. The folder name **must** match the `name:` in the frontmatter.
2. Include this frontmatter contract in every skill:
   ```yaml
   ---
   name: your-skill-name
   description: What it does AND when to trigger it. Be specific and a little pushy about when to use it.
   category: research        # groups it in the catalog
   version: 1.0.0
   tags: [tag1, tag2]
   ---
   ```
3. Put any supporting docs in `skills/<name>/references/`.
4. Regenerate the catalog and validate:
   ```bash
   python scripts/build_index.py
   python scripts/package.py <your-skill-name> --check
   ```
5. Commit. CI will validate on push; tag a `vX.Y.Z` release to publish `.skill` files.

## Conventions

- **Naming:** lowercase-kebab-case; folder name === `name:` frontmatter. Names don't change after publishing — installs key off them.
- **One skill = one folder.** Don't share `references/` across skills.
- **`.skill` files are build artifacts,** not source. They live in `dist/` (gitignored) and ship via Releases.

## Skills

<!-- SKILLS:START -->
**1 skill**

### Research

| Skill | Description | Version |
| --- | --- | --- |
| [`storm-research`](skills/storm-research/) | Turn Claude into a multi-perspective researcher using the STORM method — analyze a topic through several distinct expert lenses, map where they contradict each… | 1.0.0 |
<!-- SKILLS:END -->

## License

[MIT](LICENSE)
