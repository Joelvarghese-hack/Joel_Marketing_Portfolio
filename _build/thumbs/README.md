# Case thumbnails

Each case thumbnail is an HTML composition built only from real logos, real screenshots and real
project creatives (plus one generated City Hall cover photo, marked as such on the site).

    python3 _build/thumbs/make.py          # writes one .html per case next to this file
    node _build/thumbs/render.js [name]    # renders each .html to a 1600x1000 .png (needs Playwright)
    python3 _build/thumbs/publish.py       # converts the .png files to media/cases/*/thumb.webp

`src/logos` holds the logo files, `src/gen` the two generated inputs. The folder sits under `_build`,
so Cloudflare never serves it.
