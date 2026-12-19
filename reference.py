from client import *
d=json.loads(manifest.read_text())
missing,=[e for e in api(f"episode?seriesId={d['series']}") if not e['hasFile'] and e['monitored']]
api('episode/monitor',dict(episodeIds=[missing['id']],monitored=False),'PUT')
