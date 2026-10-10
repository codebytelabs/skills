#!/usr/bin/env bash
# Batch RDAP availability screening via rdap.org
# Usage: rdap-check.sh domain1.com domain2.io ...
# Exit 0 always; prints AVAIL|taken|?CODE per domain
set -u
if [[ $# -lt 1 ]]; then
  echo "Usage: $0 domain1.com [domain2.io ...]" >&2
  exit 2
fi

check_one() {
  local d="$1"
  local c
  c=$(curl -sL -o /dev/null -w "%{http_code}" "https://rdap.org/domain/${d}" --max-time 8 2>/dev/null || echo "000")
  case "$c" in
    404) printf 'AVAIL  %s\n' "$d" ;;
    200) printf 'taken  %s\n' "$d" ;;
    *)   printf '?%-5s %s\n' "$c" "$d" ;;
  esac
}

# Parallel-ish: up to 4 at a time
pids=()
for d in "$@"; do
  check_one "$d" &
  pids+=($!)
  if ((${#pids[@]} >= 4)); then
    wait "${pids[0]}"
    pids=("${pids[@]:1}")
  fi
done
wait
