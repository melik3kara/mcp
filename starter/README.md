# Başlangıç kodu

Görevin tamamı [PDF'te](../docs/cs319-mcp-workshop.pdf), 5. bölümde.

| Dosya | Ne işe yarar? | Kim yazar? |
| --- | --- | --- |
| `course_site_server.py` | Ders sitesi MCP sunucusu. Çalışan örnek; önce bunu okuyun. | hazır |
| `drive_server.py` | Drive MCP sunucusu | **siz** |
| `github_server.py` | GitHub MCP sunucusu | **siz** |
| `apis/` | Üç kaynağın kendi API'leri (Adaptee). Değiştirmeyin. | hazır |
| `host.py` | Ollama modelini bütün sunuculara bağlayan küçük AI uygulaması | hazır |
| `servers.json` | Host'un başlatacağı sunucular | hazır |
| `tests/` | MCP üzerinden geçen örnek testler | örnek hazır, gerisi **siz** |
| `design/`, `transcripts/`, `writeup.md` | Teslim edeceğiniz diğer dosyalar | **siz** |

## Komutlar

```bash
uv run check_setup.py                # her şey kurulu mu?
uv run host.py --list                # model hangi tool'ları görüyor?
uv run host.py "sorunuz"             # tek soru
uv run host.py                       # sohbet; çıkmak için boş satır
uv run pytest                        # testler
```

## Ayarlar (ortam değişkenleri)

| Değişken | Etkisi |
| --- | --- |
| `WORKSHOP_MODEL=qwen3.5:9b` | Başka bir Ollama modeli kullanır |
| `WORKSHOP_FAIL=drive`, `site` ya da `github` | O kaynağı geçici olarak kapalı gösterir (hata kaydı için) |
| `COURSE_SITE=live` | Kayıtlı sayfalar yerine gerçek ders sitesini okur |
| `GOOGLE_API_KEY` ve `DRIVE_FOLDER_ID` | Örnek klasör yerine, bağlantısı olan herkese açık gerçek bir Drive klasörünü okur |

Windows PowerShell'de: `$env:WORKSHOP_FAIL="drive"; uv run host.py "..."`

Mock GitHub'da açtığınız issue'lar `data/github/issues_local.json` dosyasına yazılır. Başa dönmek için o dosyayı silin.
