with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()

content = content.split(f'\n')

info = {}

for l in content:
    temp = l.split(': ')
    info[temp[0].replace('Password ', '').lower()] = temp[1] if 'Password' not in temp[0] else int(temp[1])

password = info['seed']

s = 1
i = 0
while len(password) < info['start']+info['length']:
    password = password + password[i:i+s][::-1]
    s += 1
    i += 1

print(password[info['start']-1:info['start']+info['length']-1])