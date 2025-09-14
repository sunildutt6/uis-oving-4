
#oppgave C lesing av filer

filnavn = "max_vind_sola_2024_2025_enkelttall.txt"
verdier = []
with open(filnavn, "r", encoding="utf-8") as file:
    for linje in file:
        linje = linje.strip()
        if linje:
            tall = float(linje)
            verdier.append(tall)
            
antall = len(verdier)
total = sum(verdier)
gjennomsnitt = total / antall


print("Antall målinger:", antall)
print("Gjennomsnittlig vind:", gjennomsnitt)
