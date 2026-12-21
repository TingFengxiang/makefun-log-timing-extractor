import re
print('%g'%sum(map(float,re.findall('took=([\\d.]+)ms',open(0).read()))))
