#!/bin/sh
set -e
cd "$(dirname "$0")"
tectonic -X compile --keep-logs --keep-intermediates main.tex
