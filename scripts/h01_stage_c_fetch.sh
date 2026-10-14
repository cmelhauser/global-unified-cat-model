#!/usr/bin/env bash
# H01 Stage C: the owner's fetch script. It reads a list of "URL DESTINATION" lines
# (python -m scripts.h01_stage_c list oisst|merra2) and downloads each file that is
# not retained yet. It is run by the owner; an AI never runs it with a credential.
#
#   scripts/h01_stage_c_fetch.sh open LIST [JOBS]        OISST (public, no credential)
#   scripts/h01_stage_c_fetch.sh earthdata LIST [JOBS]   MERRA-2 (reads EARTH_DATA_TOKEN)
#
# Each file goes to DESTINATION.part, is made read-only, then renamed, so a file at its
# final name is always complete. A destination that exists is never touched. The token is
# only ever passed to curl as a header; it is never printed. A failed download leaves no
# file at its final name and makes the script exit non-zero; run it again to resume.
#
# Every retained file adds one line "DESTINATION START END" (UTC, from this computer's
# clock) to LIST.log (or $STAGE_C_LOG): the request and response times section 4 records.
set -euo pipefail

fetch_one() {
  local mode=$1 url=$2 dest=$3 part start end
  [ -e "$dest" ] && return 0
  mkdir -p "$(dirname "$dest")"
  part="$dest.part"
  rm -f "$part"
  start=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  if [ "$mode" = earthdata ]; then
    curl -fsSL --retry 3 -H "Authorization: Bearer ${EARTH_DATA_TOKEN}" -o "$part" "$url"
  else
    curl -fsSL --retry 3 -o "$part" "$url"
  fi
  end=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  chmod 0400 "$part"
  mv -n "$part" "$dest"
  printf '%s %s %s\n' "$dest" "$start" "$end" >> "$STAGE_C_LOG"
  echo "retained $dest"
}

if [ "${1:-}" = "--one" ]; then
  shift
  fetch_one "$@"
  exit 0
fi

mode=${1:-}
list=${2:-}
jobs=${3:-4}
case "$mode" in
  open) ;;
  earthdata) : "${EARTH_DATA_TOKEN:?EARTH_DATA_TOKEN is not set}" ;;
  *) echo "usage: $0 open|earthdata LIST [JOBS]" >&2; exit 2 ;;
esac
[ -f "$list" ] || { echo "no such list: $list" >&2; exit 2; }
export EARTH_DATA_TOKEN="${EARTH_DATA_TOKEN:-}"
export STAGE_C_LOG="${STAGE_C_LOG:-$list.log}"
self=$(cd "$(dirname "$0")" && pwd)/$(basename "$0")
xargs -P "$jobs" -n 2 "$self" --one "$mode" < "$list"
