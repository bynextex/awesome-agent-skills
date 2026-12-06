# Awesome Agent Skills [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![CI](https://github.com/bynextex/awesome-agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/bynextex/awesome-agent-skills/actions/workflows/ci.yml)

Curated directory of production `SKILL.md` packs, behavioral guardrails, MCP servers, and fast Rust CLI tools for AI coding agents (Claude Code, Cursor, Antigravity, Codex).

AI kodlama ajanları (Claude Code, Cursor, Antigravity, Codex) için derlenmiş `SKILL.md` paketleri, davranış kuralları, MCP sunucuları ve hızlı Rust CLI araçları dizini.

## Contents

- [Core Skill Packs](#core-skill-packs)
- [Production Engineering & UX](#production-engineering--ux)
- [Behavioral Guardrails & Workflows](#behavioral-guardrails--workflows)
- [Rust CLI & Token Optimization Tools](#rust-cli--token-optimization-tools)
- [MCP Servers & Directories](#mcp-servers--directories)
- [Türkçe Özet ve Katkı Rehberi](#türkçe-özet-ve-katkı-rehberi)

## Core Skill Packs

- [aistudio12/socialmediascraper-skills](https://github.com/aistudio12/socialmediascraper-skills) - Twenty MIT Skills for source-linked public-comment, creator and campaign research; [setup/docs](https://socialmediascraper.org/docs/) distinguish free instruction installation from authorized prepaid API data.
- [bynextex/agent-skills-pack](https://github.com/bynextex/agent-skills-pack) - Production `SKILL.md` modules for Rust engineering (`rust-expert`), atomic Git workflows (`git-pr-architect`), token efficiency (`token-optimizer`), and API contract validation (`api-guardian`).
- [anthropics/skills](https://github.com/anthropics/skills) - Official reference repository for the `SKILL.md` agent skill specification and example packs.
- [mattpocock/skills](https://github.com/mattpocock/skills) - Engineering and productivity skills including `/grilling`, `/tdd`, and `/to-spec` workflows.

## Behavioral Guardrails & Workflows

- [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) - Four core LLM coding rules (think before coding, simplicity first, surgical changes, goal-driven execution).

## Production Engineering & UX

- [bynextex/beyond-prototype-skill](https://github.com/bynextex/beyond-prototype-skill) - 3-phase production gate for mobile and app development: UX state matrix, five-pillar audit (memory, edge cases, a11y, security, architecture), and static scanner.

## Rust CLI & Token Optimization Tools

- [bynextex/cargo-agent-tools](https://github.com/bynextex/cargo-agent-tools) - Single-binary Rust CLI and native stdio MCP server for compressing terminal output and indexing codebase symbols.
- [rtk-ai/rtk](https://github.com/rtk-ai/rtk) - Rust CLI proxy that filters verbose command outputs to save LLM context tokens.
- [BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep) - Fast line-oriented search tool underlying most coding agent search workflows.

## MCP Servers & Directories

- [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) - Official collection of Model Context Protocol reference servers.
- [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) - Large community-curated list of MCP servers across databases, browsers, and developer tools.

---

## Türkçe Özet ve Katkı Rehberi

Bu liste, yapay zeka kodlama ajanlarının daha az hata yapması, daha az token tüketmesi ve deterministik çalışması için kullanılan `SKILL.md` paketlerini ve Rust tabanlı performans araçlarını bir araya getirir.

- Kendi skill paketinizi veya MCP aracınızı eklemek için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasındaki kurallara uyarak Pull Request açabilirsiniz.
- Tüm bağlantılar CI üzerinde otomatik format ve tekrar kontrolünden geçer.

## License / Lisans

MIT License. See [LICENSE](LICENSE) for details.

Maintained by [bynextex](https://github.com/bynextex) | X: [@kuntekul](https://x.com/kuntekul)
