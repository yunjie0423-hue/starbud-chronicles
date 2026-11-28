#!/usr/bin/env python3
"""The display face (jf open 粉圓, SIL OFL) cut down to the characters the pages use. Run after build.py.
    python3 tools_subset.py /path/to/jf-openhuninn-2.1.ttf
"""
import glob, os, re, subprocess, sys
root = os.path.dirname(os.path.abspath(__file__))
txt = set()
for f in glob.glob(root + '/*.html') + glob.glob(root + '/en/*.html'):
    t = re.sub(r'<script.*?</script>', '', open(f, encoding='utf-8').read(), flags=re.S)
    txt |= set(re.sub(r'<[^>]+>', '', t))
txt |= set('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz.,:;!?()[]「」《》、。，：；！？（）｜—-+&\'"‹›©% ')
open('/tmp/chars.txt', 'w', encoding='utf-8').write(''.join(sorted(txt)))
subprocess.run(['pyftsubset', sys.argv[1], '--text-file=/tmp/chars.txt', '--flavor=woff2', '--output-file=' + root + '/assets/huninn-subset.woff2', '--layout-features=*'], check=True)
print(len(txt), 'characters,', os.path.getsize(root + '/assets/huninn-subset.woff2') // 1024, 'KB')
