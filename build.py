"""Builds index.html (the student's copy page) and site.html (the page itself) from src/page.html.  Run after every edit: python3 build.py"""
import hashlib, html, json, os, time
os.chdir(os.path.dirname(os.path.abspath(__file__)))
KEY = 'page.html'
old = json.load(open('version.json')) if os.path.exists('version.json') else {'fields': {}}
v = open('src/' + KEY, newline='', encoding='utf-8').read()
h = hashlib.sha256(v.encode()).hexdigest()[:12]
p = old['fields'].get(KEY)
at = 0 if p is None else p['at'] if p['h'] == h else int(time.time())   # 0 = never edited
out = (f'<div class="f" data-k="{KEY}" data-h="{h}" data-at="{at}"><div class="h"><b>Full page code</b><span>{round(len(v.encode())/1024)} KB</span><em></em>'
       f'<button type="button">Copy</button></div><textarea readonly dir="ltr">{html.escape(v)}</textarea></div>')
page = open('template.html', encoding='utf-8').read().replace('{{FIELDS}}', out)
ver = hashlib.sha256(page.encode()).hexdigest()[:12]
open('index.html', 'w', encoding='utf-8').write(page.replace('{{VERSION}}', ver))
open('site.html', 'w', encoding='utf-8', newline='').write(v)
json.dump({'version': ver, 'fields': {KEY: {'h': h, 'at': at}}}, open('version.json', 'w'), indent=1)
print(ver, 'changed' if p != {'h': h, 'at': at} else 'same')
