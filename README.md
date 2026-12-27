# Discord Botu

Kişisel kullanım için hazırlanmış bir Discord botu.

## Kullanmadan önce

> [!TIP]
> Discord Developer Portal üzerinden bir uygulama ve bot oluşturun. Bot tokenini `.env` dosyasına `DISCORD_BOT_TOKEN=<tokeniniz>` şeklinde ekleyin. Botu `bot` ve `applications.commands` yetki kapsamlarıyla sunucunuza davet edin.

Botumuz Discord ile konuşurken kim olduğunu söylemek için bu tokeni kullanır. Tokeninizi başkalarıyla paylaşmayın.

[uv](https://docs.astral.sh/uv/) kuruluysa botu şu şekilde çalıştırabilirsiniz:

```sh
uv sync
uv run python main.py
```

Komutların Discord'da görünmesi biraz zaman alabilir.

> [!WARNING]
> Geçmişte asla API anahtarı sızdırmadık, sızdırdığımızı söyleyenlere itibar etmeyiniz.

## Kullandıktan sonra

Hayatınızın kalitesinin arttığını hissedeceksiniz.

## Komutlar

Komutlarımız şu şekildedir:

- `/ping`
- `/surprise`

Şu anlık az gelebilir, fakat gelecekte minimalizmin önemini anlayacaksınız.

## Yapanlar

Bu proje, Kamil Enis Mandal tarafından hazırlanmıştır.

> [!NOTE]
> http://ralite.dev/ctf
