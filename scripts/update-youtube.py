# YouTubeチャンネルの新しい動画（ショートはのぞく）を data/youtube.json に書く。
# 取れなかったときはファイルを変えない（前のまま表示される）。
import json, re, sys, urllib.request, urllib.parse
CHANNEL = 'https://www.youtube.com/@omega_5319/videos'
OUT = 'data/youtube.json'
UA = {'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'ja'}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read().decode('utf-8')

try:
    html = get(CHANNEL)
except Exception as e:
    print('チャンネルを読めませんでした:', e); sys.exit(0)
ids = []
for m in re.finditer(r'"videoId":"([\w-]{11})"', html):
    if m.group(1) not in ids: ids.append(m.group(1))
videos = []
for vid in ids[:3]:
    try:
        d = json.loads(get('https://www.youtube.com/oembed?format=json&url=' + urllib.parse.quote('https://youtu.be/' + vid)))
        videos.append({'id': vid, 'title': d['title']})
    except Exception as e:
        print('題名を取れませんでした:', vid, e)
if not videos:
    print('動画が見つかりませんでした。前のままにします。'); sys.exit(0)
try:
    old = json.load(open(OUT, encoding='utf-8')).get('videos')
except Exception:
    old = None
if old == videos:
    print('変わりなし'); sys.exit(0)
json.dump({'videos': videos}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('更新しました:', videos[0]['id'])
