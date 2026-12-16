from pathlib import Path
import json
root=Path(__file__).resolve().parent
s=(root/'src.html').read_text(encoding='utf8')
for key,value in json.loads((root/'assets.json').read_text(encoding='utf8')).items():
 assert key in s
 s=s.replace(key,value)
(root/'index.html').write_text(s,encoding='utf8')
