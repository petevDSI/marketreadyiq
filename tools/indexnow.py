# Tells Bing, Yandex and other IndexNow search engines about every page in sitemap.xml.
# Run by .github/workflows/indexnow.yml after each change to main; can also be run by hand:  python3 tools/indexnow.py
# The key file /09d4d375b79d198a295d975cc44496c2.txt at the site root proves the site owns this key. Do not delete it.
import json, re, urllib.request, os
KEY = '09d4d375b79d198a295d975cc44496c2'
HOST = 'marketreadyiq.com'
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
urls = re.findall(r'<loc>([^<]+)</loc>', open(os.path.join(root, 'sitemap.xml'), encoding='utf-8').read())
body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': 'https://%s/%s.txt' % (HOST, KEY), 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
with urllib.request.urlopen(req, timeout=30) as r:
    print('IndexNow:', r.status, 'for', len(urls), 'URLs')
