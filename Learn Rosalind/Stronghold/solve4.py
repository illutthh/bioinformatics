def readFile(filepath):
    with open(filepath, 'r') as f:
        return [l.strip() for l in f.readlines()]

def gc_Content(seq):
    return round(
        ((seq.count('C') + seq.count('G')) / len(seq) * 100) ,6)

FASTAfile = readFile("Learn Rosalind/Stronghold/rosalind_gc.txt")
FASTAdirect = {}
FASTAlabel = ""

#print(FASTAfile)

for line in FASTAfile:
    if '>' in line:
        FASTAlabel = line
        FASTAdirect[FASTAlabel] = ""
    else:
        FASTAdirect[FASTAlabel] += line

#print(FASTAdirect)

resultDirect = {key : gc_Content(value) for (key, value) in FASTAdirect.items()}
#print(resultDirect)

maxGC = max(resultDirect, key=resultDirect.get)

print(f'{maxGC[1:]}\n{resultDirect[maxGC]}')

