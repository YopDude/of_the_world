# Of the World – French translation / Traduction française

Fan translation of Of the World into French, for game version **1.6.2**.

[English](#english) · [Français](#français)

---

## English

### Play it

Use the [patcher](https://yopdude.github.io/of_the_world/patcher/): load your ROM, tick "French translation", download.

Or apply `of-the-world-1.6.2-fr.ips` yourself with any IPS tool (Floating IPS, Rom Patcher JS…) on a clean v1.6.2 ROM.

Found a typo, a line that sounds off, or text spilling out of a box? Open an issue, with a screenshot if you can.

### Files

| File | What it does |
| --- | --- |
| `of-the-world-1.6.2-text.xlsx` | All the game's text. English next to French. **This is the file you edit.** Spoilers: it's the whole script. |
| `of-the-world-1.6.2-fr.ips` | The finished patch. |
| `apply_translation.py` | Writes the French from the spreadsheet into a copy of the ROM. |
| `rewrap.py` | Re-wraps French lines that are too wide for their text box. |
| `make_ips.py` | Turns the translated ROM into an `.ips` patch. |
| `map_rom.py`, `scan_text.py` | Only needed when the game gets an update (see below). |

### Editing the text

Open the spreadsheet and go to the **Dialogue** sheet. Only change the **French** column (and Reviewer notes if you want to leave a comment).

- `" / "` (space, slash, space) is a line break, or the next choice in a menu.
- The French can't be longer than the English. The **Fit check** column tells you if it fits.
- Line width: 15 characters per line when a portrait is shown, 18 without.
- The rows are in the order the text sits in the ROM, not story order.

The **Read me** sheet has the full details.

### Building the patch

You need Python 3, the openpyxl package (`pip install openpyxl`) and a clean v1.6.2 ROM. The ROM isn't in this repo and never should be.
Its SHA-1 should be `b4e86d811719b20c72359a6fb79f64431d962594`.

Put the ROM in this folder as `of-the-world-1.6.2.gbc`, then:

```
# 1. (optional) re-wrap lines that are too wide
python3 rewrap.py of-the-world-1.6.2-text.xlsx of-the-world-1.6.2-text.xlsx

# 2. write the French into a copy of the ROM
python3 apply_translation.py of-the-world-1.6.2.gbc of-the-world-1.6.2-text.xlsx of-the-world-1.6.2-fr.gbc

# 3. play-test of-the-world-1.6.2-fr.gbc in an emulator, then make the patch
python3 make_ips.py of-the-world-1.6.2.gbc of-the-world-1.6.2-fr.gbc of-the-world-1.6.2-fr.ips
```

Step 2 prints a line for every string it had trouble with:

- `TOO LONG`: the French doesn't fit and was left in English. Shorten it.
- `TOO WIDE`: a line runs into the box border. Shorten it or run `rewrap.py`.
- `SKIP`: the ROM doesn't match the spreadsheet. Wrong version, or not a clean ROM.

To send your changes, open a pull request with the updated spreadsheet (and the new `.ips` if you built one).

### When the game updates

```
python3 map_rom.py old.gbc new.gbc of-the-world-1.6.2-text.xlsx of-the-world-X.Y.Z-text.xlsx X.Y.Z
```

This moves every line to where it sits in the new version. Lines that were cut go to a "Removed in X.Y.Z" sheet. New lines are added with an empty French cell and a "New in X.Y.Z" note. Translate those, then build the patch as above.

---

## Français

### Jouer

Utilisez le [patcher](https://yopdude.github.io/of_the_world/patcher/) : chargez votre ROM, cochez « French translation », téléchargez.

Ou appliquez `of-the-world-1.6.2-fr.ips` vous-même avec n'importe quel outil IPS (Floating IPS, Rom Patcher JS…) sur une ROM v1.6.2 non modifiée.

Une faute, une phrase bizarre, du texte qui dépasse de la boîte ? Ouvrez une issue, avec une capture d'écran si possible.

### Les fichiers

| Fichier | Rôle |
| --- | --- |
| `of-the-world-1.6.2-text.xlsx` | Tout le texte du jeu, l'anglais à côté du français. **C'est le fichier à modifier.** Attention, spoilers : c'est le script complet. |
| `of-the-world-1.6.2-fr.ips` | Le patch final. |
| `apply_translation.py` | Écrit le français du tableur dans une copie de la ROM. |
| `rewrap.py` | Remet à la ligne les lignes trop larges pour la boîte de texte. |
| `make_ips.py` | Crée un patch `.ips` à partir de la ROM traduite. |
| `map_rom.py`, `scan_text.py` | Seulement utiles quand le jeu reçoit une mise à jour (voir plus bas). |

### Modifier le texte

Ouvrez le tableur, onglet **Dialogue**. Ne modifiez que la colonne **French** (et Reviewer notes pour laisser un commentaire).

- `" / "` (espace, barre oblique, espace) = retour à la ligne, ou choix suivant dans un menu.
- Le français ne peut pas être plus long que l'anglais. La colonne **Fit check** indique si ça rentre.
- Largeur : 15 caractères par ligne avec un portrait, 18 sans.
- Les lignes sont dans l'ordre de la ROM, pas dans l'ordre de l'histoire.

L'onglet **Read me** donne tous les détails (en anglais).

### Créer le patch

Il faut Python 3, le module openpyxl (`pip install openpyxl`) et une ROM v1.6.2 non modifiée. La ROM n'est pas dans ce dépôt et ne doit jamais y être.
Son SHA-1 doit être `b4e86d811719b20c72359a6fb79f64431d962594`.

Placez la ROM dans ce dossier sous le nom `of-the-world-1.6.2.gbc`, puis :

```
# 1. (facultatif) remettre à la ligne les lignes trop larges
python3 rewrap.py of-the-world-1.6.2-text.xlsx of-the-world-1.6.2-text.xlsx

# 2. écrire le français dans une copie de la ROM
python3 apply_translation.py of-the-world-1.6.2.gbc of-the-world-1.6.2-text.xlsx of-the-world-1.6.2-fr.gbc

# 3. tester of-the-world-1.6.2-fr.gbc dans un émulateur, puis créer le patch
python3 make_ips.py of-the-world-1.6.2.gbc of-the-world-1.6.2-fr.gbc of-the-world-1.6.2-fr.ips
```

L'étape 2 affiche une ligne pour chaque texte qui pose problème :

- `TOO LONG` : le français ne rentre pas, le texte reste en anglais. Raccourcissez-le.
- `TOO WIDE` : une ligne déborde sur le bord de la boîte. Raccourcissez-la ou lancez `rewrap.py`.
- `SKIP` : la ROM ne correspond pas au tableur. Mauvaise version, ou ROM déjà modifiée.

Pour proposer vos modifications, ouvrez une pull request avec le tableur mis à jour (et le nouveau `.ips` si vous l'avez créé).

### Quand le jeu est mis à jour

```
python3 map_rom.py ancienne.gbc nouvelle.gbc of-the-world-1.6.2-text.xlsx of-the-world-X.Y.Z-text.xlsx X.Y.Z
```

Le script retrouve chaque ligne dans la nouvelle version. Les lignes supprimées vont dans un onglet « Removed in X.Y.Z ». Les nouvelles lignes sont ajoutées avec une case French vide et la note « New in X.Y.Z ». Traduisez-les, puis créez le patch comme plus haut.
