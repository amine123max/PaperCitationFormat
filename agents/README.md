# Agents Folder

This folder has two layers:

- `openai.yaml`: the only file in this folder that is natively consumed by the current Codex skill schema
- provider portability files: optional cross-AI configuration notes for Claude, Gemini, OpenRouter, or local LLM wrappers
- `shared-citation-loading.yaml`: one provider-neutral citation profile and asset loading contract reused by all portability configs

## Important Limitation

The current local skill schema explicitly defines `agents/openai.yaml`, but it does not define a universal multi-provider runtime format for Claude, Gemini, OpenRouter, or local LLM gateways.

That means:

- Codex/OpenAI can read `openai.yaml` directly
- the additional provider files in this folder are portability configs for humans, wrappers, gateways, or future tooling
- these extra files do not become active automatically unless the consuming system is taught to read them

## Portability Files

- `shared-citation-loading.yaml`: shared citation resolution order and invocation contract
- `provider-portability.yaml`: shared cross-provider loading rules
- `anthropic.yaml`: Claude-oriented portability mapping
- `gemini.yaml`: Gemini-oriented portability mapping
- `openrouter.yaml`: OpenRouter-oriented portability mapping
- `local-llm.yaml`: self-hosted or gateway-based LLM portability mapping

## Common Loading Order

When porting this skill to another AI system, use the same invocation contract:

- `skill=paper-citation-format`
- `target=<journal-slug-or-style>`
- `task=<what to do>`

Then resolve files in this order:

1. `references/journals/catalog.md`
2. `references/journal-profiles.md`
3. `references/journals/<family>/<journal>/profile.md`
4. `references/journals/<family>/profile.md`
5. `references/citation-styles.md`
6. `references/source-discovery.md`
7. `references/domain-search-templates.md`
8. `references/ai-routing.md`
9. `references/multi-ai-prompts.md`
10. `assets/official-citation-assets/citation-asset-index.json`
11. `assets/official-citation-assets/FAMILY_ASSET_INDEX.md`
12. `SKILL.md`

## Safe Rule

Do not claim native multi-AI support from these files alone. They make the skill portable, but each target runtime still needs its own adapter or prompt wrapper. The shared loader unifies the loading logic; it does not create automatic provider integration by itself.
