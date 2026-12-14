# Python terminál alkalmazás jelszavak erősségének megvizsgálásához és azon alkalmazott GitHub Actions workflow a CI/CD pipeline működésének rövid demonstrálásához


## Funkcionalitás

- bevitt karakterek elrejtése 
- jelszó hosszának vizsgálata
- szöveges karakterek változatossága
- ismert leggyakoribb gyenge jelszavak észlelése (egy halmaz tartalmazza ezeket a forráskódban)
- karakterismétlés észlelése
- szekvenciális séma megállapítása
- jelszó entrópia becslés (bitekben)
- összesített jelszó-erősség értékelés (0-tól 100-ig)

## Követelmények

- Python 3.11 vagy újabb

## Az alkalmazás futtatása helyi IDE segítségével

1. bontsa ki a letöltött Zip-állományt
2. nyissa meg a projekt gyökér mappáját egy Python kompatibilis IDE-val
3. futtassa a `password_checker.py` programot az IDE-n belül

## CI/CD

A GitHub Actions a repóban végzett módosítást követően a következő feladatokat automatizálja a `./workflows/main.yml` file tartalma szerint:

- unit tesztek
- sikeres pipeline lefutás után az eredmény artifact egy Zip állomány `password-strength-evaluator.zip` néven, melyben az összes, a repóban található file megtalálható.

## Megjegyzések

Minden szöveg a projekten belül angolul van, kivéve ennek a dokumentumnak a tartalmát. Kereskedelmi forgalomban lévő nagyméretű nyelvi modellek segítsége igénybe lett véve a projekt kivitelezésekor. A `README.md` dokumentumot írta: Krizanic Alen (B16VT1)
