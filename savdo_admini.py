# Hár bir ónimniń atı hám bahası dollar menen beriledi
onimler = [
    {"onim": "Planshet", "baha": 150},
    {"onim": "Kolonka", "baha": 40}
]

# Admin paroli
parol = "savdo2026"

# Paroldı kiritiw ushın qalǵan urınıwlar sanı
urinıw_sanı = 4

# Parol durıs kiritilgende True boladı
parol_duris = False

# Bas menyu
menyu = """1. Ónimler dizimin kóriw
2. Jańa ónim qosıw
3. Ónimdi óshiriw
4. Shıǵıw"""


def paroldi_tekseriw():
    """Paroldı soraydı hám tekseredi. Qáte bolsa, urınıwlar sanın azaytadı."""
    global parol_duris, urinıw_sanı

    kirgizilgen_parol = input("Admin parolin kirgiziń: ")

    if kirgizilgen_parol == parol:
        parol_duris = True
        print("Parol durıs. Xosh keldińiz!")
    else:
        urinıw_sanı -= 1
        print("Parol qáte! Qalǵan urınıwlar sanı:", urinıw_sanı)


def onimlerdi_korsetiw():
    """Dúkanǵa tiyisli ónimlerdiń atın hám bahasın kórsetedi."""
    if len(onimler) == 0:
        print("Dúkanda ónim joq.")
    else:
        print("\nDúkandaǵı ónimler:")
        for onim in onimler:
            print("Ónim:", onim["onim"], "| Bahası:", onim["baha"], "dollar")


def jańa_onim_qosiw():
    """Jańa ónimdiń atın hám bahasın sorap, dizimge qosadı."""
    atı = input("Qosılatuǵın ónimniń atın kirgiziń: ").strip()

    if not atı:
        print("Ónimniń atı bos bolmawı kerek.")
        return

    for onim in onimler:
        if onim["onim"].lower() == atı.lower():
            print("Bul ónim aldınnan bar.")
            return

    try:
        baha = float(input("Ónimniń bahasın dollar menen kirgiziń: "))
        if baha <= 0:
            print("Baha 0 den úlken bolıwı kerek.")
            return

        onimler.append({"onim": atı, "baha": baha})
        print("Jańa ónim dizimge qosıldı!")
    except ValueError:
        print("Qáte! Bahani san menen kirgiziń.")


def onimdi_oshiriw():
    """Atı kórsetilgen ónimdi dizimnen óshirip taslaydı."""
    atı = input("Óshiriletuǵın ónimniń atın kirgiziń: ").strip()

    for onim in onimler:
        if onim["onim"].lower() == atı.lower():
            onimler.remove(onim)
            print("Ónim dizimnen óshirildi!")
            return

    print("Bunday ónim joq.")


def main():
    """Bas funkciya: paroldı tekseredi hám menyudi basqaradı."""
    global parol_duris

    while urinıw_sanı > 0 and parol_duris == False:
        paroldi_tekseriw()

    if parol_duris == False:
        print("Kiriw bloklandı!")
        return

    while parol_duris == True:
        print("\n" + menyu)

        tanlaw = input("Kerekli ámeldi tańlań (1-4): ")

        if tanlaw == "1":
            onimlerdi_korsetiw()
        elif tanlaw == "2":
            jańa_onim_qosiw()
        elif tanlaw == "3":
            onimdi_oshiriw()
        elif tanlaw == "4":
            print("Xosh, saw bolıń!")
            parol_duris = False
        else:
            print("Bunday ámel joq. 1-4 aralıǵındaǵı sandı tańlań.")


# Baǵdarlamanı iske qosıw
main()
