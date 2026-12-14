# Filmu un spēļu katalogs v1.0 (B variants - Tkinter)
import tkinter as tk                                      # Pieslēdz Tkinter logu bibliotēku un nosauc to īsāk par tk
from tkinter import messagebox                            # Pieslēdz izlecošos paziņojumu un brīdinājumu logus
import random                                             # Pieslēdz nejaušības rīku, lai izvēlētos nejaušu filmu/spēli

# Sākuma datu saraksts ar vārdnīcām
katalogs = [                                              # Izveido sarakstu (list), kurā glabājas visi kataloga ieraksti
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},     # 1. sākuma ieraksts (vārdnīca)
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},      # 2. sākuma ieraksts
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},    # 3. sākuma ieraksts (0 = vēl nav vērtēts)
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"},       # 4. sākuma ieraksts
    {"nosaukums": "Cyberpunk 2077", "tips": "Spēle", "zanrs": "Action RPG", "vertejums": 9, "statuss": "Pabeigts"} # 5. tavs pievienotais ieraksts
]                                                         # Aizver sarakstu katalogs

# Atjauno ekrānā redzamo sarakstu un kopējo ierakstu skaitu
def atjaunot_sarakstu():                                  # Definē funkciju, kas pārzīmē redzamo sarakstu logā
    saraksta_logs.delete(0, tk.END)                       # Izdzēš visu veco saturu no saraksta loga (no 0. rindas līdz beigām)
    for ieraksts in katalogs:                             # Sāk ciklu, kas pa vienam paņem katru ierakstu no saraksta katalogs
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) | {ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]" # Saliek vienā rindiņā visu info
        saraksta_logs.insert(tk.END, teksts)              # Ieliek izveidoto teksta rindiņu redzamā saraksta beigās
    skaita_uzraksts.config(text=f"Kopā katalogā: {len(katalogs)}") # FUNKCIJA 1: ar len(katalogs) saskaita ierakstus un atjauno uzrakstu

# Pārbauda ievadītos datus un pievieno jaunu ierakstu katalogam
def pievienot_ierakstu():                                 # Definē funkciju, ko izsauc poga "Pievienot"
    nosaukums = ievade_nosaukums.get().strip()            # Nolasa tekstu no nosaukuma lauka un noņem liekās atstarpes
    tips = tips_var.get()                                 # Nolasa izvēlēto tipu ("Filma" vai "Spēle")
    zanrs = ievade_zanrs.get().strip()                    # Nolasa žanra tekstu un noņem liekās atstarpes
    vertejums_teksts = ievade_vertejums.get().strip()     # Nolasa vērtējumu kā tekstu
    statuss = statuss_var.get()                           # Nolasa izvēlēto statusu ("Plānots" vai "Pabeigts")

    if nosaukums == "":                                   # Pārbauda, vai nosaukuma lauks nav atstāts tukšs
        messagebox.showerror("Kļūda", "Nosaukums nedrīkst būt tukšs!") # Parāda kļūdas lodziņu, ja nav nosaukuma
        return                                            # Pārtrauc funkciju, lai nepievienotu tukšu ierakstu

    if zanrs == "":                                       # Pārbauda, vai žanra lauks ir atstāts tukšs
        zanrs = "Nav norādīts"                            # Ja ir tukšs, ieliek noklusējuma tekstu

    if not vertejums_teksts.isdigit():                    # Pārbauda, vai vērtējumā ir ierakstīti tikai cipari (vesels skaitlis)
        messagebox.showerror("Kļūda", "Vērtējumam jābūt skaitlim no 0 līdz 10!") # Parāda kļūdu, ja ierakstīti burti vai mīnuss
        return                                            # Pārtrauc funkciju

    vertejums = int(vertejums_teksts)                     # Pārvērš vērtējuma tekstu par veselu skaitli (int)
    if vertejums < 0 or vertejums > 10:                   # FUNKCIJA 3: pārbauda, vai skaitlis nav mazāks par 0 vai lielāks par 10
        messagebox.showwarning("Uzmanību", "Vērtējumam jābūt robežās no 0 līdz 10!") # Parāda brīdinājuma lodziņu
        return                                            # Pārtrauc funkciju, lai nepievienotu nepareizu vērtējumu

    katalogs.append({                                     # Pievieno jaunu vārdnīcu ar datiem saraksta katalogs beigās
        "nosaukums": nosaukums,                           # Saglabā nosaukumu
        "tips": tips,                                     # Saglabā tipu
        "zanrs": zanrs,                                   # Saglabā žanru
        "vertejums": vertejums,                           # Saglabā vērtējumu
        "statuss": statuss                                # Saglabā statusu
    })                                                    # Aizver jauno vārdnīcu

    ievade_nosaukums.delete(0, tk.END)                    # Iztīra nosaukuma ievades lauku
    tips_var.set("Filma")                                 # Atgriež tipa izvēlni uz "Filma"
    ievade_zanrs.delete(0, tk.END)                        # Iztīra žanra ievades lauku
    ievade_vertejums.delete(0, tk.END)                    # Iztīra vērtējuma ievades lauku
    statuss_var.set("Plānots")                            # Atgriež statusa izvēlni uz "Plānots"
    atjaunot_sarakstu()                                   # Izsauc funkciju, lai jaunais ieraksts uzreiz parādītos ekrānā

