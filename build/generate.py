"""Redraws the profile from live GitHub data.

    GITHUB_TOKEN=... python build/generate.py            fetch, then draw
    python build/generate.py --data some.json            draw from a saved file
"""
import json
import os
import sys
import urllib.request
from xml.dom import minidom

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import city, daylight, drive, dusk, sunrise  # noqa: E401,E402

USER = 'tnewman-afk'
REPOS = ['dash-deck', 'Flipper-Renewed', 'oneconnect', 'cairn']
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = '<!-- projects:start -->', '<!-- projects:end -->'

QUERY = '''query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions
weeks{contributionDays{date weekday contributionCount}}}}}''' + ''.join(
    f' r{i}:repository(owner:$u,name:"{r}"){{stargazerCount latestRelease{{tagName}}}}' for i, r in enumerate(REPOS)) + '}'


def fetch():
    req = urllib.request.Request('https://api.github.com/graphql', json.dumps({'query': QUERY, 'variables': {'u': USER}}).encode(),
                                 {'Authorization': 'Bearer ' + os.environ['GITHUB_TOKEN'], 'User-Agent': 'profile-generator'})
    with urllib.request.urlopen(req, timeout=30) as r:
        out = json.load(r)
    if out.get('errors'):
        raise SystemExit(f'GitHub said: {out["errors"]}')
    d = out['data']
    cal = d['user']['contributionsCollection']['contributionCalendar']
    return {
        'total': cal['totalContributions'],
        'weeks': [[{'date': x['date'], 'weekday': x['weekday'], 'count': x['contributionCount']} for x in w['contributionDays']] for w in cal['weeks']],
        'repos': {r: {'stars': d[f'r{i}']['stargazerCount'], 'release': (d[f'r{i}']['latestRelease'] or {}).get('tagName') or ''} for i, r in enumerate(REPOS)},
    }


def table(data):
    link = lambda name, r: f'[**{name}**](https://github.com/{USER}/{r})'
    tag = data['repos']['dash-deck']['release']
    return '\n'.join([
        '| Project | What it is | Status |', '|---|---|---|',
        f'| {link("DashDeck", "dash-deck")} | Android Auto for phones Google\'s app won\'t run on, like Xiaomi China ROMs. No root, Android 7 and up. Based on [AARE](https://github.com/prototux/AARE). | New release, [{tag}](https://github.com/{USER}/dash-deck/releases/latest) |',
        f'| {link("Flipper Renewed", "Flipper-Renewed")} | Custom firmware for Flipper Zero, built on Momentum with features from Unleashed. | New, in beta |',
        f'| {link("OneConnect", "oneconnect")} | Files, clipboard, media and notifications between Windows, Linux and Android. No account, no cloud. | In development testing |',
        f'| {link("Cairn", "cairn")} | Notes, passwords and login codes in one encrypted vault that syncs over your own Wi-Fi. | In development testing, not yet audited |',
    ])


def main():
    if '--data' in sys.argv:
        data = json.load(open(sys.argv[sys.argv.index('--data') + 1], encoding='utf-8-sig'))
    else:
        data = fetch()
    if '--save' in sys.argv:
        json.dump(data, open(sys.argv[sys.argv.index('--save') + 1], 'w', encoding='utf-8'))
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else os.path.join(ROOT, 'assets')
    os.makedirs(out, exist_ok=True)
    for name, mod in (('1-city', city), ('2-dashdeck', drive), ('3-flipper-renewed', sunrise), ('4-oneconnect', daylight), ('5-cairn', dusk)):
        s = mod.scene(data)
        minidom.parseString(s.encode())      # never publish a broken picture
        with open(os.path.join(out, name + '.svg'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(s)
        print(f'{name}.svg  {len(s) / 1024:.0f} KB')
    path = os.path.join(ROOT, 'README.md')
    if os.path.exists(path) and '--out' not in sys.argv:
        t = open(path, encoding='utf-8').read()
        if START in t and END in t:
            t = t[:t.index(START) + len(START)] + '\n' + table(data) + '\n' + t[t.index(END):]
            open(path, 'w', encoding='utf-8', newline='\n').write(t)


if __name__ == '__main__':
    main()
