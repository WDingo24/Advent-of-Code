with open("input.txt","r") as file:
    ids = list(map(int, file.readlines()))

counts = dict()

for id_ in ids:
    counts[id_] = ids.count(id_)

print(sorted(counts.items(), key=lambda x: x[1], reverse=True)[:3])
