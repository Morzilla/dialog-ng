#!/bin/bash
# SPDX-License-Identifier: CC0-1.0
# The texts of Dialog NG to translate: read from the patch into po/dialog-ng.pot, and every po/<language>.po brought up to date with
# them (what was translated is kept).
#   update.sh            after changing texts in the code
#   update.sh ru         the same, and starts the Russian file if there is none
#   update.sh --check    changes nothing: tells how much of each language is translated, and checks the files
set -euo pipefail
NAME=dialog-ng
KEYWORDS=(-kngTr:1 -kngTrc:1c,2 -kngTrn:2,3 -kngPlural:2,3 -kNG_TEXT:1)
cd "$(dirname "$0")/.."
if [ "${1:-}" != --check ]; then
    new=$(mktemp)
    python3 po/patches.py --texts | xgettext - --from-code=UTF-8 --language=C++ --qt -k "${KEYWORDS[@]}" --no-wrap \
        --package-name="$NAME" --msgid-bugs-address="https://github.com/Morzilla/$NAME/issues" --output="$new"
    if ! [ -f "po/$NAME.pot" ] || ! diff -q <(grep -v '^"POT-Creation-Date' "po/$NAME.pot") <(grep -v '^"POT-Creation-Date' "$new") >/dev/null; then
        cp "$new" "po/$NAME.pot" # (a new date alone is no change)
    fi
    rm -f "$new"
    if [ -n "${1:-}" ] && ! [ -f "po/$1.po" ]; then
        msginit --no-translator --no-wrap --locale="$1.UTF-8" --input="po/$NAME.pot" --output-file="po/$1.po" 2>/dev/null
        echo "started po/$1.po"
    fi
fi
for po in po/*.po; do
    [ -f "$po" ] || continue
    [ "${1:-}" = --check ] || msgmerge --quiet --update --backup=none --no-wrap --no-fuzzy-matching "$po" "po/$NAME.pot"
    printf '%s: ' "$po"
    LC_ALL=C msgfmt --check --statistics --output-file=/dev/null "$po" 2>&1
done
# the languages go in the library: the copy in the patches
[ "${1:-}" = --check ] || python3 po/patches.py
