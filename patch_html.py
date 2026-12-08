# Ajoute logo, icône et image de partage dans chaque page (lancé automatiquement, puis supprimé)
import glob, re
SITE = "https://riamopodcasts.pages.dev"
for f in glob.glob("*.html"):
    s = old = open(f, encoding="utf-8").read()
    s = re.sub(r'<a class="brand" href="/">(?:<img[^>]*>)?[^<]*Riamo Podcasts</a>',
               '<a class="brand" href="/"><img class="mark" src="/logo.svg" width="36" height="36" alt="">Riamo Podcasts</a>', s)
    s = re.sub(r'<link rel="icon" href="[^"]*">', '<link rel="icon" href="/logo.svg" type="image/svg+xml">', s, count=1)
    if "apple-touch-icon" not in s:
        s = s.replace('<link rel="stylesheet" href="/style.css">',
                      '<link rel="stylesheet" href="/style.css">\n<link rel="apple-touch-icon" href="/logo.png">', 1)
    if "og:image" not in s and "</head>" in s:
        s = s.replace("</head>", '<meta property="og:image" content="%s/og-image.png">\n</head>' % SITE, 1)
        s = s.replace('<meta name="twitter:card" content="summary">', '<meta name="twitter:card" content="summary_large_image">')
    if s != old:
        open(f, "w", encoding="utf-8").write(s); print("page mise à jour :", f)
