# Discord Botu

Sunucuda birkaç basit komuta cevap veren küçük bir Discord botu.

## Kurulum

[Discord Developer Portal](https://discord.com/developers/applications) üzerinden bir uygulama oluşturup bot tokeninizi alın. Proje dizininde `.env` adlı bir dosya oluşturun:

```env
DISCORD_BOT_TOKEN=buraya_tokeninizi_yazin
```

Botu sunucunuza davet ederken `bot` ve `applications.commands` kapsamlarını seçin. Tokeninizi paylaşmayın veya repoya eklemeyin.

[uv](https://docs.astral.sh/uv/) ile bağımlılıkları kurup botu başlatın:

```sh
uv sync
uv run python main.py
```

Slash komutlarının Discord'da görünmesi biraz zaman alabilir.

## Neler yapıyor?

- `/ping` — Botun çevrimiçi olduğunu kontrol eder.
- `/surprise` — Küçük bir sürpriz gönderir.
- `/selam` — Bottan bir selam alır.

Şimdilik bu kadar. Belki bir gün daha fazla komut eklenir.

> [!NOTE]
> http://ralite.dev/ctf
