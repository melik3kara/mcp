# CS319 workshop: Adapter'dan MCP'ye

Yerel çalışan açık kaynak bir modele üç kaynak bağlıyoruz: Drive'daki slaytlar, dersin web sitesi ve grup projesinin (mock) GitHub deposu. Her kaynağın önünde bir MCP sunucusu var ve bu sunucu, derste gördüğümüz Adapter pattern'ın rolünü oynuyor.

- **Konu anlatımı ve görev:** [docs/cs319-mcp-workshop.pdf](docs/cs319-mcp-workshop.pdf)
- **Başlangıç kodu:** [starter/](starter/)

## Hızlı başlangıç

[uv](https://docs.astral.sh/uv/) ve [Ollama](https://ollama.com/download) kurulu olmalı.

```bash
git clone https://github.com/melik3kara/mcp.git
cd mcp/starter
uv sync
ollama pull qwen3.5:4b
uv run check_setup.py
uv run host.py "Final sınavı yüzde kaç?"
```

`data/site`, [CS319 sitesinin](https://www.cs.bilkent.edu.tr/~eraytuzun/teaching/cs319/) üç sayfasının 30 Aralık 2026 tarihli kaydıdır. `data/drive` içindeki kısa slayt metinleri ve `data/github` içindeki grup projesi bu workshop için uydurulmuştur.
