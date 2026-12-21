import re,sys
print('%g'%sum(map(float,re.findall(r'took=([\d.]+)ms',sys.stdin.read()))))
