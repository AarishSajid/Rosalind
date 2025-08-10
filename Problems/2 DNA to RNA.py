'''
simple DNA to RNA transcription by replacing thymine (T) with uracil (U)
'''


file = open('Problems\data\DNA to RNA.txt', 'r')
dna = file.read().strip()

rna = dna.replace('T', 'U')

print(rna)

file.close()    