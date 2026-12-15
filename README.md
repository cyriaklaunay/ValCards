# ValCards

Jeu de cartes et de gestion d'équipe sur la scène pro Valorant, dans l'esprit des cartes FUT.
Chaque joueur a **une carte par saison**, calculée sur ses vraies stats [vlr.gg](https://www.vlr.gg) :
plus sa saison a été bonne, plus sa carte est forte.

Projet de fan, non officiel, sans lien avec Riot Games ni avec les clubs.

## Jouer

Le jeu tient dans `index.html` et charge `cards.json`. Il faut le servir en HTTP (pas en `file://`) :

```bash
python3 -m http.server 8000
```

Puis ouvrir http://localhost:8000. La progression est sauvegardée dans le navigateur (`localStorage`).

## Contenu du jeu

- **1 756 cartes, 540 joueurs**, saisons VCT 2021 à 2026, au moins 200 rounds joués dans la saison.
- **Raretés** : Bronze, Argent, Or, Élite (selon la note), Event (8 meilleurs ratings des tournois internationaux de l'année), Icône (meilleure saison des joueurs absents de la VCT en 2026).
- **Équipe de 5** avec postes, IGL et alchimie (bon poste, vrai IGL, coéquipiers du même club).
- **Stratégie** : map, côté de départ, tempo (Rush, Default, Lent) à choisir selon le style de l'adversaire (Agressif, Équilibré, Patient) et sa map forte.
- **Match simulé round par round**, avec une forme du jour aléatoire.
- **Mode saison** : 5 divisions, ligue de 8 équipes sur 7 semaines, playoffs, récompenses, montées et descentes.
- **Boosters** et **marché** (offres du jour, recrutement d'un joueur précis, revente, cours du jour).

## Comment les cartes sont calculées

`tools/build.py` lit les données de `data/` et produit `cards.json`.

- **Note globale** : rang du joueur parmi tous les pros de la même saison, sur un score combinant
  rating vlr (45 %), ACS (15 %), KAST (10 %), ADR (10 %), first kills moins first deaths (10 %) et clutchs (10 %),
  ramené vers la moyenne quand le joueur a peu de rounds.
  Répartition : 25 % Bronze (55-64), 30 % Argent (65-74), 30 % Or (75-84), 15 % Élite (85-94).
- **AIM** : ADR, kills par round, HS%. **ENT** : first kills. **UTI** : assists et KAST. **CLU** : clutchs.
- **Rôle** : déduit des agents joués dans la saison.
- **Club** : celui où le joueur a passé le plus de mois dans l'année, d'après l'historique de sa fiche vlr.gg.
- **IGL** : vlr.gg ne publie pas cette info. La liste est saisie à la main, saison par saison (`IGLY` dans `tools/build.py`),
  et chaque joueur peut la corriger dans le jeu depuis la fiche d'une carte.

## Mettre à jour les données

```bash
python3 tools/scrape.py data        # stats VCT par saison -> data/raw.json
python3 tools/scrape_intl.py data   # stats des tournois internationaux -> data/intl.json
python3 tools/teams.py data         # historique des clubs des joueurs retenus -> data/teams.json
python3 tools/build.py data cards.json
```

Les scripts font une pause d'environ une seconde entre chaque page pour ménager vlr.gg.
La récupération des clubs (540 fiches) prend une vingtaine de minutes.

## Limites connues

- vlr.gg n'a pas de stats internationales pour 2023 : pas de cartes Event cette année-là.
- La liste des IGL est incomplète (21 joueurs) : à enrichir dans `tools/build.py`.
- 32 cartes n'ont pas de club connu et portent l'étiquette « LIBRE ».
- Les visages sont dessinés automatiquement (maillot aux couleurs du club) : pas de photos.
- Le marché est solo : pas d'échange entre joueurs réels.
