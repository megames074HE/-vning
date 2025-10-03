längd = int(input("Längd: "))

bredd = int(input("bredd: "))

tjocklek = int(input("tjocklek: "))

if längd > 600 or tjocklek > 100 or längd + bredd + tjocklek > 900 or \
    längd < 140 or bredd < 90:
    print('Paket har inte rätt size')
else:
    print("paket har rätt size")