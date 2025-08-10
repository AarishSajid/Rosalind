'''
Basic sequence composition; often used in genomics to check GC content or validate data.
'''

file = open('Problems/data/Counting DNA Nucleotides', 'r')
sequence = file.read()

for nucleotide in sequence:
    if nucleotide == 'A':
        a = sequence.count('A')
    elif nucleotide == 'C':
        c = sequence.count('C')
    elif nucleotide == 'G':
        g = sequence.count('G')
    elif nucleotide == 'T':
        t = sequence.count('T')

print(a, c, g, t)
file.close()



