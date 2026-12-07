from math import prod

with open("input.txt","r") as file: ids = list(map(int, file.readlines())); print(prod(map(lambda x: x[0], sorted({id_: ids.count(id_) for id_ in ids}.items(), key=lambda x: x[1], reverse=True)[:3])))
