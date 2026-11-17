#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/latex"
tectonic -X compile --keep-logs --keep-intermediates main.tex
cp -f main.pdf ../paper10_v8.pdf
echo "OK: latex/main.pdf and paper10_v8.pdf"
pdfinfo main.pdf | grep Pages
