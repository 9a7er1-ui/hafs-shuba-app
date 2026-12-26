#!/usr/bin/env python3
"""فحص الميزات المعتمدة في رِواء. من جذر المستودع: python3 tools/features-check.py"""
import json,os,re,sys
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(root)
bad=[]
def ok(c,t):
    print(('✓ ' if c else '✗ ')+t)
    if not c:bad.append(t)
J=lambda f:json.load(open(f,encoding='utf8'))
SET='sMode sTaf sSize sPaper sTheme sFill sVdir sOne sNight sBlack sAuto sAspd sTspd sApage sDiff sClock sPull sHzin sWake'.split()
for f in [x for x in('index.html','new.html') if os.path.exists(x)]:
    h=open(f,encoding='utf8').read();n=f+': '
    ok(all(f'id="{s}"' in h for s in SET),n+'كل خيارات الإعدادات')
    ok("K.active='hifz';save('khatmas',K);" in h and 'show(K.hifz.page' in h,n+'يفتح على ختمة الحفظ')
    ok(all(x in h for x in("'hifz','ختمة الحفظ'","'tilawa','ختمة التلاوة'","'tafsir','ختمة التفسير'")),n+'الختمات الثلاث')
    ok('inputmode="numeric" value="${AR(k.wird)}"' in h and '>${AR(v)}</option>' in h,n+'الأرقام الهندية في الخانات')
    ok('barDown' in h and 'innerHeight-64' in h,n+'الشريطان يفتحان من الأسفل ويُخفيان بالضغط')
    ok("w.addEventListener('touchmove'" in h and '#bot,#bot *{touch-action:none}' in h,n+'سحب المسطرة من التطبيق')
    ok('NSV_SRC' in h and 'wakeLock' in h,n+'عدم قفل الشاشة')
    ok('snapDraw' in h and 'sTspd' in h and 'makeBadge' in h,n+'التقليب بالصورة وسرعاته وعلامة الحزب')
    ok('#top{background:var(--ui);' in h and '#bot{background:color-mix(in srgb,var(--ui) 32%' in h and '#8fc39a' in h,n+'الرأس غير شفاف والشريط السفلي شبه شفاف ووضوح الليلي')
    ok(all(x in h for x in('backupData','restoreData','gesturestart','openDiff','loadRoots')),n+'النسخ الاحتياطي والفروق والبحث بالجذر ومنع التكبير')
    ok(all(t in h for t in ("if(dotc)", "s.classList.add('d-'+d.c)", "esc(hafsW(d.h))", "paintDiff(hafsW(d.s),d.colors?.s)")) and 'paintDiff(hafsW(d.h)' not in h,n+'لون الكلمة ونقطة السطر وتلوين شعبة وحدها في المقارنة')
    ok('background-clip:content-box' in h and '.w.sel{background-color:var(--sel)' in h and all('.w.hl-'+c+'{background-color:' in h for c in 'ygbpo'),n+'حصر التحديد والتظليل داخل حدود الكلمة')
D=J('diffs.json')
ok(len(D)==654 and all(len(d['d'])==1 and d['d'][0].startswith('قرأ حفص ') and 'وقرأ شعبة ' in d['d'][0] for d in D.values()),'شرح موحد لكل موضع')
ok(all(not d['colors'].get('h') and d['colors']['s'] and set(d['colors']['s'].values())<=set('himwn') for d in D.values()) and D['2:85:48']['colors']['s']=={'0':'h'},'ألوان الجدول المحرر والياء في البقرة ٨٥')
if os.path.exists('new.html'):
    h=open('new.html',encoding='utf8').read()
    ok('offDownload' in h and 'qcf4p/p' in h and 'mukhtasar/' in h,'new.html: بدون إنترنت وخط تبيان والمختصر')
    ok('snapNow' in h and 'pageCover' in h and 'fingerAt' in h,'new.html: آخر إصلاحات التقليب')
    ok('raw.githubusercontent.com/zonetecde' not in h.split('pageFont=')[1][:200],'new.html: الخط من التطبيق نفسه')
    L=J('layout-qcf4.json');W=[w for p in L for l in p for w in l.get('w',[])]
    K={k for w in W for k in w[0].split('|')}
    ok(all(k in K for k in J('diffs.json')),'مواضع خلاف شعبة كلها في خط تبيان')
    ok(sum(len(w[1].split(' ')[0])==2 and ord(w[1][1])==ord(w[1][0])-1 for w in W if len(w[1])>1)==199,'علامات الأرباع داخل الأسطر')
    ok(all(os.path.exists(x) for x in J('offline-files.json')['files']),'قائمة التحميل كاملة')
m=J('my-tafsir.json');cov={int(k.split(':')[0]) for k in list(m['e'])+list(m['a'])}
ok({1}|set(range(67,115))<=cov,'تفسيري: الفاتحة وتبارك وعم')
ok(sum(len(J(f'mukhtasar/{i}.json')) for i in range(1,115))==6236,'المختصر لكل الآيات')
print('FAIL' if bad else 'PASS');sys.exit(bool(bad))
