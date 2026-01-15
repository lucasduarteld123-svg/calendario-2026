import calendar
def glass (texto):
    lines=texto.splitlines()
    w=max(len(l) for l in lines)
    print('+-' + '-'*w + '-+')
    for l in lines:
        print('|'+l.ljust(w)+'|')
    print('+-' + '-'*w + '-+')
for m in range(1,13):
    glass (calendar.month(2026,m))