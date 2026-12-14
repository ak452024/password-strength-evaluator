# Egyszerű Python terminál alkalmazás jelszavak erősségének megvizsgálásához és azon alkalmazott GitHub Actions workflow a CI/CD pipeline működésének rövid demonstrálásához


## Funkcionalitás

- Jelszó hosszának vizsgálata
- Szöveges karakter változatossága
- Gyakori szavak észlelése
- Karakterismétlés észlelése
- Szekvenciális séma megállapítása
- Jelszó entrópia becslés
- Összesített jelszó-erősség értékelés (0-tól 100-ig)

## Követelmények

- Python 3.11 vagy újabb

## Az alkalmazás futtatása helyi Python interpreter-rel

1. Bontsa ki a letöltött Zip-állományt
2. Nyissa meg a projekt gyökér mappáját egy Python kompatibilis IDE-val vagy navigáljon a mappába a termináljából
3. Futtassa a `password_checker.py` programot az IDE-n belül vagy a terminálban a `python3 password_checker.py` paranccsal


## CI/CD

A GitHub Actions a következő feladatokat automatizálja a ./workflows/main.yml file tartalma szerint:

- unit tesztek
- sikeres pipeline lefutás után a repóban található file-ok közzététele a projekt GitHub oldalán letölthető Zip tömörített állományként, mely egy helyi Python3 interpreterben futtatható.

## Megjegyzések

Minden szöveg a projekten belül angolul van. Kereskedelmi forgalomban lévő nagyméretű nyelvi modellek igénybe lettek véve a projekt kivitelezéséhez.

