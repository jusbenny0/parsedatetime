import sys,datetime
root=sys.argv[1]; sys.path.insert(0,root); icu=sys.argv[2]=='icu'
if icu:
  import icu as _i; sys.modules['pyicu']=_i
import parsedatetime as pdt
src=datetime.datetime(2026,12,23,10,30).timetuple()
T=['9-11am','9 - 5pm','3:30 - 5:30pm','10 - 2am','2 - 5pm','8 - 8am','9:00 - 11:30','14:00 - 17:30','9 - 11','10:30 - 12:30 a meeting','9 - 11 uhr','9h30 - 11h30','10:00 - 12:00 alle','10:00 - 12:00 para']
for l in ['en_US','en_AU','en_GB','en_CA','es','es_MX','pt_BR','de_DE','nl_NL','ru_RU','fr_FR','fr_CA','ko_KR','hi_IN','ar_EG','ja_JP','zh_TW','el_GR']:
  try:
    c=pdt.Constants(l,usePyICU=icu); cal=pdt.Calendar(c)
    print(l,c.localeID,c.usesMeridian,c.locale.meridian,'meridian' in c.locale.re_values)
  except Exception as e: print(l,'CONST EXC',repr(e)[:150]); continue
  for t in T:
    try: r=cal.evalRanges(t,src); print('  ',l,t,'|',*r[0][3:6],'|',*r[1][3:6],'|',r[2])
    except Exception as e: print('  ',l,t,'EXC',repr(e)[:100])
