import json, urllib.request, urllib.error
BASE='http://127.0.0.1:8766'
def call(path,data=None):
    request=urllib.request.Request(BASE+path,data=json.dumps(data).encode() if data is not None else None,headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(request,timeout=3) as response: return response.read()
assert b'/app.js' in call('/')
assert b'fetch' in call('/app.js')
assert b'border-collapse' in call('/style.css')
stock=json.loads(call('/api/stock')); assert stock[0]['name']=='أقلام'
try:
    call('/api/stock',{'id':1,'quantity':-1});raise AssertionError('Invalid quantity accepted')
except urllib.error.HTTPError as e: assert e.code==400
try:
    call('/api/stock',{'id':1,'quantity':1});assert json.loads(call('/api/stock'))[0]['reorder']==4
finally:
    call('/api/stock',{'id':1,'quantity':stock[0]['quantity']})
print('PASS: HTML/CSS/JS, API, invalid quantity rejected, SQLite update and C calculation')
