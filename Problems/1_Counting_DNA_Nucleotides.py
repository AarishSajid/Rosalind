'''
Basic sequence composition; often used in genomics to check GC content or validate data.
'''

file = open('data/Counting DNA Nucleotides', 'r')
sequnce = file.read()

for nucleotide in sequnce:
    if nucleotide == 'A':
        a = sequnce.count('A')
    elif nucleotide == 'C':
        c = sequnce.count('C')
    elif nucleotide == 'G':
        g = sequnce.count('G')
    elif nucleotide == 'T':
        t = sequnce.count('T')

print(a, c, g, t)
file.close()



