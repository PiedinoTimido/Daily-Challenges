from itertools import combinations #I use a cheat, import itertools HAHAHAHAHAH

def minimum_components(components):
    for r in range(1, len(components) + 1): #so for r in range 1, components + 1...
        for combo in combinations(components, r): #for every combo in combinations
            if sum(combo) == 42: #if sum of combo is 42
                return r #return r
    return -1 #else return -1


print(minimum_components([42, 1, 1, 1]))
