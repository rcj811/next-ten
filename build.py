"""把 src.html 和圖示合成 public/index.html"""
import json
i=json.load(open('icons.json'));s=open('src.html').read();open('public/index.html','w').write(s.replace('/*ICONS*/{}',json.dumps(i)))
import shutil; shutil.copy('firestore.rules', 'public/rules.txt')
