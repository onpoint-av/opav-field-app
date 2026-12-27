"""Build the GitHub Pages crew page (opav-field-app/index.html) from the Apps Script Index.html.
Same screens; only two lines differ: the join code comes from the address bar, and calls go to the
crew deployment's doPost instead of google.script.run."""
import sys
BACKEND = 'https://script.google.com/macros/s/AKfycbzJp_W5xTtDmd2zgCMAC10aa3Jjr3WDbBEb7johzgJ278j-JHliLh0Djxei5mZP7Q2iAA/exec'
src = open(sys.argv[1]).read()
def rep(a, b):
    global src
    assert src.count(a) == 1, a[:60]
    src = src.replace(a, b)
rep("const JOIN = <?!= JSON.stringify(joinCode) ?>;",
    "const JOIN = (new URLSearchParams(location.search).get('join') || '').replace(/[^A-Za-z0-9]/g, '').slice(0, 32);")
rep("const api = (fn, ...args) => new Promise((res, rej) => google.script.run.withSuccessHandler(res).withFailureHandler(rej).appCall(fn, CREW, args));",
    "const BACKEND = '" + BACKEND + "';\n"
    "const api = (fn, ...args) => fetch(BACKEND, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ fn, auth: CREW, args }) })\n"
    "  .then(r => { if (!r.ok) throw new Error('The app server did not answer (' + r.status + '). Try again.'); return r.json(); })\n"
    "  .then(j => { if (j && j.err) throw new Error(j.err); return j ? j.res : undefined; });")
assert '<?' not in src, 'template tag left'
# Clean the address bar once the join code is saved, so a shared screenshot doesn't show it.
rep("if (CREW) saveCrew();", "if (CREW) saveCrew();\nif (JOIN && history.replaceState) { try { history.replaceState(null, '', location.pathname); } catch(e) {} }")
open(sys.argv[2], 'w').write(src)
print('built', sys.argv[2], len(src))
