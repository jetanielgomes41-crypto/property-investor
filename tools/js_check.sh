#!/bin/sh
# Syntax check of the page script: a single typo stops the whole screen, so it runs before every build.
cd "$(dirname "$0")/.." && python3 - <<'PY'
import re
s = open("templates/index.html", encoding="utf-8").read()
open("/tmp/_page_check.js", "w").write("\n".join(re.findall(r"<script>(.*?)</script>", s, re.S)))
PY
python3 -c "import jinja2; jinja2.Environment(loader=jinja2.FileSystemLoader('templates')).get_template('index.html')" || { echo "the page template does not load (a {# in the CSS or the script starts a template comment)"; exit 1; }
node --check /tmp/_page_check.js && node --check static/i18n.js && echo "page script OK"
