from DNAtoolkit import *
from utilities import *
import random

randDNAStr = ''.join([random.choice(nucleotide) for nuc in range(50)])
dnaStr = validateSeq(randDNAStr)

print(f'[1]. sequence DNA =  {colered(dnaStr)} \n')
print(f'[2]. panjnag Sequnce = {len(dnaStr)} \n')
print(colered(f'[3]. frekuensi Nukleotida = {hitungJumlahSeq(dnaStr)} \n'))
print(colered (f'[4]. transkrip = {transkrip(dnaStr)} \n'))
print(f"[5]. DNA Reverse = \n5' {colered(dnaStr)} 3'")
print(f"   {''.join(['|' for c in range(len(dnaStr))])}")
print(colered(f"3' {reverseDNA(dnaStr)} 5'\n"))
print(f'[6]. gc content = {gcContent(dnaStr)}%\n')
print(f'[7]. gc subseq = {gcContent_subSequnce(dnaStr, k= 5)}\n')
print(f'[8]. codon translate = {translate_seq(dnaStr, 0)}\n')
print(f'[9]. codon frekuensi = {codon_usage(dnaStr, "L")}')
print(f'[10]. dna frames =')
for frame in dna_reading_frames(dnaStr):
    print(frame)

test1 = "AAAGGLL*AA*"
test2 = "MALWMRLLPLL"
test3 = "MMMAAA*"
test4 = "MAM**MP*"
test5 = "AAAM*"
test6 = "M*M*M*"
print(protein_from_rf(test1))
print(protein_from_rf(test2))
print(protein_from_rf(test3))
print(protein_from_rf(test4))
print(protein_from_rf(test5))
print(protein_from_rf(test6))