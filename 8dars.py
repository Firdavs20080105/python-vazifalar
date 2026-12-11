
# 1. Davlatlar ro'yxatini tuzamiz
davlatlar = ["O'zbekiston", "AQSH", "Turkiya", "Yaponiya", "Germaniya", "Fransiya", "Italiya"]
print(davlatlar)
print(len(davlatlar))
print(sorted(davlatlar))
print(sorted(davlatlar, reverse=True))
davlatlar.reverse()
print(davlatlar)
davlatlar.sort()
print(davlatlar)

davlatlar.sort(reverse=True)
print(davlatlar)
sonlar = list(range(120, 140, 2))
print(sonlar)
print(sum(sonlar))
print(max(sonlar) - min(sonlar))
print(len(sonlar))
print(sonlar[:20])
orta = len(sonlar) // 2
print(sonlar[orta-10:orta+10])
print(sonlar[-20:])
taomlar = ["osh", "manti", "lag'mon", "shashlik", "somsa"]
nonushta = taomlar[:]
nonushta.remove("osh")
nonushta.remove("manti")
nonushta.remove("lag'mon")
nonushta.remove("shashlik")

nonushta.extend(["tuxum", "qaymoq"])
print("Taomlar:", taomlar)
print("Nonushta:", nonushta)