# FUNKCIJA 2: Izdzēš pēdējo pievienoto ierakstu no saraksta
def dzest_pedejo():                                       # Definē funkciju pēdējā ieraksta dzēšanai
    if len(katalogs) == 0:                                # Robežgadījums: pārbauda, vai saraksts jau nav pilnīgi tukšs
        messagebox.showwarning("Uzmanību", "Katalogs jau ir tukšs!") # Brīdina, ja nav ko dzēst
        return                                            # Pārtrauc funkciju

    dzestais = katalogs.pop()                             # Ar .pop() izņem un izdzēš pašu pēdējo elementu no saraksta katalogs
    atjaunot_sarakstu()                                   # Pārzīmē sarakstu logā bez dzēstā ieraksta
    messagebox.showinfo("Dzēsts", f"Izdzēsts pēdējais ieraksts: {dzestais['nosaukums']}") # Parāda ziņojumu, kas tika izdzēsts

# Darba lapas funkcija: Izdzēš sarakstā ar peli iezīmēto ierakstu
def dzest_izveleto():                                    # Definē funkciju izvēlētā ieraksta dzēšanai
    iezimetais = saraksta_logs.curselection()             # Noskaidro, uz kuras rindas lietotājs ir uzklikšķinājis sarakstā
    if not iezimetais:                                    # Robežgadījums: pārbauda, vai vispār ir uzklikšķināts uz kādas rindas
        messagebox.showwarning("Uzmanību", "Vispirms noklikšķini uz ieraksta sarakstā!") # Parāda brīdinājumu
        return                                            # Pārtrauc funkciju

    indekss = iezimetais[0]                               # Paņem iezīmētās rindas kārtas numuru (indeksu)
    nosaukums = katalogs[indekss]["nosaukums"]            # Atrod šīs filmas/spēles nosaukumu
    if messagebox.askyesno("Dzēšana", f"Vai tiešām dzēst '{nosaukums}'?"): # Pajautā apstiprinājumu ar Jā/Nē
        katalogs.pop(indekss)                             # Izdzēš izvēlēto ierakstu pēc tā indeksa
        atjaunot_sarakstu()                               # Pārzīmē sarakstu logā

# Darba lapas funkcija: Izvēlas vienu nejaušu plānoto filmu vai spēli
def ieteikt_sovacaram():                                  # Definē funkciju nejaušam ieteikumam
    planotie = []                                         # Izveido tukšu palīgsarakstu plānotajiem darbiem
    for ieraksts in katalogs:                             # Iet cauri visiem kataloga ierakstiem
        if ieraksts["statuss"] == "Plānots":              # Pārbauda, vai ieraksta statuss ir "Plānots"
            planotie.append(ieraksts)                     # Ja ir "Plānots", pievieno to palīgsarakstam

    if len(planotie) == 0:                                # Robežgadījums: pārbauda, vai vispār ir kāds plānots ieraksts
        messagebox.showinfo("Ieteikums", "Nav neviena ieraksta ar statusu 'Plānots'!") # Parāda draudzīgu ziņu
        return                                            # Pārtrauc funkciju, lai nerastos kļūda

    izvele = random.choice(planotie)                      # Ar random.choice() izvēlas vienu nejaušu elementu no plānotajiem
    messagebox.showinfo("Ko skatīties / spēlēt?", f"Šovakar iesaku:\n{izvele['nosaukums']} ({izvele['tips']})") # Parāda ieteikumu

# Darba lapas funkcija: Aprēķina kopējo skaitu un vidējo vērtējumu (bez 0)
def paradit_statistiku():                                 # Definē funkciju kataloga statistikas aprēķinam
    kopejais_skaits = len(katalogs)                       # Saskaita visus ierakstus katalogā
    summa = 0                                             # Mainīgais vērtējumu summai (sākumā 0)
    novertetie_skaits = 0                                 # Mainīgais, kas skaita tikai tos ierakstus, kuriem vērtējums > 0

    for ieraksts in katalogs:                             # Iet cauri visiem ierakstiem sarakstā
        if ieraksts["vertejums"] > 0:                     # Ignorē ierakstus ar vērtējumu 0, lai nesamazinātu vidējo
            summa += ieraksts["vertejums"]                # Pieskaita vērtējumu kopējai summai
            novertetie_skaits += 1                        # Palielina novērtēto darbu skaitu par 1

    if novertetie_skaits > 0:                             # Robežgadījums: pārbauda, vai nav jādala ar 0
        videjais = round(summa / novertetie_skaits, 2)    # Izrēķina vidējo vērtējumu un noapaļo līdz 2 cipariem aiz komata
        messagebox.showinfo("Statistika", f"Kopā katalogā: {kopejais_skaits}\nVidējais vērtējums: {videjais}/10") # Parāda statistiku
    else:                                                 # Ja neviens ieraksts vēl nav novērtēts (> 0)
        messagebox.showinfo("Statistika", f"Kopā katalogā: {kopejais_skaits}\nVēl nav novērtētu ierakstu.") # Parāda ziņojumu

