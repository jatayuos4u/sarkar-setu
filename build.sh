#!/bin/sh
set -eu
cd "$(dirname "$0")"
output_dir=${1:-.}
mkdir -p "$output_dir"
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
pkg="$stage/package"
install -Dm644 packaging/control "$pkg/DEBIAN/control"
install -Dm755 packaging/preinst "$pkg/DEBIAN/preinst"
install -Dm755 packaging/postrm "$pkg/DEBIAN/postrm"
install -Dm755 packaging/sarkar-setu "$pkg/usr/bin/sarkar-setu"
install -Dm644 launcher.py "$pkg/usr/share/sarkar-setu/launcher.py"
install -m644 target-locales.json support-locales.json "$pkg/usr/share/sarkar-setu/"
install -Dm644 assets/sarkar-setu.html "$pkg/usr/share/sarkar-setu/assets/sarkar-setu.html"
install -Dm644 assets/sarkar-setu.svg "$pkg/usr/share/sarkar-setu/assets/sarkar-setu.svg"
install -Dm644 assets/sarkar-setu.svg "$pkg/usr/share/icons/hicolor/scalable/apps/org.jatayu.sarkar-setu.svg"
install -Dm644 packaging/org.jatayu.sarkar-setu.desktop "$pkg/usr/share/applications/org.jatayu.sarkar-setu.desktop"
install -Dm644 packaging/copyright "$pkg/usr/share/doc/sarkar-setu/copyright"
install -Dm644 UPSTREAM-ARTWORK-NOTICE.md "$pkg/usr/share/doc/sarkar-setu/UPSTREAM-ARTWORK-NOTICE.md"
version=$(sed -n 's/^Version: //p' packaging/control)
printf '%s\n' "$version" > "$pkg/usr/share/sarkar-setu/version.txt"
install -m644 LICENSE UPSTREAM-ARTWORK-NOTICE.md "$pkg/usr/share/sarkar-setu/"
gzip -n -9 -c packaging/changelog > "$pkg/usr/share/doc/sarkar-setu/changelog.Debian.gz"
(
    cd "$pkg"
    find usr -type f -print0 | sort -z | xargs -0 md5sum > DEBIAN/md5sums
)
dpkg-deb --root-owner-group --build "$pkg" "$output_dir/sarkar-setu_${version}_all.deb"
