# Mise à jour du site Rumonge Halisi

Racine du dépôt (à copier telle quelle) :
- `robots.txt`
- `sitemap.xml`   (retirez les lignes des pages qui n'existent pas)
- `404.html`

À intégrer dans les pages existantes :
- `head-snippets.html`  → dans le `<head>` de `index.html` (hreflang + JSON-LD). Répétez les 4 lignes hreflang sur chaque page, en changeant l'URL.
- `blocs-contenu.html`  → textes laïcité / ambition / valeurs en FR, EN, SW. Chaque bloc indique la page cible.
- `don-bloc.html`       → remplace le bloc « Comment donner » de `don.html` (et versions en-/sw-). Complétez tous les « À COMPLÉTER ».

Après publication :
1. Ouvrez https://rumongehalisi.github.io/sitemap.xml pour vérifier.
2. Déclarez le sitemap dans Google Search Console.
3. Testez le site sur https://pagespeed.web.dev
4. Faire relire la version swahili par un locuteur natif.

Pour appliquer : git add . && git commit -m "Mise à jour : laïcité, don, SEO" && git push
