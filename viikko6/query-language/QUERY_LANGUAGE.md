# Kyselykieli

Kyselykielellä muodostetaan pelaajia suodattava matcher. `parse(query)` muuntaa kyselymerkkijonon matcher-olioksi, jonka voi antaa `Statistics.matches()`-metodille.

## Syntaksi

| Ehto | Merkitys | Esimerkki |
| --- | --- | --- |
| `team = XXX` | Pelaajan joukkue on annettu tunnus. | `team = PHI` |
| `<attribuutti> >= <luku>` | Attribuutin arvo on vähintään luku. | `assists >= 10` |
| `<attribuutti> < <luku>` | Attribuutin arvo on pienempi kuin luku. | `goals < 10` |
| `not <ehto>` | Seuraavan yksittäisen ehdon negaatio. | `not team = PHI` |
| `<ehto> and <ehto>` | Molempien ehtojen tulee täyttyä. | `team = PHI and goals >= 10` |
| `<ehto> or <ehto>` | Vähintään yhden ehdoista tulee täyttyä. | `team = PHI or team = EDM` |

Tilastovertailuissa tuetut attribuutit ovat `goals`, `assists` ja `points`. `points` on pelaajan maalien ja syöttöjen summa.

Operaattorit kirjoitetaan pienillä kirjaimilla. Etusijajärjestys on:

1. `not` – koskee vain seuraavaa ehtoa
2. `and`
3. `or`

Esimerkiksi:

```text
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

Kysely tulkitaan kahdeksi `or`-vaihtoehdoksi. Kummankin vaihtoehdon sisäiset `and`-ehdot arvioidaan yhdessä:

```text
(team = PHI and assists >= 10 and goals < 10)
or
(team = EDM and points >= 50)
```

Yllä olevat sulkeet ovat vain havainnollistamista varten: kyselykieli ei tällä hetkellä tue sulkeita eikä kokonaisen ehtoryhmän negaatiota. Virheellinen kysely tai tuntematon attribuutti nostaa `ValueError`-poikkeuksen.

## Käyttö

```python
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)

for player in stats.matches(matcher):
    print(player)
```

## Toteutuksen rakenne

`parse()` käsittelee kyselyn ensin `or`-ryhminä ja jakaa kunkin ryhmän `and`-ehtoihin. Tämä toteuttaa kieliopin etusijajärjestyksen. Yksittäiset ehdot muunnetaan kutsuiksi olemassa olevaan `QueryBuilder`iin; parseri ei toteuta pelaajien vertailuja itse.

- Joukkue-ehto käyttää `QueryBuilder.plays_in()`-metodia.
- `>=`-ehto käyttää `QueryBuilder.has_at_least()`-metodia.
- `<`-ehto käyttää `QueryBuilder.has_fewer_than()`-metodia.
- `not` käyttää `QueryBuilder.not_()`-metodia, joka rakentaa olemassa olevan `Not`-matcher-olion.
- `and`-ryhmä muodostetaan ketjuttamalla ehdot samaan builderiin.
- `or`-vaihtoehdot yhdistetään `QueryBuilder.one_of()`-metodilla.

`QueryBuilder.build()` palauttaa valmiin matcher-puun. `Statistics.matches()` käy pelaajat läpi ja kutsuu matcher-puun `test(player)`-metodia jokaiselle pelaajalle.

```mermaid
flowchart LR
    Query["Kyselymerkkijono"] --> Parse["parse(query)"]
    Parse --> QB["QueryBuilder"]
    QB --> Tree["Matcher-puu"]
    Tree --> Matches["Statistics.matches(matcher)"]
    Matches --> Player["test(player)"]
    Player --> Result["Täsmäävät pelaajat"]
```

Esimerkkikyselyn matcher-puu:

```mermaid
flowchart TD
    Root["And"]
    Root --> Any["Or"]
    Any --> Phi["And: PHI-vaihtoehto"]
    Phi --> TeamPhi["PlaysIn(PHI)"]
    Phi --> Assists["HasAtLeast(10, assists)"]
    Phi --> Goals["HasFewerThan(10, goals)"]
    Any --> Edm["And: EDM-vaihtoehto"]
    Edm --> TeamEdm["PlaysIn(EDM)"]
    Edm --> Points["HasAtLeast(50, points)"]
```

`And`, `Or` ja `Not` kokoavat olemassa olevia matcher-olioita. Lehtimatcherit tarkistavat pelaajan joukkueen tai tilastoarvon; esimerkiksi `HasFewerThan` käyttää tiukkaa `<`-vertailua.
