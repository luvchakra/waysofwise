#!/usr/bin/env bash
# Signs the Play Store bundle with the upload key:  tv-app/sign.sh app-release.aab signed.aab KEY_DIR
# KEY_DIR holds upload.jks and password.txt. They must never be in this repo.
set -euo pipefail
in=$1 out=$2 dir=$3
jarsigner -keystore "$dir/upload.jks" -storepass:file "$dir/password.txt" -sigalg SHA256withRSA -digestalg SHA-256 -signedjar "$out" "$in" upload >/dev/null
jarsigner -verify "$out" | grep -q 'jar verified' && echo "signed: $out"
