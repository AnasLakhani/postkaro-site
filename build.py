"""Render the site's reviewed policy Markdown. Run with Python and Markdown installed."""
from html import escape
from pathlib import Path
import re

import markdown

ROOT = Path(__file__).resolve().parent
BASE = 'https://anaslakhani.github.io/postkaro-site/'
CONTACT = 'https://github.com/AnasLakhani/postkaro-site/issues'

PAGES = {
    'privacy': ('Privacy Policy', 'How PostKaro handles your accounts, content and local data.'),
    'terms': ('Terms of Service', 'The terms for using PostKaro and its social publishing features.'),
}

for slug, (title, description) in PAGES.items():
    source = (ROOT / 'content' / f'{slug}.md').read_text(encoding='utf-8')
    source = re.sub(r'\A---\n.*?\n---\n', '', source, count=1, flags=re.S).lstrip()
    source = re.sub(r'\A# [^\n]+\n', '', source, count=1).lstrip()
    source = source.replace('{{CONTACT_URL}}', CONTACT)
    if '{{' in source or '}}' in source:
        raise ValueError(f'Unresolved placeholder in {slug}')
    body = markdown.markdown(source, extensions=['tables', 'sane_lists', 'toc'])
    html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description)}">
  <meta name="theme-color" content="#12345b">
  <title>{escape(title)} | PostKaro</title>
  <link rel="canonical" href="{BASE}{slug}.html">
  <link rel="icon" href="assets/postkaro-icon.png" type="image/png">
  <link rel="stylesheet" href="style.css">
</head>
<body class="legal">
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header"><div class="header-inner">
    <a class="brand" href="./"><img src="assets/postkaro-icon.png" width="44" height="44" alt=""><span>PostKaro</span></a>
    <nav aria-label="Main navigation">
      <a href="./">Home</a>
      <a href="terms.html"{' aria-current="page"' if slug == 'terms' else ''}>Terms</a>
      <a href="privacy.html"{' aria-current="page"' if slug == 'privacy' else ''}>Privacy</a>
    </nav>
  </div></header>
  <main id="main" class="policy">
    <div class="page-heading"><h1>{escape(title)}</h1><p class="lede">{escape(description)}</p></div>
    <article class="policy-body" aria-label="{escape(title)}">{body}</article>
  </main>
  <footer class="site-footer"><div class="footer-inner">
    <p>PostKaro. Website maintained by Anas Lakhani.</p>
    <nav aria-label="Footer navigation"><a href="./">Home</a><a href="terms.html">Terms of Service</a><a href="privacy.html">Privacy Policy</a><a href="{CONTACT}">Contact</a></nav>
  </div></footer>
</body>
</html>
'''
    (ROOT / f'{slug}.html').write_text(html, encoding='utf-8')
    print(f'Rendered {slug}.html')
