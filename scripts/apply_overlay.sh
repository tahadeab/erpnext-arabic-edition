#!/usr/bin/env bash
# Apply the ERPNext Arabic Edition overlay onto an existing frappe/erpnext checkout.
#
# Usage:
#   ./scripts/apply_overlay.sh /path/to/frappe-bench/apps/erpnext
#
# What it does:
#   1. Copies the Arabic overlay files (translation, Hijri calendar, payment gateways)
#      into the target ERPNext app.
#   2. Applies the small integration patches (hooks.py + pyproject.toml).
set -euo pipefail

TARGET="${1:-}"
if [ -z "$TARGET" ]; then
    echo "Usage: $0 /path/to/frappe-bench/apps/erpnext" >&2
    exit 1
fi

KIT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [ ! -d "$TARGET/erpnext" ]; then
    echo "Error: $TARGET does not look like an ERPNext app directory (missing erpnext/)." >&2
    exit 1
fi

echo "==> Copying Arabic overlay files into $TARGET/erpnext"
cp -r "$KIT_DIR/erpnext/." "$TARGET/erpnext/"

echo "==> Applying integration patches"
cd "$TARGET"
git apply "$KIT_DIR/patches/erpnext-hooks.patch"
git apply "$KIT_DIR/patches/pyproject.patch"

echo "==> Done. Next steps inside frappe-bench:"
echo "    bench setup requirements"
echo "    bench --site <site> migrate"
echo "    bench --site <site> execute erpnext.arabic_utils.setup_hijri_fields.setup"
echo "    bench build --app erpnext"
