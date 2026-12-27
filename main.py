import re


SAMOHLASKY = "aáeěéiíoóuúůyý"


def najdi_slova(text):
    return [slovo.lower() for slovo in re.findall(r"[^\W\d_]+", text, re.UNICODE)]


def spocitej_samohlasky(text):
    return sum(1 for znak in text if znak.isalpha() and znak.lower() in SAMOHLASKY)


def spocitej_souhlasky(text):
    return sum(1 for znak in text if znak.isalpha() and znak.lower() not in SAMOHLASKY)


def spocitej_cetnosti_slov(slova):
    cetnosti = {}

    for slovo in slova:
        cetnosti[slovo] = cetnosti.get(slovo, 0) + 1

    return cetnosti


def najdi_nejcastejsi_slovo(cetnosti):
    if not cetnosti:
        return None

    nejcastejsi = max(cetnosti, key=cetnosti.get)
    if cetnosti[nejcastejsi] <= 1:
        return None

    return nejcastejsi


def normalizuj_vyhledavane_slovo(slovo):
    nalezena_slova = najdi_slova(slovo)
    return nalezena_slova[0] if nalezena_slova else ""


def main():
    print("Text analysis")
    vstup = input()

    slova = najdi_slova(vstup)
    cetnosti = spocitej_cetnosti_slov(slova)

    print(f"Počet znaků: {len(vstup)}")
    print(f"Počet slov: {len(slova)}")
    print(f"Počet vět: {vstup.count('.') + vstup.count('!') + vstup.count('?')}")

    nejcastejsi_slovo = najdi_nejcastejsi_slovo(cetnosti)
    if nejcastejsi_slovo is not None:
        print(f"Nejčastější slovo: {nejcastejsi_slovo}")
        print(f"Počet výskytů: {cetnosti[nejcastejsi_slovo]}")
    else:
        print("Nejčastější slovo neexistuje")

    print(f"Počet samohlásek: {spocitej_samohlasky(vstup)}")
    print(f"Počet souhlásek: {spocitej_souhlasky(vstup)}")

    if slova:
        nejkratsi_slovo = min(slova, key=len)
        nejdelsi_slovo = max(slova, key=len)
        print(f"Nejkratší slovo: {nejkratsi_slovo}")
        print(f"Nejdelší slovo: {nejdelsi_slovo}")
    else:
        print("Nejkratší slovo:")
        print("Nejdelší slovo:")

    print(f"Počet malých písmen: {sum(1 for znak in vstup if znak.islower())}")
    print(f"Počet velkých písmen: {sum(1 for znak in vstup if znak.isupper())}")

    hledane_slovo = normalizuj_vyhledavane_slovo(
        input("Napiš slovo, které chceš najít: ")
    )
    pocet_vyskytu_slova = slova.count(hledane_slovo) if hledane_slovo else 0
    print(f"Slovo {hledane_slovo} se v textu nachází {pocet_vyskytu_slova}!")

    input("Stiskni Enter pro ukončení programu...")


if __name__ == "__main__":
    main()
git --version

