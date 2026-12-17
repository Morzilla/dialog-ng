#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The files of this folder that go in the library (ngcatalogue.h, ngtext_p.h, the <language>.po) put in the two patches, in
place of the ones that are there; and the patches' counts of lines set right after a change made by hand. Called by
update.sh. --texts: prints the code the patch adds, for xgettext."""
import glob
import os
import re
import sys

here = os.path.dirname(os.path.abspath(__file__))
PATCHES = [os.path.join(here, "..", "dialog-ng.patch")] + sorted(glob.glob(os.path.join(here, "..", "packaging", "kio-patches", "*.patch")))
TARGET = "src/filewidgets/"


def sections(text):
    """The patch, one piece for each file: (name, lines)."""
    out = []
    for line in text.split("\n"):
        if line.startswith("diff "):
            out.append([line.split(" b/", 1)[1].strip(), [line]])
        else:
            out[-1][1].append(line)
    return out


def counted(lines):
    """The same lines with each hunk's header counted again."""
    out, shift, at = [], 0, 0
    while at < len(lines):
        head = re.match(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,\d+)? @@(.*)$", lines[at])
        if not head:
            out.append(lines[at])
            at += 1
            continue
        end = at + 1
        while end < len(lines) and not lines[end].startswith("@@ "):
            end += 1
        body = lines[at + 1:end]
        while body and body[-1] == "" and end == len(lines):  # (the end of the file)
            body.pop()
        old = sum(1 for l in body if not l.startswith(("+", "\\")))
        new = sum(1 for l in body if not l.startswith(("-", "\\")))
        start = int(head[1])
        out.append(f"@@ -{start},{old} +{start + shift if start else 1},{new} @@{head[4]}")
        out.extend(body)
        shift += new - old
        at = end
    return out


def added(name, path):
    content = open(path, encoding="utf-8").read().rstrip("\n").split("\n")
    return [name, [f"diff --git a/{name} b/{name}", "new file mode 100644", "--- /dev/null", f"+++ b/{name}", f"@@ -0,0 +1,{len(content)} @@"]
            + ["+" + line for line in content]]


if "--texts" in sys.argv:
    for name, lines in sections(open(PATCHES[0], encoding="utf-8").read()):
        if name.endswith((".cpp", ".h")):
            print("\n".join(line[1:] for line in lines if line.startswith("+") and not line.startswith("+++ ")))
    sys.exit()
ours = {TARGET + "ngcatalogue.h": "ngcatalogue.h", TARGET + "ngtext_p.h": "ngtext_p.h"}
for po in sorted(glob.glob(os.path.join(here, "*.po"))):
    ours[TARGET + "ng-po/" + os.path.basename(po)] = os.path.basename(po)
for patch in PATCHES:
    before = open(patch, encoding="utf-8").read()
    pieces = [piece for piece in sections(before) if piece[0] not in ours and not piece[0].startswith(TARGET + "ng-po/")]
    pieces += [added(name, os.path.join(here, file)) for name, file in ours.items()]
    lines = []
    for name, piece in pieces:
        while piece and piece[-1] == "":
            piece = piece[:-1]
        lines += counted(piece)
    after = "\n".join(lines) + "\n"
    if after != before:
        # (written beside it and put in its place whole: the patch may hold changes that are nowhere else yet)
        with open(patch + ".new", "w", encoding="utf-8") as new:
            new.write(after)
        os.replace(patch + ".new", patch)
        print("brought up to date:", os.path.relpath(patch, os.path.join(here, "..")))
