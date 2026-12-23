import sys,datetime
root=sys.argv[1]; sys.path.insert(0,root)
import parsedatetime as pdt
cal=pdt.Calendar(pdt.Constants('en_US',usePyICU=False))
src=datetime.datetime(2026,12,23,10,30).timetuple()
for t in open(sys.argv[2]).read().splitlines():
  try:
    r=cal.evalRanges(t,src); print(t,'|',*r[0][:6],'|',*r[1][:6],'|',r[2])
  except Exception as e: print(t,'|EXC',repr(e)[:80])
