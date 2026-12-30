# CAMPUSDEAN website

Multi-page static website for CAMPUSDEAN School Management Software by Unnati Informatics LLP.

## Folders

- `campusdean-website/` - the finished website (29 pages). Upload the contents of this folder to your hosting.
- `campusdean-build/` - page text, styles and the build script.
- `CAMPUSDEAN ERP Version 1.html` - the original single page. The build script reads the hero and base styles from it, so keep it.

## Run locally

Open `campusdean-website/index.html` in a browser, or start a local server:

    python -m http.server 8000 --bind 127.0.0.1 --directory campusdean-website

Then open http://localhost:8000

## Change the content

1. Edit `campusdean-build/content.py` (modules, products, clients, FAQ, jobs) or `campusdean-build/build.py` (other pages).
2. Run `python campusdean-build/build.py`. It needs Python 3 and no extra packages.

Do not edit the HTML files in `campusdean-website/` directly. The next build overwrites them.

Figures shown in the software screens are sample data.
