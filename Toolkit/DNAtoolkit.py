from structure import *
from collections import Counter

def validateSeq(dna_seq):
    tempsq = dna_seq.upper()
    for nuc in tempsq:
        if nuc not in nucleotide:
            return False
    return tempsq

def hitungJumlahSeq(seq):
    tempFreqSeq = {"A":0, "C":0, "G":0, "T":0}
    for nuc in seq:
        tempFreqSeq[nuc] += 1
    return tempFreqSeq

def transkrip(seq):
    return seq.replace("T", "U")

def reverseDNA(seq):
    #return ''.join([dna_reverse[nuc] for nuc in seq])[::-1]
    mapping = str.maketrans('ATCG', 'TAGC')
    return seq.translate(mapping)[::-1]

def gcContent(seq):
    # GC content menghitung jumlah sebaran Citosin dan guanin yang ada pada DNA/RNA
    return round(seq.count('C') + seq.count('G')) / len(seq) * 100

def gcContent_subSequnce(seq, k=20):
    result = []
    for i in range(0, len(seq) - k + 1, k):
        subseq = seq[i:i + k]
        result.append(gcContent(subseq))
    return result

def translate_seq(seq, init_pos=0):
    return [dna_codon[seq[pos : pos + 3]] for pos in range(init_pos, len(seq) - 2, 3)]

def codon_usage(seq, amino_acid):
    tmpList = []
    for i in range(0, len(seq) - 2, 3):
        if dna_codon[seq[i:i + 3]] == amino_acid:
            tmpList.append(seq[i:i + 3])
    
    freqDict = dict(Counter(tmpList))
    totalWaight = sum(freqDict.values())
    for seq in freqDict:
        freqDict[seq] = round(freqDict[seq] / totalWaight, 2)
    return freqDict

def gen_reading_frames(seq):
    frames = []
    frames.append(translate_seq(seq, 0))
    frames.append(translate_seq(seq, 1))
    frames.append(translate_seq(seq, 2))
    frames.append(translate_seq(reverseDNA(seq), 0))
    frames.append(translate_seq(reverseDNA(seq), 1))
    frames.append(translate_seq(reverseDNA(seq), 2))
    return frames

def protein_from_rf(aa_seq):
    curent_protein = []
    proteins = []
    
    for aa in aa_seq:
        if aa == "*":
            if curent_protein:
                for p in curent_protein:
                    proteins.append(p)
                curent_protein = []
        else :
            if aa == "M":
                curent_protein.append("")
            for i in range(len(curent_protein)):
                curent_protein[i] += aa
    return proteins

def all_protein_orfs(seq, Start=0, End=0, Oredered=False):
    if End > Start:
        rfs = gen_reading_frames(seq[Start : End])
    else:
        rfs = gen_reading_frames(seq)

    res = []
    for rf in rfs:
        prots = protein_from_rf(rf)
        for p in prots:
            res.append(p)

    if Oredered:
        return sorted(res, key=len, reverse=True)
    return res              