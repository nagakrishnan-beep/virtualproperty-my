#!/usr/bin/env bash
# Checks that virtualproperty.my is up and serving the current release.
# Used by the deploy and the daily monitor workflows; also safe to run by hand:
#   bash scripts/check-live.sh
# Exits non-zero if any check fails, so a failed run shows a red cross in
# GitHub Actions and GitHub emails the repository owner.

set -u
SITE="${SITE:-https://virtualproperty.my}"
fail=0

code() { curl -s -o /dev/null -w "%{http_code}" --max-time 20 "$1"; }

expect() {  # expect <path> <status> <what it means>
  local got
  got=$(code "$SITE$1")
  if [ "$got" = "$2" ]; then
    printf 'OK    %-40s %s\n' "$1" "$got"
  else
    printf 'FAIL  %-40s got %s, expected %s (%s)\n' "$1" "$got" "$2" "$3"
    echo "::error::$1 returned $got, expected $2: $3"
    fail=1
  fi
}

echo "Checking $SITE"

# Pages that must load
expect "/"                                   200 "homepage is down"
expect "/insights/"                          200 "insights hub is down"
expect "/virtual-site-visits/"               200 "article is down"
expect "/property-sales-technology-trends/"  200 "article is down"
expect "/property-agent-technology/"         200 "article is down"
expect "/contact/"                           200 "contact page is down"
expect "/services/" 200 "service page missing"
expect "/services/virtual-show-unit/" 200 "service page missing"
expect "/services/matterport-virtual-tour/" 200 "service page missing"
expect "/services/360-virtual-tour/" 200 "service page missing"
expect "/services/3d-rendering/" 200 "service page missing"
expect "/sitemap.xml"                        200 "sitemap missing"
expect "/robots.txt"                         200 "robots.txt missing"
expect "/llms.txt"                           200 "llms.txt missing: release not uploaded"
expect "/pricing.md"                         200 "pricing.md missing: release not uploaded"
expect "/360tour/royallexis/"                200 "Royal Lexis tour folder missing: was 360tour/ deleted?"

# Old and spam URLs must be gone (410). A 200 or 404 here usually means
# .htaccess is missing from public_html.
expect "/for-sale/"                          410 ".htaccess missing or outdated"
expect "/property-city/selangor/"            410 ".htaccess missing or outdated"
expect "/godbc/monitor-check"                410 ".htaccess missing or outdated"
expect "/wp-login.php"                       410 ".htaccess missing or outdated"

# Unknown pages must be a real 404, not a soft 404
expect "/monitor-check-does-not-exist/"      404 "custom 404 not working"

# Redirects to the canonical address. Hostinger may enforce HTTPS at the
# edge before Apache .htaccess can remove www, so accept either a direct
# canonical redirect or the two permanent redirects in that order.
w=$(curl -s -o /dev/null -w "%{http_code} %{redirect_url}" --max-time 20 "http://www.virtualproperty.my/")
case "$w" in
  301\ https://virtualproperty.my/*)
    printf 'OK    %-40s %s\n' "http://www → https" "$w"
    ;;
  301\ https://www.virtualproperty.my/*)
    www=$(curl -s -o /dev/null -w "%{http_code} %{redirect_url}" --max-time 20 "https://www.virtualproperty.my/")
    case "$www" in
      301\ https://virtualproperty.my/*) printf 'OK    %-40s %s → %s\n' "http://www → canonical" "$w" "$www" ;;
      *) echo "FAIL  https://www → canonical: got '$www'"; echo "::error::https://www.virtualproperty.my/ should 301 to https://virtualproperty.my/"; fail=1 ;;
    esac
    ;;
  *)
    echo "FAIL  http://www → https: got '$w'"
    echo "::error::http://www.virtualproperty.my/ should permanently redirect to https://virtualproperty.my/"
    fail=1
    ;;
esac

# The current release is live (homepage lists the property + commercial sectors)
if curl -s --max-time 20 "$SITE/" | grep -qi "sales galleries"; then
  echo "OK    homepage copy is the current release"
else
  echo "FAIL  homepage copy is old (no 'sales galleries')"
  echo "::error::Homepage still shows the old copy: the latest release has not been uploaded."
  fail=1
fi

[ "$fail" = 0 ] && echo "All checks passed." || echo "Some checks failed."
exit "$fail"
