# oppgave d – les fil med feil og håndter exceptions

def gjennomsnitt(total, antall):
    if antall == 0:
        raise ZeroDivisionError("Ingen gyldige målinger.")
    return total / antall

filnavn = r"E:\University\python\solution to submit\oving_4_file_og_exceptions\max_vind_sola_2024_2025_enkelttall_med_feil.txt"  # samme mappe som .py

verdier = []
linjer_skippa = 0

try:
    with open(filnavn, "r", encoding="utf-8") as f:
        for nr, linje in enumerate(f, start=1):
            s = linje.strip()
            if not s:
                linjer_skippa += 1                 # tom linje
                continue
            try:
                s = s.replace(",", ".")            # både , og . som desimal
                tall = float(s)                    # <- ValueError hvis ikke tall
                verdier.append(tall)
            except ValueError:
                linjer_skippa += 1                  # ugyldig tall → hopp over
                # hvis du vil se hvilke linjer som ble hoppa over:
                # print(f"Advarsel: ugyldig verdi på linje {nr!r}: {s!r}")
except FileNotFoundError:
    print("Fant ikke filen:", filnavn)
except PermissionError:
    print("Har ikke tilgang til filen:", filnavn)
except UnicodeDecodeError:
    print("Tegnkoding-problem. Prøv encoding='utf-8' eller 'latin-1'.")
else:
    # bare hvis lesing gikk fint:
    antall = len(verdier)
    total = sum(verdier)
    maks_vind = max(verdier) if verdier else None
    gj_snitt = gjennomsnitt(total, antall)

    print("Antall målinger:", antall)                 # forventet: 364
    print("Gjennomsnittlig vind:", gj_snitt)          # ~8.473351648351647
    print("Maksimal vind:", maks_vind)                # 18.2

