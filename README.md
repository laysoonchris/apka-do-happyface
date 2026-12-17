---
title: Prosta Aplikacja Demo
emoji: 🚀
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 6.33.1
app_file: app.py
pinned: false
---

# Prosta aplikacja demo (GitHub -> Hugging Face Spaces)

Mała aplikacja Gradio. Każdy push na `main` w GitHubie automatycznie
wypycha kod do Space'a na Hugging Face (GitHub Actions).

> Blok YAML na górze tego pliku jest wymagany przez Hugging Face - nie usuwaj go.

## Uruchomienie lokalne

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py                    # http://127.0.0.1:7860
```

## 1. Push na GitHub

Utwórz puste repo na GitHubie (bez README), potem:

```bash
git init
git add .
git commit -m "Pierwsza wersja"
git branch -M main
git remote add origin git@github.com:TWOJ_LOGIN/NAZWA_REPO.git
git push -u origin main
```

## 2. Przygotowanie Hugging Face

1. https://huggingface.co/new-space - utwórz Space, SDK: **Gradio**, nazwa np. `prosta-aplikacja`.
2. https://huggingface.co/settings/tokens - utwórz token z uprawnieniem **Write**.

## 3. Połączenie GitHub -> Hugging Face

W repo na GitHubie: **Settings -> Secrets and variables -> Actions**

| Zakładka  | Nazwa         | Wartość                         |
|-----------|---------------|---------------------------------|
| Secrets   | `HF_TOKEN`    | token z HF (Write)              |
| Variables | `HF_USERNAME` | Twój login na HF                |
| Variables | `HF_SPACE`    | nazwa Space'a, np. `prosta-aplikacja` |

Potem **Actions -> Sync to Hugging Face Space -> Run workflow** (albo po prostu kolejny push).
Po ~1-2 min aplikacja działa pod `https://huggingface.co/spaces/HF_USERNAME/HF_SPACE`.

## Alternatywa bez GitHub Actions (bezpośredni remote)

```bash
git remote add hf https://huggingface.co/spaces/HF_USERNAME/HF_SPACE
git push hf main --force          # login: HF_USERNAME, hasło: token HF
```

## Uwagi

- Pliki > 10 MB w Space'ach muszą iść przez Git LFS (`git lfs track "*.bin"`).
- `--force` w workflow nadpisuje historię Space'a - GitHub jest źródłem prawdy.
