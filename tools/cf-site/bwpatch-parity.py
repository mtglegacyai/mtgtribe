"""Add Parity Arbitrage after PRENET in the Bitcoin Wealth guide's More From MTG menu (MTG, 15 Dec 2026). python3 bwpatch.py FILE..."""
import re, sys
PR = re.compile(r'(<a class="snav ext" href="https://mtgtribe.com/prenet/what-is-prenet/"[^>]*>.*?</a>)', re.S)
PA = ('<a class="snav ext" href="https://mtgtribe.com/parity/" target="_blank" rel="noopener"><span class="si"><svg class="ic" aria-hidden="true" focusable="false">'
      '<use href="#i-scan-search"/></svg></span><span class="stx"><b>Parity Arbitrage</b><small>AI arbitrage, by invitation</small></span>'
      '<svg class="ic xl" aria-hidden="true" focusable="false"><use href="#i-external-link"/></svg><span class="sr">(opens in a new tab)</span></a>')
n = 0
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    if 'mtgtribe.com/parity/' in s or not PR.search(s): continue
    assert 'id="i-scan-search"' in s, f
    s, k = PR.subn(lambda m: m.group(1) + PA, s, count=1)
    open(f, 'w', encoding='utf-8').write(s); n += k
print('patched', n)