# --- GALVENAIS LOGS UN ELEMENTI ---
logs = tk.Tk()                                            # Izveido programmas galveno logu
logs.title("Filmu un spēļu katalogs v1.0")                # Uzliek loga virsrakstu ar versiju v1.0
logs.geometry("540x590")                                  # Nosaka loga platumu un augstumu pikseļos

tk.Label(logs, text="Mans katalogs (v1.0)", font=("Arial", 12, "bold")).pack(pady=6) # Izveido un parāda galveno virsrakstu

saraksta_logs = tk.Listbox(logs, width=68, height=10)     # Izveido balto saraksta kasti datu attēlošanai
saraksta_logs.pack(pady=5)                                # Novieto saraksta kasti logā ar 5px atkāpi

skaita_uzraksts = tk.Label(logs, text="Kopā katalogā: 0", font=("Arial", 10, "bold")) # Izveido uzrakstu kopējam skaitam
skaita_uzraksts.pack(pady=2)                              # Novieto skaita uzrakstu logā

tk.Label(logs, text="Nosaukums:").pack()                  # Izveido uzrakstu virs nosaukuma lauka
ievade_nosaukums = tk.Entry(logs, width=32)               # Izveido teksta ievades lauku nosaukumam
ievade_nosaukums.pack()                                   # Novieto nosaukuma lauku logā

tk.Label(logs, text="Tips (Filma/Spēle):").pack()         # Izveido uzrakstu virs tipa izvēlnes
tips_var = tk.StringVar(value="Filma")                    # Izveido mainīgo tipa izvēlnei ar sākuma vērtību "Filma"
tk.OptionMenu(logs, tips_var, "Filma", "Spēle").pack()    # Izveido un novieto izkrītošo izvēlni tipam

tk.Label(logs, text="Žanrs:").pack()                      # Izveido uzrakstu virs žanra lauka
ievade_zanrs = tk.Entry(logs, width=32)                   # Izveido teksta ievades lauku žanram
ievade_zanrs.pack()                                       # Novieto žanra lauku logā

tk.Label(logs, text="Vērtējums (0-10):").pack()           # Izveido uzrakstu virs vērtējuma lauka
ievade_vertejums = tk.Entry(logs, width=32)               # Izveido teksta ievades lauku vērtējumam
ievade_vertejums.pack()                                   # Novieto vērtējuma lauku logā

tk.Label(logs, text="Statuss:").pack()                    # Izveido uzrakstu virs statusa izvēlnes
statuss_var = tk.StringVar(value="Plānots")               # Izveido mainīgo statusa izvēlnei ar sākuma vērtību "Plānots"
tk.OptionMenu(logs, statuss_var, "Plānots", "Pabeigts").pack() # Izveido un novieto izkrītošo izvēlni statusam

pogu_ramis_1 = tk.Frame(logs)                             # Izveido 1. neredzamo rāmi, lai sakārtotu pogas vienā rindā
pogu_ramis_1.pack(pady=8)                                 # Novieto 1. pogu rāmi logā

tk.Button(pogu_ramis_1, text="Pievienot", command=pievienot_ierakstu, bg="#2e7d32", fg="white", width=13).grid(row=0, column=0, padx=4) # Poga pievienošanai
tk.Button(pogu_ramis_1, text="Dzēst pēdējo", command=dzest_pedejo, bg="#ef6c00", fg="white", width=14).grid(row=0, column=1, padx=4)     # Poga pēdējā dzēšanai
tk.Button(pogu_ramis_1, text="Dzēst izvēlēto", command=dzest_izveleto, bg="#c62828", fg="white", width=14).grid(row=0, column=2, padx=4) # Poga izvēlētā dzēšanai

pogu_ramis_2 = tk.Frame(logs)                             # Izveido 2. neredzamo rāmi apakšējām pogām
pogu_ramis_2.pack(pady=4)                                 # Novieto 2. pogu rāmi logā

tk.Button(pogu_ramis_2, text="Ko skatīties / spēlēt?", command=ieteikt_sovacaram, bg="#6a1b9a", fg="white", width=22).grid(row=0, column=0, padx=4) # Poga ieteikumam
tk.Button(pogu_ramis_2, text="Statistika", command=paradit_statistiku, bg="#1565c0", fg="white", width=16).grid(row=0, column=1, padx=4)            # Poga statistikai

atjaunot_sarakstu()                                       # Izsauc funkciju vienu reizi sākumā, lai parādītos 5 sākuma ieraksti
logs.mainloop()                                           # Palaiž galveno ciklu, kas tur logu atvērtu un gaida klikšķus