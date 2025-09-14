#Repetisjon: Skriv en funksjon som tar inn et tall som representerer en total og et tall som
#representerer antall målinger. Funksjonen skal returnere gjennomsnitt, som er totalen
#delt på antall målinger.

def gennomsnitt_tall(total, antall_måling):
        genomnsitt =total/antall_måling
        return (f"Gjennomsnitt er : {round(genomnsitt, 2)}")
               
total = float(input("Total : "))
antall_måling = float(input("Antall måling : "))       

print(gennomsnitt_tall(total, antall_måling))


'''

def gennomsnitt_tall(total, antall_måling):
    try:
        genomnsitt =total/antall_måling
        return (f"Gjennomsnitt er : {round(genomnsitt, 2)}")
    except ZeroDivisionError:
        return "Feil:  nevener kan ikke bil null."
    
total = float(input("Total : "))
antall_måling = float(input("Antall måling : "))
        

print(gennomsnitt_tall(total, antall_måling))
'''