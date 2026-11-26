fileName = "emails.txt"
infile = open("emails.txt", "r")
email = {line.rstrip("\n").lower() for line in infile}
infile.close()
dic = dict()
for each in email:
    i =each.find("@")
    mail = each[:i]
    domain = each[i+1:]
    dic.update({mail:domain})
freq = dict()
for eposta in dic.values():
    if eposta in freq:
        freq[eposta] += 1
    else:
        freq[eposta] = 1

print(dic)
print(freq)
freq = sorted(freq.items())
print(freq)
for posta, frekans in freq:
    print(posta+": "+str(frekans))

print("Total:",freq[0][1]+freq[1][1]+freq[2][1])

        