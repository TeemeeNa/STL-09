import subprocess, io, sys, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

catcher = """<script>
window.__errs = [];
window.addEventListener('error', function(e) {
  window.__errs.push(e.message + ' @ ' + e.lineno + ':' + e.colno);
});
</script>"""

footer = """<div id="__diag" style="display:none"></div>
<script>
window.addEventListener('load', function() {
  document.getElementById('__diag').textContent = 'ERRS=' + JSON.stringify(window.__errs);
});
</script>"""

test_html = html.replace('<head>', '<head>' + catcher, 1).replace('</body>', footer + '</body>', 1)
p = os.path.abspath('scratch/diag_test.html')
with open(p, 'w', encoding='utf-8') as f:
    f.write(test_html)

cmd = [
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    '--headless', '--disable-gpu', '--dump-dom',
    'file:///' + p.replace('\\', '/')
]
res = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='ignore')
dom = res.stdout
idx = dom.find('id="__diag"')
print('DIAG:', dom[idx:idx+300] if idx != -1 else 'NOT FOUND')
print('leaflet-interactive count:', dom.count('leaflet-interactive'))
idx_sb = dom.find('id="sidebar-content"')
print('sidebar-content snippet:', dom[idx_sb:idx_sb+300] if idx_sb != -1 else 'NOT FOUND')
