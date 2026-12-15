#!/usr/bin/env bash
set -euo pipefail
DEST="${ARAB_INSTALL_DIR:-$HOME/.local/share/arab-lang}"
LINKS="${ARAB_BIN_DIR:-$HOME/.local/bin}"
[[ -f "$DEST/.arab-installed" ]] || { echo 'لا توجد علامة تثبيت عرب؛ لن يُحذف المجلد.' >&2; exit 1; }
for name in arab عرب; do
 if [[ -L "$LINKS/$name" && "$(readlink "$LINKS/$name")" == "$DEST/bin/arab" ]]; then rm -- "$LINKS/$name"; fi
done
rm -rf -- "$DEST"
echo 'أزيل التثبيت الحالي. بيانات المكتبات ~/.عرب والنسخة .previous لم تُحذف. أزل VSIX من VS Code إذا رغبت.'
