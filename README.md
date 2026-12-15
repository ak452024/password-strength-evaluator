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

## CI/CD

A GitHub Actions a repóban végzett módosítást követően a következő feladatokat automatizálja a `.github/workflows/main.yml` file tartalma szerint:

- unit tesztek
- sikeres pipeline lefutás után az eredmény artifact egy Zip állomány `password-strength-evaluator.zip` néven, melyben a következő file-ok találhatók: `password_checker.py`, `README.md`, `requirements.txt`

## Megjegyzések

Minden szöveg a projekten belül angolul van, kivéve ennek a dokumentumnak a tartalmát. Kereskedelmi forgalomban lévő nagyméretű nyelvi modellek használatba lettek véve a projekt kivitelezésekor. A `README.md` dokumentumot írta: Krizanic Alen (B16VT1)
