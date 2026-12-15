#!/usr/bin/env bash
# User-local install; no sudo, no silent PATH replacement, no claim of native runtime.
set -euo pipefail
SRC="$(cd -- "$(dirname -- "$0")/.." && pwd -P)"
DEST="${ARAB_INSTALL_DIR:-$HOME/.local/share/arab-lang}"
LINKS="${ARAB_BIN_DIR:-$HOME/.local/bin}"
WITH_VSCODE=0
if [[ "${1:-}" == "--with-vscode" ]]; then WITH_VSCODE=1; shift; fi
[[ $# == 0 ]] || { echo 'الاستخدام: install.sh [--with-vscode]' >&2; exit 2; }
mkdir -p "$(dirname "$DEST")" "$LINKS"
DEST="$(realpath -m "$DEST")"
case "$DEST/" in "$SRC/"*) echo 'وجهة التثبيت لا يجوز أن تكون داخل المصدر.' >&2; exit 1;; esac
for name in arab عرب; do
 if [[ -e "$LINKS/$name" || -L "$LINKS/$name" ]]; then
  [[ -L "$LINKS/$name" && "$(readlink "$LINKS/$name")" == "$DEST/bin/arab" ]] || { echo "أمر آخر موجود ولن يُستبدل: $LINKS/$name" >&2; exit 1; }
 fi
done
STAGE="$(mktemp -d "$(dirname "$DEST")/.arab-stage.XXXXXX")"
trap 'rm -rf -- "$STAGE"' EXIT
# Explicit installation allowlist; archived originals and reports are not installed.
for item in arab arab.py bin runtime requirements.txt docs examples LICENSE release; do
 [[ ! -e "$SRC/$item" ]] || cp -a "$SRC/$item" "$STAGE/"
done
find "$STAGE" -type d -name __pycache__ -prune -exec rm -rf {} +
chmod +x "$STAGE/bin/arab" "$STAGE/bin/عرب"
"$STAGE/bin/arab" اعرض الإصدار
[[ ! -e "$DEST.previous" ]] || { echo 'توجد نسخة سابقة محفوظة في .previous؛ انقلها قبل التحديث.' >&2; exit 1; }
if [[ -e "$DEST" ]]; then mv -- "$DEST" "$DEST.previous"; fi
mv -- "$STAGE" "$DEST"
printf '1.1.7-preview\n' > "$DEST/.arab-installed"
for name in arab عرب; do
 if [[ -e "$LINKS/$name" && ! -L "$LINKS/$name" ]]; then echo "الأمر موجود ولن يُستبدل: $LINKS/$name" >&2; exit 1; fi
 ln -sfn "$DEST/bin/arab" "$LINKS/$name"
done
"$LINKS/arab" اعرض الإصدار
if [[ $WITH_VSCODE == 1 ]]; then
 command -v code >/dev/null || { echo 'تم تثبيت المحرك؛ code غير موجود فلم تثبت الإضافة.' >&2; exit 1; }
 VSIX="$DEST/release/ARAB-Language-Latest.vsix"
 [[ -f "$VSIX" ]] || { echo 'لم يوجد VSIX؛ لم تثبت الإضافة.' >&2; exit 1; }
 code --install-extension "$VSIX"
fi
printf 'تم التثبيت في: %s\n' "$DEST"
printf 'أضف هذا المجلد إلى PATH إن لم يكن موجوداً: %s\n' "$LINKS"
echo 'هذا مرشح بمحرك CPython؛ ليس إصداراً مستقلاً أو معتمداً لكل الأنظمة.'
