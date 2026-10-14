#!/usr/bin/env bash
# H01 Stage C: the owner's fetch script. It reads a list of "URL DESTINATION" lines
# (python -m scripts.h01_stage_c list oisst|merra2) and downloads each file that is
# not retained yet. It is run by the owner; an AI never runs it with a credential.
#
#   scripts/h01_stage_c_fetch.sh open LIST [JOBS]        OISST (public, no credential)
#   scripts/h01_stage_c_fetch.sh earthdata LIST [JOBS]   MERRA-2 (reads EARTH_DATA_TOKEN)
#
# Each file goes to DESTINATION.part. It must be non-empty and start with a NetCDF or
# HDF5 signature (an empty reply or a login page is refused), and is then made read-only
# and renamed, so a file at its final name is always a complete data file. A destination
# that exists is never touched; to fetch a bad file again, delete it and run the script
# again. A failed download leaves no file at its final name and makes the script exit
# non-zero. The token is passed to curl through a pipe, so it is neither printed nor on
# the command line, and only to https://data.gesdisc.earthdata.nasa.gov/.
#
# Every retained file adds one line "DESTINATION START END" (UTC, from this computer's
# clock) to LIST.log (or $STAGE_C_LOG): the request and response times section 4 records.
# A file fetched again has two lines; the last one counts.
#
# Tests set STAGE_C_PROTO and STAGE_C_ALLOW to use file:// URLs; the owner never does.
set -euo pipefail

PROTO=${STAGE_C_PROTO:-=https}
ALLOW=${STAGE_C_ALLOW:-https://data.gesdisc.earthdata.nasa.gov/}

# The first four bytes of a NetCDF-4 (HDF5) or classic NetCDF file.
is_netcdf() {
  case "$(head -c 4 "$1" | od -An -tx1 | tr -d ' \n')" in
    89484446 | 43444601 | 43444602) return 0 ;;
    *) return 1 ;;
  esac
}

fetch_one() {
  local mode=$1 url=$2 dest=$3 part start end
  [ -e "$dest" ] && return 0
  if [ "$mode" = earthdata ]; then
    case "$url" in
      "$ALLOW"*) ;;
      *) echo "refusing $url: the token goes only to $ALLOW" >&2; return 1 ;;
    esac
  fi
  mkdir -p "$(dirname "$dest")"
  part="$dest.part"
  rm -f "$part"
  start=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  local common=(-q -fsSL --retry 3 --connect-timeout 30 --speed-limit 100000 --speed-time 120
    --proto "$PROTO" --proto-redir "$PROTO")
  if [ "$mode" = earthdata ]; then
    curl "${common[@]}" -H @<(printf 'Authorization: Bearer %s\n' "$EARTH_DATA_TOKEN") \
      -o "$part" "$url"
  else
    curl "${common[@]}" -o "$part" "$url"
  fi
  if [ ! -s "$part" ] || ! is_netcdf "$part"; then
    rm -f "$part"
    echo "refusing $url: the reply is empty or not a NetCDF/HDF5 file" >&2
    return 1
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
case "$jobs" in
  [1-9] | 1[0-6]) ;;
  *) echo "JOBS must be 1 to 16: $jobs" >&2; exit 2 ;;
esac
export EARTH_DATA_TOKEN="${EARTH_DATA_TOKEN:-}"
export STAGE_C_LOG="${STAGE_C_LOG:-$list.log}"
export STAGE_C_PROTO="$PROTO" STAGE_C_ALLOW="$ALLOW"
self=$(cd "$(dirname "$0")" && pwd)/$(basename "$0")
xargs -P "$jobs" -n 2 "$self" --one "$mode" < "$list"
