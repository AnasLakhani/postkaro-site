# PostKaro website

Public product information, Terms of Service and Privacy Policy for the PostKaro
installation maintained by Anas Lakhani.

- Website: https://anaslakhani.github.io/postkaro-site/
- Terms: https://anaslakhani.github.io/postkaro-site/terms.html
- Privacy: https://anaslakhani.github.io/postkaro-site/privacy.html
- Contact: https://github.com/AnasLakhani/postkaro-site/issues

This repository contains a static website. It does not contain the desktop app,
connected-account credentials, queues, or user media.

## Updating the policies

Edit `content/terms.md` or `content/privacy.md`, update the policy date when appropriate,
then render the HTML:

```sh
python -m pip install -r requirements.txt
python build.py
```

Preview with `python -m http.server 8881 --bind 127.0.0.1`. Commit the Markdown and
rendered HTML together. GitHub Pages serves the root of the `main` branch; `.nojekyll`
keeps the checked-in HTML unchanged. There is no JavaScript, analytics, external font
request, or form on this website. GitHub provides the hosting.

The Hanken Grotesk font license is included with the font in `assets/`.
