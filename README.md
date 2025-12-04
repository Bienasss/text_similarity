# Teksto Panašumų Paieškos Sistema

Paprasta teksto panašumų paieškos sistema, kuri naudoja **TF-IDF** (Term Frequency-Inverse Document Frequency) reprezentaciją ir **cosine similarity** panašumo matą.

## Aprašymas

Sistema leidžia:
- Priimti naudotojo užklausą (teksto fragmentą)
- Palyginti ją su iš anksto pateiktų dokumentų ar sakinių rinkiniu
- Pagal panašumo įvertį (cosine similarity) surasti ir grąžinti labiausiai panašius sakinius/dokumentus

## Technologijos

- **Python 3**
- **scikit-learn** - TF-IDF vektorizacija ir cosine similarity skaičiavimas
- **numpy** - skaitiniai skaičiavimai

## Instaliacija

1. Įdiekite reikalingas bibliotekas:
```bash
pip install -r requirements.txt
```

## Naudojimas

### Interaktyvus režimas

Paleiskite demonstracinį scriptą:
```bash
python demo.py
```

Sistema įkels dokumentus iš `documents.txt` failo ir leis interaktyviai ieškoti panašių dokumentų.

### Programinis naudojimas

```python
from text_similarity import TextSimilaritySearch

# Sukurkite dokumentų sąrašą
documents = [
    "Python yra populiari programavimo kalba.",
    "Mašininis mokymasis yra dirbtinio intelekto šaka.",
    "Duomenų analizė padeda suprasti didelius duomenų kiekius."
]

# Sukurkite paieškos sistemą
search_system = TextSimilaritySearch(documents)

# Ieškokite panašių dokumentų
results = search_system.search("programavimo kalba", top_k=3)

# Rezultatai: [(dokumentas, panašumo_įvertis, indeksas), ...]
for document, similarity, idx in results:
    print(f"Panašumas: {similarity:.2%} - {document}")
```

## Failų struktūra

- `text_similarity.py` - pagrindinis modulis su `TextSimilaritySearch` klase
- `demo.py` - demonstracinis scriptas su interaktyvia paieška
- `documents.txt` - pavyzdiniai dokumentai (vienas dokumentas vienoje eilutėje)
- `requirements.txt` - Python priklausomybės

## Kaip veikia

1. **TF-IDF vektorizacija**: Dokumentai transformuojami į TF-IDF vektorius, kurie atspindi žodžių svarbą kiekviename dokumente
2. **Cosine similarity**: Skaičiuojamas kampas tarp užklausos vektoriaus ir kiekvieno dokumento vektoriaus
3. **Rezultatų rūšiavimas**: Dokumentai rikiuojami pagal panašumo įvertį (nuo didžiausio iki mažiausio)

## Pavyzdžiai

### Pavyzdys 1: Paieška pagal temą
```
Užklausa: "dirbtinis intelektas"
Rezultatai: Dokumentai apie AI, mašininį mokymąsi, ir pan.
```

### Pavyzdys 2: Paieška pagal konkrečius žodžius
```
Užklausa: "programavimo kalba"
Rezultatai: Dokumentai, kuriuose minimos programavimo kalbos
```

## Autorius

Sukurta kaip studijų projekto dalis apie informacijos paiešką ir teksto modeliavimą.

## Licencija

GNU General Public License v3.0

