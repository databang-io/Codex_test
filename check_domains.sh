#!/bin/bash
# ============================================================================
# LEGALTECH BRAND NAME DOMAIN CHECKER
# Run locally: bash check_domains.sh
# Requires: curl, internet access
# Checks .com (Verisign RDAP) and .be (DNS.be RDAP)
# ============================================================================

set -euo pipefail

NAMES=(
  themos arkhe dikaia praxis kleos eunoia sotira thaleia phoros nomos
  vindar aequo claro tutela firmio nexara resolu pactum candeo salvor
  trygg vordr briga fyrd skjald taran ailm danu runa freyr
  nyaya dharva raksha satva moksha kshema davar rashn mitra bodhi
  pravda zakon mirno sloga volya
  litigon solvea juriva clareo aegis lexora pacifex remida validis quieto
  nordia fundara kreddo ombudar themara
)

printf "\n%-12s %-10s %-10s\n" "NOM" ".COM" ".BE"
printf "%-12s %-10s %-10s\n" "---" "----" "---"

for name in "${NAMES[@]}"; do
  # Check .com
  com_code=$(curl -s -o /dev/null -w "%{http_code}" \
    -H "Accept: application/rdap+json" \
    "https://rdap.verisign.com/com/v1/domain/${name}.com" 2>/dev/null || echo "err")

  if [[ "$com_code" == "404" ]]; then
    com_status="LIBRE"
  elif [[ "$com_code" == "200" ]]; then
    com_status="pris"
  else
    com_status="err($com_code)"
  fi

  sleep 0.5

  # Check .be
  be_code=$(curl -s -o /dev/null -w "%{http_code}" \
    -H "Accept: application/rdap+json" \
    "https://rdap.dns.be/domain/${name}.be" 2>/dev/null || echo "err")

  if [[ "$be_code" == "404" ]]; then
    be_status="LIBRE"
  elif [[ "$be_code" == "200" ]]; then
    be_status="pris"
  else
    be_status="err($be_code)"
  fi

  sleep 0.5

  # Color output
  com_display="$com_status"
  be_display="$be_status"
  [[ "$com_status" == "LIBRE" ]] && com_display=$'\033[32mLIBRE\033[0m'
  [[ "$be_status" == "LIBRE" ]] && be_display=$'\033[32mLIBRE\033[0m'

  printf "%-12s %-10b %-10b\n" "$name" "$com_display" "$be_display"
done

echo ""
echo "Done! Domains marked LIBRE are available for registration."
