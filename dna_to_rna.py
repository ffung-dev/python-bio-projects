# 
#   dna_to_rna.py
#   takes a dna sequence and converts to rna
#

dna = input("Enter DNA sequence: ")
# case-insensitive
dna = dna.upper()
valid_bases = "ATCG"
rna = ""

for base in dna:
    if base not in valid_bases: # not a,c,t,g
        print("Error: Invalid base.")
        break # does not print out rna 
else:
    rna = dna.replace("T", "U") # replaces all instances of t with u
    print("RNA sequence: " + rna)