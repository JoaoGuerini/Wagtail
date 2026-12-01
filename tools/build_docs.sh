#!/bin/sh
# Regenera toda a pasta docs/ a partir das fontes: o script do banco (docs/06-banco-de-dados/schema.sql),
# o export do board (gitlab.json) e os catálogos de wdata.py. Uso: sh build_docs.sh
set -e
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
"$PY" -I parse_sql.py ../docs/06-banco-de-dados/schema.sql schema.json
"$PY" -I diagrams.py schema.json ../docs
"$PY" -I gen_figs.py ../docs
"$PY" -I gen_docs.py ../docs
