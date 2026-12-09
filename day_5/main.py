with open ('input.txt', 'r', encoding='utf-8') as file:
    content = file.read()

btns = content.replace('[', '').replace(']', '').split(' ')

total = 0

seen = set()

for first in btns:
    for second in btns:
        for third in btns:
            curr = 0
            for opp in (first, second, third):
                if opp == 'bksp':
                    if curr == 0:
                        curr = 0
                    
                    elif len(str(curr)) == 1:
                        curr = 0
                    else:    
                        curr = int(str(curr)[:-1])

                elif '->' in opp:
                    temp = opp.split('->')
                    curr = int(str(curr).replace(temp[0], temp[1]))

                elif '*' in opp:
                    mult = int(opp[1:])
                    curr *= mult
                
                elif '/' in opp:
                    div = int(opp[1:])
                    curr = curr//div

                elif opp == 'oct':
                    curr = int(f"{curr:o}")
                
                else:
                    curr = int(str(curr)+opp)
                
            if curr not in seen:
                total += curr
                seen.add(curr)

print(total)