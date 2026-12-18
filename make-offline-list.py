#!/usr/bin/env python3
"""يبني offline-files.json: قائمة ملفات التطبيق التي يحمّلها زر «تحميل التطبيق».
شغّله بعد أي إضافة أو تغيير في ملفات البيانات (تفاسير جديدة، خطوط…):  python3 make-offline-list.py"""
import json,os,time
root=os.path.dirname(os.path.abspath(__file__))
files=['index.html','quran.json','meanings.json','layout-qcf4.json','surah-names.json','diffs.json','quarters.json','roots.json','my-tafsir.json','banner.png','riwaa-icon.png','uthmanic_hafs_v22.ttf','offline-files.json']
if os.path.exists(os.path.join(root,'new.html')):files.insert(1,'new.html')
files.append('qcf4/QPC1BSML.ttf')
for d in ('qcf4p','mukhtasar'):
    for f in sorted(os.listdir(os.path.join(root,d))):files.append(d+'/'+f)
for f in files:
    if f!='offline-files.json':assert os.path.exists(os.path.join(root,f)),f
size=sum(os.path.getsize(os.path.join(root,f)) for f in files if f!='offline-files.json')
json.dump({'v':int(time.time()),'size':size,'files':files},open(os.path.join(root,'offline-files.json'),'w'),ensure_ascii=False)
print(len(files),'ملف —',round(size/1048576,1),'ميجا')
