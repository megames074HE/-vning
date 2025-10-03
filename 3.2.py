årskort = int(input('Pris för årskort: '))

biljett = int(input('Pris för biljett: '))

gånger = int(input('Hur mycket gånger ska du träna: '))
"""
if biljett * gånger < årskort:
    print(f'Det e billigare att köpa biljetter och det kostar {biljett*gånger}kr')
else:
    print('Det e billigare att köpa ett årskort')

"""

print(f"det är {"billigare" if biljett * gånger < årskort else "dyrare"}")