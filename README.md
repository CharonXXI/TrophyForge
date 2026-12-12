# Trophy Forge

**Éditeur de trophées PS3 pour Mac et Windows**, avec des dates d'obtention cohérentes et l'envoi direct sur la console.

Trophy Forge reprend le principe de [PS3TrophyIsGood](https://github.com/darkautism/PS3TrophyIsGood) (débloquer des trophées et changer leurs dates), le réécrit en Python avec une interface moderne, et ajoute tout ce qu'il fallait jusqu'ici faire à la main avec Bruteforce Save Data, FileZilla et multiMAN :

- **dates réalistes** : sessions de jeu en soirée et le week-end, ordre de l'histoire, platine juste après le dernier trophée, DLC joués à part, jamais avant la sortie du jeu ;
- **copie de la progression d'un vrai joueur** depuis PSNProfiles, légèrement décalée ;
- **rareté et trophées devenus impossibles** (serveurs fermés), lus sur PSTHC et PSNProfiles ;
- **adaptation automatique à ton compte et à ta console** (ID de compte, IDPS, signature `PARAM.PFD`) ;
- **liaison directe avec la PS3** par FTP : tes jeux, tes trophées, tes sauvegardes, au bon endroit, sans FileZilla ;
- **inscription dans l'index de la console**, l'étape que les autres outils oublient et qui empêche un jeu jamais lancé d'apparaître ;
- traduction des trophées en français, bibliothèque de ton stock de sets, thème façon XMB.

| Éditeur | Bibliothèque du stock |
|---|---|
| ![Éditeur](docs/img/editeur.png) | ![Bibliothèque](docs/img/bibliotheque.png) |

| Ma PS3 : tes jeux sur la console | Explorateur de la PS3 |
|---|---|
| ![Ma PS3](docs/img/ma_ps3.png) | ![Explorateur](docs/img/explorateur.png) |

**Infos en ligne** sur 007 Legends : PSTHC signale que le platine n'est plus faisable (serveurs fermés), PSNProfiles fournit la rareté des 51 trophées. Le ⛔ apparaît ensuite dans l'éditeur et la bibliothèque.

![Infos en ligne PSTHC / PSNProfiles](docs/img/en_ligne.png)

📖 **[Guide complet des fonctions, avec une capture pour chacune](docs/GUIDE.md)** : éditeur, dates cohérentes, traduction, platine instantané, bibliothèque, envoi sur la PS3, explorateur, sauvegardes…

> **À lire avant tout.** Trophy Forge sert à gérer **ta collection hors ligne** sur ta propre console jailbreakée. Il n'envoie rien au PlayStation Network et n'aide pas à le faire : dès qu'un profil se synchronise avec le PSN, Sony remplace les listes de la console par celles de ses serveurs. Modifier ses trophées est contraire aux conditions d'utilisation de Sony ; tu l'utilises à tes risques.

---

## Sommaire

1. [Ce qu'il te faut](#1-ce-quil-te-faut)
2. [Installer Trophy Forge](#2-installer-trophy-forge)
3. [Préparer la PS3](#3-préparer-la-ps3)
4. [Premier lancement : relier l'app à la PS3](#4-premier-lancement--relier-lapp-à-la-ps3)
5. [Mettre un jeu sur la PS3, pas à pas](#5-mettre-un-jeu-sur-la-ps3-pas-à-pas)
6. [Toutes les fonctions de l'app](#6-toutes-les-fonctions-de-lapp)
7. [Dépannage](#7-dépannage)
8. [Comment ça marche (technique)](#8-comment-ça-marche-technique)
9. [Crédits et licence](#9-crédits-et-licence)

---

## 1. Ce qu'il te faut

**Côté PS3**
- une PS3 en **CFW** (testé sur Evilnat 4.93 CEX). Le HEN n'a pas été testé ;
- **webMAN MOD** installé (pour le FTP). multiMAN marche aussi, mais seulement quand il est ouvert ;
- la PS3 et l'ordinateur sur **le même réseau** (même box, Wi-Fi ou câble).

**Côté ordinateur**
- **macOS 11** ou plus récent, ou **Windows 10 / 11** ;
- des dossiers de trophées (`NPWRxxxxx_00`) : ceux de ta console, ou un pack de sets récupérés ailleurs.

---

## 2. Installer Trophy Forge

### Option A : la version prête à l'emploi (conseillée)

Va dans l'onglet **[Releases](../../releases)** du dépôt et télécharge :
- **`TrophyForge-Windows.zip`** : décompresse-le, puis lance `TrophyForge.exe` dans le dossier `TrophyForge` ;
- **`TrophyForge-macOS.zip`** : décompresse-le et glisse **Trophy Forge.app** dans Applications.

L'app n'est pas signée par Apple ni par Microsoft, donc le système te prévient au premier lancement :
- **Mac** : clic droit sur l'app → **Ouvrir** → **Ouvrir**. Si macOS dit qu'elle est « endommagée », lance une fois dans le Terminal :
  `xattr -dr com.apple.quarantine "/Applications/Trophy Forge.app"`
- **Windows** : sur l'écran bleu SmartScreen, clique **Informations complémentaires** → **Exécuter quand même**.

> Pas encore de release ? Elles sont construites automatiquement par GitHub (onglet **Actions**) dès qu'une version est taguée. Tu peux aussi prendre l'option B.

### Option B : depuis les sources

1. Installe **Python 3.9 ou plus récent** depuis [python.org](https://www.python.org/downloads/). Sous Windows, coche **« Add python.exe to PATH »**.
2. Télécharge le dépôt (**Code → Download ZIP**) et décompresse-le.
3. Lance :
   - **Mac** : double-clic sur `Lancer Trophy Forge (Mac).command` (clic droit → Ouvrir la première fois) ;
   - **Windows** : double-clic sur `Lancer Trophy Forge (Windows).bat`.

Le premier lancement installe Qt et la cryptographie (1 à 3 minutes). Les suivants sont immédiats.

Pour les développeurs : `pip install -r requirements.txt` puis `python -m ps3trophy`.

### Où sont mes fichiers ?

Trophy Forge crée un dossier **`PS3`** sur ton Bureau :

| Dossier | Contenu |
|---|---|
| `Trophees Stock/` | ton stock de sets `NPWRxxxxx_00` (à remplir toi-même) |
| `Ma PS3/Profil 0000000X/` | les trophées et sauvegardes récupérés de chaque profil de ta console |
| `Sauvegardes PS3/` | les sauvegardes complètes de profil |
| `_sauvegardes_ps3/` | ce qui était sur la console avant chaque envoi (pour revenir en arrière) |

Pour utiliser un autre dossier, définis la variable d'environnement `TROPHYFORGE_HOME`.

---

## 3. Préparer la PS3

À faire **une seule fois**.

### 3.1 Installer webMAN MOD

1. Copie le `.pkg` de webMAN MOD sur une clé USB en FAT32.
2. Sur la PS3 : **Jeu → Install Package Files** → installe-le, puis lance l'installateur (installation complète).
3. Redémarre : une notification « webMAN MOD » apparaît en haut à droite. Le serveur FTP tourne maintenant en permanence.

L'installateur peut ensuite être supprimé (Triangle → Supprimer). Garde le `.pkg` pour une réinstallation.

### 3.2 Choisir le profil de ta collection

Utilise **un profil réservé à ta collection** et **ne le connecte jamais au PSN**. Une connexion suffit pour que la console remplace tes listes par celles des serveurs de Sony (souvent vides) : tu perdrais tes trophées.

### 3.3 Lancer un jeu une fois sur ce profil

Sur un profil tout neuf, la console n'a pas encore créé son **index des listes de trophées**. Lance **n'importe quel jeu que tu possèdes** jusqu'au menu principal, puis quitte-le. C'est à faire une seule fois par profil : ensuite, Trophy Forge peut ajouter n'importe quel autre jeu, même un jeu que tu n'as pas.

### 3.4 Noter l'IDPS de la console

L'**IDPS** est l'identifiant unique de ta PS3 (32 caractères hexadécimaux). La console refuse d'afficher une liste de trophées qui n'est pas signée avec lui.

CFW Evilnat : dans le menu des outils ajouté par le CFW, **Afficher les IDs** (*Show IDPS*).

> Garde ton IDPS pour toi : ne le publie pas et ne partage pas de capture où il apparaît.

### 3.5 Connaître l'adresse IP de la PS3

**Paramètres → Paramètres réseau → Paramètres et état de la connexion.** Trophy Forge sait aussi la trouver tout seul (bouton « Chercher ma PS3 »).

---

## 4. Premier lancement : relier l'app à la PS3

1. Ouvre Trophy Forge → **Fichier → Ma PS3** (`Cmd+P` sur Mac, `Ctrl+P` sur Windows).
2. Clique **Chercher ma PS3** : l'app scanne ton réseau et se connecte. Le voyant passe au **vert**.
   (Ou tape l'IP à la main, port 21, puis **Se connecter**.)
   Sous Windows, accepte la demande du pare-feu la première fois.
3. Choisis ton **profil** dans la liste. L'app affiche son nom et le **compte PSN** associé, lu directement sur la console.
4. Clique **ID console (IDPS)…** et tape ton IDPS. L'app le **vérifie** sur une liste créée par ta console : le bouton affiche **✓** s'il est correct. Un IDPS faux est refusé.
5. Clique **Sauvegarde complète du profil** : trophées, sauvegardes de jeux, licences et réglages sont copiés sur l'ordinateur, dans `PS3/Sauvegardes PS3/`. Fais-le avant tout essai.

---

## 5. Mettre un jeu sur la PS3, pas à pas

C'est la méthode qui fonctionne de bout en bout, testée sur console.

### Étape 1 : choisir le jeu
**Ma PS3 → Mes jeux → ＋ Ajouter un jeu du stock…** → choisis le set dans la bibliothèque → **Utiliser ce set**.
Il apparaît dans *Mes jeux* avec l'état **⬆ pas encore sur la PS3**.

### Étape 2 : créer les dates
Sélectionne-le → **✎ Ouvrir / dater**. Dans l'éditeur, deux façons de faire :

- **Copier un vrai joueur** : **Avancé → Infos en ligne…** → mode *PSNProfiles* → **Rechercher** → dans le navigateur, ouvre la page du jeu d'un joueur qui l'a fini → réglages *décaler de X jours* et *± minutes* → **Copier la progression de ce joueur**.
- **Générer des dates cohérentes** : **Avancé → Dates cohérentes…** → date de début, heures pour le platine, sessions par semaine → **OK**.

Vérifie la liste, puis **Fichier → Enregistrer** (`Cmd/Ctrl+S`).
L'ancienne version est gardée dans `_sauvegardes_trophees/`.

### Étape 3 : envoyer
De retour dans **Mes jeux**, sélectionne le jeu → **⬆ Envoyer sur la PS3**. L'app affiche les dates du set (par exemple *09/11/2012 → 04/12/2012*) pour que tu confirmes que c'est la bonne version.

Pendant l'envoi, Trophy Forge fait automatiquement :
- l'adaptation du set **à ton compte et à ta console** (ID de compte, IDPS, signature) ;
- la sauvegarde de ce qui était sur la console ;
- l'envoi des fichiers, le `PARAM.PFD` en dernier, avec les bons droits d'accès ;
- la suppression des **fichiers parasites** (`._…`, `.DS_Store`) que macOS ou une clé USB ont pu ajouter ;
- l'**inscription du jeu dans l'index** de la console (`_TROPSYS_`).

### Étape 4 : reconstruire la base de données
Quand un jeu est nouveau sur le profil, l'app propose de **reconstruire la base de données** et redémarre la PS3. La méthode la plus sûre reste le **mode Recovery** :
1. Éteins la PS3.
2. Laisse le doigt sur Power : 1er bip, 2e bip, puis **double bip** (environ 10 s). Lâche.
3. Branche la manette en USB, appuie sur PS.
4. **4. Reconstruire la base de données.** Tes jeux, sauvegardes et trophées sont conservés.

### Étape 5 : vérifier
Ouvre la **collection de trophées**, profil **hors ligne**. Le jeu y est, avec tes dates.

### Variante : par clé USB (comme dans les tutoriels PS3TrophyIsGood)
**Mes jeux → Copier sur clé USB…** (clé en FAT32). Puis, sur la PS3, avec le gestionnaire de fichiers de multiMAN : copie `/dev_usb000/TROPHEES/NPWRxxxxx_00` dans `/dev_hdd0/home/0000000X/trophy/`, et reconstruis la base. Attention : cette méthode ne met pas à jour l'index. Pour un jeu jamais lancé sur le profil, passe plutôt par **Envoyer sur la PS3**.

---

## 6. Toutes les fonctions de l'app

> Le **[guide des fonctions](docs/GUIDE.md)** détaille chacune d'elles avec une capture d'écran. Résumé :

> **Nouveau : mode hors ligne.** PS3 éteinte, *Ma PS3* travaille sur les copies de ta dernière connexion : tu dates, ajoutes et re-signes tes jeux, et l'app propose de tout envoyer à la prochaine connexion ([détails](docs/GUIDE.md#30-mode-hors-ligne--préparer-sans-la-ps3)).

### Éditeur (fenêtre principale)
- **Fichier → Ouvrir** un dossier `NPWRxxxxx_00`, ou glisse-le dans la fenêtre.
- **Double-clic** sur un trophée : le débloquer ou le verrouiller. Le platine suit automatiquement (il ne tombe qu'avec tous les trophées du jeu de base ; les DLC ne comptent pas).
- **Double-clic sur une date** pour la modifier.
- Couleurs : verrouillé, obtenu, synchronisé (rose : intouchable, comme dans PS3TrophyIsGood). Colonne *Origine* : jeu de base ou pack DLC.
- Marqueurs 🌐 (trophée en ligne) et ⛔ (devenu impossible), avec leur raison en info-bulle. Clic droit : régler la date de fermeture des serveurs d'un trophée.
- **Fichier → Thème sombre (XMB)** : à décocher pour l'apparence classique de PS3TrophyIsGood.

### Menu Avancé
| Fonction | Ce qu'elle fait |
|---|---|
| Platine instantané | débloquer tous les trophées restants avec des dates générées (sessions de jeu crédibles) |
| Dates cohérentes… | générer un parcours réaliste (sessions, ordre de l'histoire, DLC, fermeture des serveurs) |
| Infos en ligne (PSTHC / PSNProfiles)… | rareté, date de sortie, trophées en ligne ou impossibles, copie de la progression d'un joueur. Mode *Auto* : PSTHC pour savoir si le platine est encore faisable, PSNProfiles pour la rareté |
| Traduire en français (PSTHC)… | remplace les noms et descriptions par la version française (aperçu avant validation) |
| Adapter ce set à mon compte… | ID de compte, n° de profil, IDPS, date de création de ton compte PSN (aucun trophée ne sera daté avant). Bouton *Lire depuis un PARAM.SFO* pour récupérer ton ID dans une sauvegarde |
| Date de création de la liste… | date à laquelle le jeu a « installé » ses trophées |
| Infos du set / vérifier la signature | compte, dates, signature valide ou non, incohérences détectées |
| Vérifier tout mon profil… | parcourt tous tes sets : chevauchements d'horaires, nuits blanches, trop de platines en une semaine, trophées avant la création du compte |

### Bibliothèque (`Cmd/Ctrl+B`)
- Tout ton `Trophees Stock` en **grille de jaquettes** ou en liste, avec recherche par nom ou NPWR, et des pastilles : ✓ 100 %, x/y, ⛔, 🌐, DLC.
- **Préparer la sélection en lot** : plusieurs jeux d'affilée, sans chevauchement, comme un vrai historique.
- **Infos en ligne pour la sélection** : rareté, trophées impossibles et traduction, jeu par jeu.
- **Ranger le stock** : décompresse les `.rar`, `.zip` et `.7z`, remonte les sets cachés dans des sous-dossiers, isole les doublons.

### Ma PS3 (`Cmd/Ctrl+P`)
- **Mes jeux** : tous les jeux du profil avec leurs trophées, le platine, leur sauvegarde et leur état (*✓ identique à la PS3*, *✎ modifié — à envoyer*, *⬆ pas encore sur la PS3*), plus une case *Objectif platine*. Boutons : Actualiser, Ouvrir / dater, Envoyer, Redémarrer la PS3, Ajouter du stock, Copier sur clé USB, sauvegarder ou restaurer les saves d'un jeu.
- **Envoyer un dossier** : envoyer des sets préparés ailleurs.
- **Explorateur PS3** : naviguer dans le disque de la console avec des raccourcis (Mon profil, Trophées, Sauvegardes, Jeux, ISO, clé USB), télécharger, envoyer par glisser-déposer, créer et supprimer. `/dev_flash` (le système) et les dossiers de profil entiers sont protégés.
- **Sauvegarde complète du profil**, **ID console (IDPS)**, **Chercher ma PS3**.

---

## 7. Dépannage

| Problème | Solution |
|---|---|
| Le jeu n'apparaît pas dans la collection | Vérifie que l'IDPS est en ✓ ; renvoie le jeu depuis **Mes jeux** (pas par FileZilla), puis reconstruis la base en **mode Recovery**. Le profil doit avoir eu au moins un jeu lancé normalement (voir 3.3). |
| Les trophées ont disparu après une connexion au PSN | Normal : la synchronisation les a remplacés. Renvoie tes jeux depuis **Mes jeux** et ne connecte plus ce profil. |
| « Chercher ma PS3 » ne trouve rien | La PS3 doit être allumée, sur le même réseau, avec webMAN MOD (ou multiMAN ouvert). Sous Windows, autorise Trophy Forge dans le pare-feu. Sinon, tape l'IP à la main. |
| Erreur « délai dépassé » | La PS3 répond lentement : l'app se reconnecte et réessaie toute seule. Si ça persiste, rapproche-toi de la box ou passe en câble. |
| « Adaptation impossible » sur un set | Un fichier est abîmé (souvent un téléchargement coupé). **Actualiser depuis la PS3** le remplace par la version de la console. |
| Le navigateur intégré ne s'ouvre pas | Utilise le secours : **Ouvrir dans mon navigateur**, sélectionne toute la page de trophées (`Cmd/Ctrl+A`, `Cmd/Ctrl+C`) puis **Coller la page copiée**. |
| Les dates d'un jeu semblent incohérentes | Un set du stock garde les dates de son ancien propriétaire. Régénère-les ou copie un joueur avant d'envoyer. |
| Les `.rar` ne se décompressent pas sous Windows | Installe [7-Zip](https://www.7-zip.org/). |

En cas de souci, le journal de l'app se trouve dans le dossier de données :
`~/Library/Application Support/TrophyForge` (Mac) ou `%APPDATA%\TrophyForge` (Windows).

---

## 8. Comment ça marche (technique)

### Les fichiers d'une liste de trophées
`dev_hdd0/home/0000000X/trophy/NPWRxxxxx_00/` contient :

| Fichier | Rôle |
|---|---|
| `TROPCONF.SFM` | liste des trophées : noms, descriptions, types, platine, groupes DLC (`gid`) |
| `TROPUSR.DAT` | état de chaque trophée et date d'obtention (µs depuis le 01/01/0001, UTC) |
| `TROPTRNS.DAT` | journal des obtentions, **chiffré** |
| `PARAM.SFO` | identifiant du jeu et **ID de compte** |
| `PARAM.PFD` | **signature** de tous les fichiers ci-dessus |

### La signature
`PARAM.PFD` contient, pour chaque fichier, des HMAC-SHA1 calculés avec des clés connues (celles de pfdtool). Pour `PARAM.SFO`, deux d'entre eux dépendent du **numéro de profil** et de l'**IDPS** de la console. C'est pour ça qu'un set signé pour une autre console, ou avec un IDPS nul, n'est pas affiché. Trophy Forge réimplémente cet algorithme en Python (vérifié octet par octet contre des fichiers produits par une vraie console), ainsi que le chiffrement de `TROPTRNS.DAT`.

### L'index des listes (`_TROPSYS_`)
`trophy/_TROPSYS_/TROPSYS.DAT` (chiffré et signé de la même façon) liste les jeux connus du profil. Un jeu s'y inscrit **quand il est lancé** pour la première fois. Copier un dossier de trophées ne suffit donc pas : sans cette inscription, la reconstruction de la base l'ignore. Trophy Forge déchiffre l'index, y ajoute un enregistrement de 96 octets pour chaque nouveau jeu, puis le re-chiffre et le re-signe. Il faut qu'au moins un jeu y soit déjà, d'où l'étape 3.3.

### La base de données du système
Le menu des trophées ne lit pas les dossiers directement, mais des fiches de la base de données (`dev_hdd0/mms`). D'après nos tests, la **reconstruction de la base** (mode Recovery, option 4) recrée ces fiches pour les jeux inscrits dans l'index, et ignore les autres. Par précaution, Trophy Forge supprime aussi les fichiers parasites (`._…`, `.DS_Store`) que macOS ajoute sur les clés USB et qu'aucune liste créée par la console ne contient.

### Les autres détails corrigés
- **Date d'installation de la liste** (bloc 7 de `TROPUSR.DAT`) : souvent vide dans les sets partagés. Trophy Forge la remplit.
- **Mêmes dates** dans `TROPUSR.DAT` et `TROPTRNS.DAT` (PS3TrophyIsGood tirait deux hasards différents).
- **Fuseau horaire** avec heure d'été et d'hiver ; aucun trophée avant le 2 juillet 2008 (arrivée des trophées sur PS3) ni avant la sortie du jeu.

### Arborescence du code
```
ps3trophy/
  gui.py        interface (éditeur, bibliothèque, Ma PS3)
  trophyset.py  lecture et écriture d'une liste (TROPUSR, TROPTRNS, TROPCONF, PARAM.SFO)
  pfd.py        signature PARAM.PFD et chiffrement des fichiers protégés
  tropsys.py    index _TROPSYS_ des listes du profil
  generator.py  dates cohérentes, copie de la progression d'un joueur
  rarete.py     lecture des pages PSTHC et PSNProfiles
  online.py     fenêtre « Infos en ligne » ; webgrab.py : navigateur intégré (processus séparé)
  ps3ftp.py     FTP avec la PS3 (webMAN / multiMAN)
  library.py    stock, traitement par lots, vérification du profil
  paths.py      emplacements des fichiers selon le système
  theme.py      thème XMB et classique
tests/          tests automatiques (pytest)
```

Lancer les tests : `pip install pytest pyftpdlib`, puis `pytest` (`QT_QPA_PLATFORM=offscreen` sur une machine sans écran). Pour tester aussi la signature sur un vrai set : `TF_SAMPLE_SET=/chemin/NPWRxxxxx_00 pytest`.

Compiler l'app : `pip install pyinstaller` puis `pyinstaller TrophyForge.spec`. GitHub Actions le fait pour Mac et Windows à chaque version taguée `vX.Y`.

---

## 9. Crédits et licence

- [PS3TrophyIsGood](https://github.com/darkautism/PS3TrophyIsGood) et TROPHYParser de **darkautism** (MIT) : l'idée d'origine et le format des fichiers.
- **pfdtool** de **flatz** et [pfd_sfo_tools](https://github.com/bucanero/pfd_sfo_tools) de **bucanero** : l'algorithme de signature `PARAM.PFD`.
- [Apollo Save Tool](https://github.com/bucanero/apollo-ps3) de **bucanero** : référence pour la re-signature des trophées.
- [PSTHC](https://www.psthc.fr) et [PSNProfiles](https://psnprofiles.com) : rareté, guides et historiques de joueurs, consultés dans ton navigateur.

Code publié sous licence **MIT** (voir [LICENSE](LICENSE)).

PlayStation, PS3 et PSN sont des marques de Sony Interactive Entertainment. Ce projet n'est ni affilié à Sony ni approuvé par Sony, et il ne contient aucun fichier de trophées, de jeu ou de firmware.
