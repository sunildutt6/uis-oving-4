#Skriv om programmet fra øving 2 oppgave a-c slik at det
#bruker unntakshåndtering til å håndtere at brukeren skriver inn noe som ikke er et lovlig
#flyttall. Hvis brukeren skriver inn noe som ikke er et lovlig flyttall skal brukeren få beskjed
#om det og få prøve på nytt.
while True:
    try:
        gammel_verdi = float(input("Skrive gammel verdi : "))
        nye_verdi  = float(input("Skrive nye verdi : "))
        break
    except ValueError:
        print("Ugylding Input ! skrive inn lovling tall")
        
differenser =  nye_verdi - gammel_verdi
print(differenser)

if differenser > 0:
    print (f"Verdien har stiget med ", differenser)
elif differenser < 0:
    print (f"Verdien har sunket med" ,  abs(differenser))
else :
    print(f"Verdien har ikke endret seg")