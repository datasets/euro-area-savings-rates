#!/usr/bin/env python3
"""What banks in each euro area country pay on household savings, monthly since 2003, from the European Central Bank's
bank interest rate statistics (MIR). Standard library only.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://data-api.ecb.europa.eu/service/data/MIR/M..B.{}?format=csvdata&startPeriod=2003-01'
RAW = ROOT / 'archive' / 'mir-series.csv.gz'
# column: (key of the ECB series after the country, how its title starts)
SERIES = {'easy_access_pct': ('L21.A.R.A.2250.EUR.N', 'Bank interest rates on overnight deposits from households'),
          'fixed_up_to_1_year_pct': ('L22.F.R.A.2250.EUR.N', 'Bank interest rates on deposits from households with agreed maturity of up to one year'),
          'notice_up_to_3_months_pct': ('L23.D.R.A.2250.EUR.N', 'Bank interest rates on deposits redeemable at notice of up to three months')}
COUNTRY = {'U2': 'Euro area', 'AT': 'Austria', 'BE': 'Belgium', 'BG': 'Bulgaria', 'HR': 'Croatia', 'CY': 'Cyprus', 'EE': 'Estonia', 'FI': 'Finland', 'FR': 'France', 'DE': 'Germany', 'GR': 'Greece', 'IE': 'Ireland', 'IT': 'Italy', 'LV': 'Latvia', 'LT': 'Lithuania', 'LU': 'Luxembourg', 'MT': 'Malta', 'NL': 'Netherlands', 'PT': 'Portugal', 'SK': 'Slovakia', 'SI': 'Slovenia', 'ES': 'Spain'}
def fetch(url):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'DataHub (+https://datahub.io)'}), timeout=180).read()
        except OSError:
            if i == 4: raise
            time.sleep(15 * (i + 1))
if '--offline' not in sys.argv:
    t = io.StringIO(); w = csv.writer(t, lineterminator='\n'); w.writerow(['column', 'country_code', 'month', 'value'])
    for c, (key, title) in SERIES.items():
        for r in csv.DictReader(io.StringIO(fetch(URL.format(key)).decode('utf-8-sig'))):
            assert r['KEY'] == f"MIR.M.{r['REF_AREA']}.B.{key}" and r['UNIT'] == 'PCPA' and r['UNIT_MULT'] == '0', ('series changed', r['KEY'], r['UNIT'])
            if r['REF_AREA'] == 'U2': assert r['TITLE'].lower().startswith(title.lower()), ('series now says something else', r['TITLE'])
            if r['OBS_VALUE'] not in ('', 'NaN'): w.writerow([c, r['REF_AREA'], r['TIME_PERIOD'], r['OBS_VALUE']])
        time.sleep(1)
    RAW.parent.mkdir(exist_ok=True); RAW.write_bytes(gzip.compress(t.getvalue().encode(), 9, mtime=0))
V = {}
for r in csv.DictReader(io.StringIO(gzip.decompress(RAW.read_bytes()).decode())):
    k = r['column'], r['country_code'], r['month']; assert k not in V, ('twice', k); V[k] = float(r['value']); assert -1 < V[k] < 15, ('implausible', k, V[k])
assert {a for _, a, _ in V} == set(COUNTRY), ('countries changed: a new member needs a name', {a for _, a, _ in V} ^ set(COUNTRY))
months = sorted({m for *_, m in V}); n = lambda m: int(m[:4]) * 12 + int(m[5:])
assert months[0] == '2003-01' and all(n(b) - n(a) == 1 for a, b in zip(months, months[1:])) and len(months) >= 286
if '--offline' not in sys.argv: assert datetime.date.today().year * 12 + datetime.date.today().month - n(months[-1]) <= 4, ('source has stopped', months[-1])
for m in months:   # the euro area average must be there and lie among its members
    for c in SERIES:
        u, s = V.get((c, 'U2', m)), [V[c, a, m] for a in COUNTRY if a != 'U2' and (c, a, m) in V]; assert u is not None and min(s) - .06 <= u <= max(s) + .06, ('euro area average missing or outside its members', c, m, u)
rows = [{'month': m + '-01', 'country': COUNTRY[a], 'country_code': a, **{c: f'{V[c, a, m]:.2f}'.replace('-0.00', '0.00') if (c, a, m) in V else '' for c in SERIES}} for m in months for a in COUNTRY if any((c, a, m) in V for c in SERIES)]
newest = [r for r in rows if r['month'] == months[-1] + '-01']; assert sum(r['fixed_up_to_1_year_pct'] != '' for r in newest) >= 20, 'fewer than 20 countries in the newest month'
with open(ROOT / 'data' / 'monthly.csv', 'w', newline='') as h: w = csv.DictWriter(h, list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(rows), 'rows to', months[-1], rows[-22])
