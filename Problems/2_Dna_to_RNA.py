'''
simple DNA to RNA transcription by replacing thymine (T) with uracil (U)
'''


file = open('Rosalind/data/DNA to RNA.txt', 'r')
dna = file.read().strip()

rna = dna.replace('T', 'U')

print(rna)

file.close()    