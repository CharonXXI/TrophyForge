# Guide des fonctions de Trophy Forge

Chaque fonction de l'app, avec une capture et ce qu'elle fait exactement.

Les captures sont faites avec de vrais sets de trophées (007 Legends, Uncharted 2, The Last of Us, GTA V…) et les vraies données de [PSTHC](https://www.psthc.fr) et [PSNProfiles](https://psnprofiles.com). Le compte (`0123456789abcdef`), l'IDPS, l'adresse IP et le nom du profil (« Joueur ») sont fictifs.

> Raccourcis : sur Mac, `Cmd` ; sur Windows, `Ctrl`. Le guide écrit `Cmd/Ctrl`.

---

## Sommaire

**L'éditeur**
1. [La fenêtre principale](#1-la-fenêtre-principale)
2. [Menu Fichier](#2-menu-fichier)
3. [Menu Avancé](#3-menu-avancé)
4. [Débloquer un trophée et choisir sa date](#4-débloquer-un-trophée-et-choisir-sa-date)
5. [Clic droit : trophées en ligne et fermeture des serveurs](#5-clic-droit--trophées-en-ligne-et-fermeture-des-serveurs)
6. [Dates cohérentes](#6-dates-cohérentes)
7. [Infos en ligne (PSTHC / PSNProfiles)](#7-infos-en-ligne-psthc--psnprofiles)
8. [Traduire en français](#8-traduire-en-français)
9. [Platine instantané](#9-platine-instantané)
10. [Adapter ce set à mon compte](#10-adapter-ce-set-à-mon-compte)
11. [Date de création de la liste](#11-date-de-création-de-la-liste)
12. [Dates de début et de fin aléatoires](#12-dates-de-début-et-de-fin-aléatoires)
13. [Infos du set / vérifier la signature](#13-infos-du-set--vérifier-la-signature)
14. [Vérifier tout mon profil](#14-vérifier-tout-mon-profil)
15. [Thème sombre (XMB) ou classique](#15-thème-sombre-xmb-ou-classique)

**La bibliothèque**

16. [Grille et liste](#16-grille-et-liste)
17. [Options : repartir de zéro, adapter à mon compte, dossier de sortie](#17-options)
18. [Préparer la sélection en lot](#18-préparer-la-sélection-en-lot)
19. [Infos en ligne pour la sélection](#19-infos-en-ligne-pour-la-sélection)
20. [Ranger le stock](#20-ranger-le-stock)

**Ma PS3**

21. [Se connecter, chercher la PS3, choisir le profil](#21-se-connecter-chercher-la-ps3-choisir-le-profil)
22. [Mes jeux](#22-mes-jeux)
23. [Envoyer sur la PS3](#23-envoyer-sur-la-ps3)
24. [Sauvegarder et restaurer les saves d'un jeu](#24-sauvegarder-et-restaurer-les-saves-dun-jeu)
25. [Copier sur clé USB](#25-copier-sur-clé-usb)
26. [Envoyer un dossier / récupérer depuis la PS3](#26-envoyer-un-dossier--récupérer-depuis-la-ps3)
27. [Explorateur PS3](#27-explorateur-ps3)
28. [ID console (IDPS)](#28-id-console-idps)
29. [Sauvegarde complète du profil](#29-sauvegarde-complète-du-profil)
30. [Mode hors ligne : préparer sans la PS3](#30-mode-hors-ligne--préparer-sans-la-ps3)

---

# L'éditeur

## 1. La fenêtre principale

![Éditeur](img/guide/01_editeur.png)

C'est ici qu'on modifie un set (un dossier `NPWRxxxxx_00`).

**En-tête**
- Jaquette, nom du jeu, identifiant NPWR, nombre de trophées, et le **compte** auquel le set appartient.
- Compteurs par type : *Platine 0/1 · Or 2/2 · Argent 8/10 · Bronze 27/38*.
- Barre de progression, avec le nombre de trophées et de points.

**Tableau des trophées**

| Colonne | Contenu |
|---|---|
| Nom du trophée | Icône et nom. Un **⛔** signale un trophée devenu impossible, un **🌐** un trophée en ligne (la raison s'affiche en survolant). |
| Description | Texte du trophée. |
| Type | Platine, Or, Argent, Bronze. |
| Caché | Trophée secret dans le jeu. |
| Obtenu | Oui / Non. |
| Synchro | Oui si le trophée a déjà été synchronisé avec le PSN. Ces trophées-là (en rose) ne sont **jamais** modifiés. |
| Date d'obtention | Date et heure. **Un clic** sur la date permet de la taper directement. |
| Origine | *Jeu de base* ou nom du pack DLC. |

Sur la capture : 007 Legends, campagne finie en novembre 2012. Le platine est marqué ⛔ car les 13 trophées multijoueur ne sont plus faisables (serveurs fermés), d'après PSTHC.

Pour ouvrir un set : **Fichier → Ouvrir…**, ou **glisse le dossier** `NPWRxxxxx_00` dans la fenêtre. **Actualiser** (barre de menus) relit l'affichage.

---

## 2. Menu Fichier

![Menu Fichier](img/guide/02_menu_fichier.png)

| Commande | Raccourci | Ce qu'elle fait |
|---|---|---|
| Ouvrir… | `Cmd/Ctrl+O` | Ouvre un dossier `NPWRxxxxx_00`. |
| Bibliothèque (Trophées Stock)… | `Cmd/Ctrl+B` | Ouvre la [bibliothèque](#16-grille-et-liste). |
| Ma PS3 (jeux, trophées, sauvegardes)… | `Cmd/Ctrl+P` | Ouvre la fenêtre [Ma PS3](#21-se-connecter-chercher-la-ps3-choisir-le-profil). |
| Envoyer ce jeu sur la PS3 | `Cmd/Ctrl+Maj+P` | Envoie directement le set ouvert (l'app propose d'abord d'enregistrer s'il a changé). |
| Enregistrer | `Cmd/Ctrl+S` | Écrit les fichiers et **re-signe** le set (`PARAM.PFD`). L'ancienne version est copiée dans `_sauvegardes_trophees/`. |
| Fermer le fichier | `Cmd/Ctrl+W` | Ferme le set (propose d'enregistrer s'il a changé). |
| Thème sombre (XMB) | | Voir [§ 15](#15-thème-sombre-xmb-ou-classique). |
| Vérifier tout mon profil… | `Cmd/Ctrl+Maj+V` | Voir [§ 14](#14-vérifier-tout-mon-profil). |
| Quitter | `Cmd/Ctrl+Q` | |

---

## 3. Menu Avancé

![Menu Avancé](img/guide/03_menu_avance.png)

| Commande | Détail |
|---|---|
| Platine instantané | [§ 9](#9-platine-instantané) |
| Effacer les trophées non synchronisés | Verrouille d'un coup tous les trophées, sauf ceux déjà synchronisés avec le PSN. Pratique pour repartir de zéro. |
| Dates cohérentes… | [§ 6](#6-dates-cohérentes) |
| Dates cohérentes (trophées sélectionnés)… | Pareil, mais seulement pour les trophées sélectionnés (`Cmd/Ctrl+clic` ou `Maj+clic` dans la liste). |
| Infos en ligne (PSTHC / PSNProfiles)… | [§ 7](#7-infos-en-ligne-psthc--psnprofiles) |
| Traduire en français (PSTHC)… | [§ 8](#8-traduire-en-français) |
| Définir la date de début / de fin aléatoire | [§ 12](#12-dates-de-début-et-de-fin-aléatoires) |
| Adapter ce set à mon compte… | [§ 10](#10-adapter-ce-set-à-mon-compte) |
| Date de création de la liste… | [§ 11](#11-date-de-création-de-la-liste) |
| Infos du set / vérifier la signature | [§ 13](#13-infos-du-set--vérifier-la-signature) |

---

## 4. Débloquer un trophée et choisir sa date

![Date d'un trophée](img/guide/04_date_trophee.png)

- **Double-clic sur un trophée verrouillé** : cette fenêtre s'ouvre. Tape la date et l'heure, ou clique sur **Aléatoire** pour tirer une date entre la date de début et la date de fin aléatoires ([§ 12](#12-dates-de-début-et-de-fin-aléatoires)). **Confirmer** débloque le trophée.
- **Double-clic sur un trophée obtenu** : l'app propose de le verrouiller.
- **Le platine suit les règles du jeu** : il ne se débloque que quand tous les trophées du jeu de base sont obtenus (les DLC ne comptent pas), et sa date est proposée quelques secondes après le dernier. Inversement, on ne peut pas verrouiller un trophée du jeu de base tant que le platine est obtenu.
- L'app refuse une date **avant la sortie du jeu** ou **avant la création de ton compte PSN** (si tu l'as renseignée, [§ 10](#10-adapter-ce-set-à-mon-compte)).
- Un trophée **synchronisé** (Synchro = Oui) ne peut pas être modifié.

---

## 5. Clic droit : trophées en ligne et fermeture des serveurs

![Clic droit](img/guide/05_clic_droit.png)

Clic droit sur un trophée :

| Commande | Effet |
|---|---|
| Date de fermeture des serveurs pour ce trophée… | Après cette date, le trophée ne peut plus tomber (il est marqué ⛔). |
| Date de fermeture pour tous les trophées online… | Même chose pour tous les trophées marqués 🌐 du jeu. |
| Marquer ce trophée comme online / non online | Ajoute ou retire le 🌐 à la main. |
| Effacer la date de fermeture de ce trophée | Retire la date. |

![Fermeture des serveurs](img/guide/06_fermeture_serveurs.png)

Ces informations sont enregistrées dans le **profil du jeu** (`profils/NPWRxxxxx_00.json`) et utilisées par les [dates cohérentes](#6-dates-cohérentes) : un trophée en ligne n'est jamais daté après la fermeture des serveurs, et le platine non plus s'il en dépend.

---

## 6. Dates cohérentes

![Dates cohérentes](img/guide/07_dates_coherentes.png)

**Avancé → Dates cohérentes…** génère tout un parcours réaliste pour le jeu.

| Champ | Rôle |
|---|---|
| Premier jour de jeu | Date de la première session. |
| Heures de jeu (platine) | Durée totale pour le platine. *auto* = estimée d'après la rareté des trophées. |
| Sessions par semaine | Rythme de jeu (3,5 = un joueur régulier, plutôt en soirée et le week-end). |
| Sortie du jeu | Aucun trophée n'est daté avant (rempli automatiquement par les [infos en ligne](#7-infos-en-ligne-psthc--psnprofiles)). |
| Étapes | L'ordre de l'histoire : une ligne = un groupe de trophées (ex. `2,3,4,5` puis `20-25`). Les groupes tombent dans cet ordre. |
| Libres | Trophées faisables à tout moment (collectibles, défis…), répartis au fil des sessions. |
| Fermeture des serveurs | Date après laquelle les trophées online ne tombent plus. |
| Rareté | **Chercher en ligne…** ou **Fichier .html…** : charge la rareté depuis PSTHC / PSNProfiles. Les trophées rares tombent plus tard et plus espacés que les communs. |

La ligne sous *Fermeture des serveurs* résume ce qui est connu (ici : *13 trophée(s) online, 14 devenu(s) impossible(s) (d'après PSTHC)*).

**Générer** remplit les dates. Les trophées impossibles à ces dates restent verrouillés, et l'app te le dit. Rien n'est écrit sur le disque avant `Cmd/Ctrl+S`.

---

## 7. Infos en ligne (PSTHC / PSNProfiles)

![Infos en ligne](img/guide/08_infos_en_ligne.png)

**Avancé → Infos en ligne…** lit les pages du jeu sur PSTHC et PSNProfiles.

1. Choisis le **mode** :
   - *Auto* : PSTHC (le platine est-il encore faisable ? quels trophées sont en ligne ?) puis PSNProfiles (rareté) ;
   - *PSTHC* seul, ou *PSNProfiles* seul.
2. Le nom du jeu est déjà rempli → **Rechercher**. Une fenêtre de navigation s'ouvre : clique sur la liste des trophées du jeu. L'app lit la page toute seule.
   - Si le site bloque cette fenêtre : **Ouvrir dans mon navigateur**, copie la page (`Cmd/Ctrl+A` puis `Cmd/Ctrl+C`), puis **Coller la page copiée**.
3. Le résumé s'affiche. Sur 007 Legends :
   - **⛔ Platine plus réalisable — les serveurs en ligne ont fermé** ;
   - **13 trophée(s) concerné(s)** (survole le texte pour la liste) ;
   - **Rareté : 51/51 trophées (PSNProfiles) · sortie 2012-10-19**.
4. **Utiliser ces données** les enregistre dans le profil du jeu. Elles servent ensuite partout : ⛔ et 🌐 dans l'éditeur et la bibliothèque, dates cohérentes, platine instantané.

**Copier la progression d'un joueur.** Sur PSNProfiles, ouvre la page du jeu *d'un joueur* qui l'a terminé. L'app récupère ses dates. Règle **décaler de X jour(s)** et **varier les heures de ± X min**, puis **Copier la progression de ce joueur** : tes trophées reprennent son rythme réel, décalé pour ne pas être identique.

**Traduire le set en français (51/51)** : voir [§ 8](#8-traduire-en-français).

---

## 8. Traduire en français

**Avancé → Traduire en français (PSTHC)…** (ou le bouton du même nom dans les infos en ligne) va chercher les noms et descriptions français sur PSTHC. Un **aperçu** montre chaque trophée avant / après :

![Aperçu de la traduction](img/guide/09_traduction_apercu.png)

Vérifie que chaque ligne correspond bien au même trophée, puis **Traduire**. Les trophées introuvables sur PSTHC gardent leur texte (ils sont listés sous le tableau).

![Set traduit](img/guide/10_editeur_traduit.png)

À l'enregistrement, `TROPCONF.SFM` est réécrit et le set re-signé. L'original est gardé dans `_sauvegardes_trophees/`.

---

## 9. Platine instantané

**Avancé → Platine instantané** débloque **tous les trophées restants** avec des dates crédibles, à la suite de ceux déjà obtenus (à partir du lendemain du dernier trophée), en sessions de jeu réalistes. Le platine tombe juste après le dernier trophée du jeu de base.

| Avant : Uncharted 2, 40/71 | Après : 71/71 |
|---|---|
| ![Avant](img/guide/16_platine_avant.png) | ![Après](img/guide/17_platine_apres.png) |

Les dates déjà présentes ne bougent pas. Les trophées en ligne dont les serveurs étaient fermés à ces dates restent verrouillés, et l'app te le signale.

---

## 10. Adapter ce set à mon compte

![Adapter à mon compte](img/guide/11_adapter_compte.png)

Un set récupéré ailleurs appartient au compte de quelqu'un d'autre. Cette fenêtre le passe sur **ton** compte et **ta** console :

| Champ | Rôle |
|---|---|
| Compte actuel du set | Le compte écrit dans le set ouvert. |
| Mon ID de compte | Ton ID PSN (16 caractères). **Lire depuis un PARAM.SFO…** le récupère dans une sauvegarde de jeu faite sur ton compte (pas besoin de Bruteforce Save Data). |
| N° de profil PS3 | Le dossier `dev_hdd0/home/000000XX` de ton profil. |
| ID console (IDPS) | Pour signer le set pour ta console ([§ 28](#28-id-console-idps)). |
| Compte PSN créé le | Aucun trophée ne sera daté avant (cherche l'e-mail de bienvenue PlayStation Network pour retrouver la date). |

Les valeurs sont mémorisées pour les prochains sets. Le compte est écrit (et `PARAM.SFO` re-signé) à l'enregistrement. Inutile de le faire avant un envoi par **Ma PS3** : l'envoi adapte le set automatiquement.

---

## 11. Date de création de la liste

![Date de création de la liste](img/guide/12_date_creation_liste.png)

C'est la date à laquelle le jeu a « installé » ses trophées sur la console (la première fois qu'il a été lancé). Elle doit être **avant le premier trophée** : l'app le vérifie ([§ 13](#13-infos-du-set--vérifier-la-signature) et [§ 14](#14-vérifier-tout-mon-profil)).

---

## 12. Dates de début et de fin aléatoires

![Date de début aléatoire](img/guide/13_date_debut_aleatoire.png)

**Avancé → Définir la date de début / de fin aléatoire** : la période dans laquelle le bouton **Aléatoire** ([§ 4](#4-débloquer-un-trophée-et-choisir-sa-date)) tire ses dates. La date de fin sert aussi de limite au générateur : aucun trophée ne sera daté après.

---

## 13. Infos du set / vérifier la signature

![Infos du set](img/guide/14_infos_du_set.png)

Résumé du set ouvert : jeu, ID, compte, date de création de la liste, dossier, **signature valide ou non**, et les **incohérences** détectées (trophée avant la création de la liste, platine avant un trophée du jeu de base…). Mentionne aussi les modifications pas encore enregistrées.

---

## 14. Vérifier tout mon profil

![Vérifier tout mon profil](img/guide/18_verifier_profil.png)

**Fichier → Vérifier tout mon profil…** : choisis le dossier qui contient tous tes jeux (par exemple `Ma PS3/Profil 00000001/Trophées`). L'app contrôle **tous les sets ensemble**, comme le ferait quelqu'un qui regarde ton profil :

- trophées datés **avant la création de ton compte** ou **avant la création de la liste** ;
- trophées obtenus **après le platine** ;
- **jeux qui se chevauchent** (deux jeux à la même minute) ;
- **nuits blanches** (beaucoup de trophées entre 3 h et 7 h du matin) ;
- **journées impossibles** (plus de 14 h de jeu) ;
- **trop de platines** dans la même semaine.

La capture montre ce que l'app trouve sur des sets de stock pris tels quels : c'est exactement ce que les [dates cohérentes](#6-dates-cohérentes) corrigent. **Montrer les détails…** affiche la liste complète.

---

## 15. Thème sombre (XMB) ou classique

**Fichier → Thème sombre (XMB)**, coché par défaut. Décoché, l'app reprend l'apparence de PS3TrophyIsGood :

![Thème classique](img/guide/15_theme_classique.png)

---

# La bibliothèque

**Fichier → Bibliothèque** (`Cmd/Ctrl+B`), ou **Ma PS3 → Mes jeux → ＋ Ajouter un jeu du stock…**

## 16. Grille et liste

![Bibliothèque en grille](img/guide/20_bibliotheque_grille.png)

Tout ton dossier `Trophees Stock`, en **grille de jaquettes** (▦ Grille) ou en **liste** (☰ Liste). Le champ de recherche filtre par nom ou par NPWR. **Changer…** choisit un autre dossier de stock.

Pastilles sur les jaquettes : **✓ 100 %** (set complet), **x/y** (partiel), **⛔** (platine impossible), **🌐** (trophées en ligne), **DLC**.

![Bibliothèque en liste](img/guide/21_bibliotheque_liste.png)

La liste montre l'ID, le nombre de trophées, la présence d'un platine et l'état (*complet*, *vierge*, ou *x/y* trophées). Clique sur un titre de colonne pour trier.

**Utiliser ce set (un seul)** (ou double-clic) copie le set dans ton dossier de travail et l'ouvre dans l'éditeur. Depuis **Ma PS3**, il est ajouté à *Mes jeux* du profil.

## 17. Options

![Options de la bibliothèque](img/guide/22_bibliotheque_options.png)

**Options ▸** :
- **Repartir de zéro (verrouiller tous les trophées)** : la copie arrive vierge, prête à être datée.
- **Adapter à mon compte (…)** : la copie est passée sur ton compte et ta console en même temps.
- **Copier dans** : dossier où arrivent les copies (par défaut `Pour PS3`).

Le stock d'origine n'est **jamais** modifié.

## 18. Préparer la sélection en lot

Sélectionne plusieurs jeux (`Cmd/Ctrl+clic` ou `Maj+clic`) → **Préparer la sélection en lot…**

![Préparer en lot](img/guide/23_preparer_en_lot.png)

Les jeux sont joués **l'un après l'autre**, dans l'ordre de leur NPWR (à peu près l'ordre de sortie), avec une pause aléatoire entre deux jeux. Tu règles le premier jour, la pause (de… à…) et le nombre de sessions par semaine. Chaque jeu utilise son profil s'il existe (sortie, étapes, rareté, trophées en ligne). Résultat : un historique complet, sans chevauchement, comme celui d'un vrai joueur.

## 19. Infos en ligne pour la sélection

**Infos en ligne pour la sélection…** enchaîne la fenêtre [Infos en ligne](#7-infos-en-ligne-psthc--psnprofiles) jeu par jeu : rareté, trophées impossibles et, si tu le demandes, traduction. Entre deux jeux, l'app demande si tu veux continuer.

## 20. Ranger le stock

![Ranger le stock](img/guide/24_ranger_le_stock.png)

**Ranger le stock (.rar, sous-dossiers)…** :
- décompresse les archives `.rar`, `.zip` et `.7z` ;
- remonte les sets cachés dans des sous-dossiers (`Jeu/Trophées/NPWRxxxxx_00` → `NPWRxxxxx_00`) ;
- met les **doublons** de côté dans `_doublons`.

Les archives traitées vont dans `_archives_traitees` : **rien n'est supprimé**.

---

# Ma PS3

**Fichier → Ma PS3** (`Cmd/Ctrl+P`). La PS3 doit avoir son serveur FTP actif (webMAN MOD : actif par défaut).

## 21. Se connecter, chercher la PS3, choisir le profil

![Ma PS3](img/guide/30_ma_ps3_mes_jeux.png)

- **PS3** : adresse IP de la console (*Paramètres → Paramètres réseau* sur la PS3), port **21**.
- **Chercher ma PS3** : scanne le réseau local et remplit l'adresse tout seul (les serveurs webMAN / multiMAN / IRISMAN passent en premier).
- **Se connecter** : la pastille passe au **vert**.
- **Profil** : les profils de la console, avec leur nom et le **compte PSN** enregistré dessus. Si la console n'a pas encore enregistré de compte sur ce profil, c'est indiqué.
- La ligne d'état en bas confirme la connexion et l'**IDPS vérifié** (✓) sur un set créé par la console.

## 22. Mes jeux

L'onglet principal. Tous les jeux du profil :

| Colonne | Contenu |
|---|---|
| Jeu | Jaquette et nom. |
| Trophées | Obtenus / total. |
| Platine | 🏆 oui / non. |
| Sauvegarde | La sauvegarde du jeu trouvée sur la PS3 (ex. `BCES01585-AUTOSAVE`). |
| État | **✓ identique à la PS3**, **✎ modifié — à envoyer** ou **⬆ pas encore sur la PS3**. |
| Objectif platine | Case à cocher pour te souvenir des jeux que tu vises. |

| Bouton | Effet |
|---|---|
| ↻ Actualiser depuis la PS3 | Récupère les sets du profil dans le dossier `Ma PS3/Profil 0000000X/`. Les images déjà présentes ne sont pas retéléchargées : c'est rapide. |
| ✎ Ouvrir / dater | Ouvre le jeu sélectionné dans l'éditeur. |
| ⬆ Envoyer sur la PS3 | [§ 23](#23-envoyer-sur-la-ps3). |
| ⏻ Redémarrer la PS3 | Redémarre la console via webMAN (pour qu'elle relise ses trophées). |
| ＋ Ajouter un jeu du stock… | Ouvre la [bibliothèque](#16-grille-et-liste) : le set choisi arrive dans ce profil. |
| Copier sur clé USB… | [§ 25](#25-copier-sur-clé-usb). |
| Sauvegarder les saves du jeu / Restaurer une save… | [§ 24](#24-sauvegarder-et-restaurer-les-saves-dun-jeu). |
| Ouvrir le dossier | Ouvre `Ma PS3/Profil 0000000X` dans le Finder / l'Explorateur. |

## 23. Envoyer sur la PS3

Sélectionne un ou plusieurs jeux → **⬆ Envoyer sur la PS3**. L'app affiche les dates de chaque set pour que tu confirmes que c'est la bonne version :

![Confirmation de l'envoi](img/guide/31_confirmation_envoi.png)

Au-delà de 8 jeux, la liste est résumée et **Montrer les détails…** affiche le reste.

Pendant l'envoi, automatiquement :
1. **adaptation à ton compte et à ta console** (ID de compte, n° de profil, IDPS, signature) ;
2. **copie de sécurité** de ce qui était sur la PS3 (`Sauvegardes PS3/`) ;
3. envoi des fichiers, `PARAM.PFD` en dernier, avec les bons droits ;
4. suppression des fichiers parasites (`._…`, `.DS_Store`) ;
5. **inscription dans l'index** de la console (`_TROPSYS_`), indispensable pour un jeu jamais lancé sur le profil.

Si un jeu est nouveau sur le profil, l'app propose ensuite de **reconstruire la base de données** (la PS3 redémarre). Si webMAN est surchargé (« 421 Could not create socket »), l'app attend et réessaie toute seule.

## 24. Sauvegarder et restaurer les saves d'un jeu

![Saves copiées](img/guide/32_sauvegarder_saves.png)

- **Sauvegarder les saves du jeu** : copie les sauvegardes du jeu sélectionné (colonne *Sauvegarde*) dans `Ma PS3/Profil 0000000X/Sauvegardes de jeux/`, dans un dossier daté.
- **Restaurer une save…** : choisis un de ces dossiers datés. L'app demande confirmation, puis remplace la sauvegarde sur la PS3.

## 25. Copier sur clé USB

![Copie sur clé USB](img/guide/33_copier_sur_cle_usb.png)

Pour faire comme dans les tutoriels PS3TrophyIsGood. Choisis la clé (formatée en **FAT32**) : les sets sélectionnés sont copiés dans `TROPHEES/`, et l'app rappelle la marche à suivre avec multiMAN. Cette méthode **ne met pas à jour l'index** de la console : pour un jeu jamais lancé sur le profil, passe plutôt par [Envoyer sur la PS3](#23-envoyer-sur-la-ps3).

## 26. Envoyer un dossier / récupérer depuis la PS3

![Envoyer un dossier](img/guide/34_envoyer_un_dossier.png)

Le mode avancé, pour des sets préparés en dehors de *Mes jeux* :
- **En haut** : les sets d'un dossier de l'ordinateur (par défaut `Pour PS3`, **Changer…** pour un autre). Coche ceux à envoyer → **Envoyer les jeux cochés**. La colonne *Sur la PS3* dit s'ils y sont déjà.
- **Reconstruire la base de données + redémarrer** : la PS3 redémarre et reconstruit sa base (comme l'option 4 du mode Recovery). Jeux, sauvegardes et trophées sont conservés.
- **En bas, Récupérer depuis la PS3** : tous les sets du profil sur la console. **Récupérer et ouvrir le set sélectionné** le télécharge et l'ouvre dans l'éditeur.

## 27. Explorateur PS3

![Explorateur PS3](img/guide/35_explorateur.png)

Un gestionnaire de fichiers pour le disque de la console, sans FileZilla :
- **raccourcis** : Mon profil, Trophées, Sauvegardes, Jeux PSN / MAJ, Jeux (backups), ISO PS3, Clé USB, Disque, Racine ;
- **↑** dossier parent, **↻** actualiser, double-clic pour entrer dans un dossier ;
- **Télécharger sur l'ordinateur**, **Envoyer des fichiers… / un dossier…** (ou glisser-déposer depuis le Finder / l'Explorateur), **Nouveau dossier…**, **Supprimer…** ;
- colonnes *Taille* et *Droits*.

`/dev_flash` (le système de la PS3) et les dossiers de profil entiers sont **protégés** : impossible d'y écrire ou de les supprimer.

## 28. ID console (IDPS)

![IDPS](img/guide/36_idps.png)

L'IDPS (32 caractères hexadécimaux) est nécessaire pour que la console accepte la signature des sets. Sur la PS3 : outils du CFW **Evilnat → Basic Tools → Show IDPS**.

L'app le **vérifie** sur un set créé par la console elle-même : le bouton affiche alors **✓ ID console (IDPS)…**. Un IDPS faux est refusé. Il reste sur ton ordinateur et n'est jamais envoyé ailleurs.

## 29. Sauvegarde complète du profil

![Sauvegarde du profil](img/guide/37_sauvegarde_profil.png)

Copie tout le profil de la console (trophées, sauvegardes, nom du profil, plus `xRegistry.sys`) dans `Sauvegardes PS3/profil_0000000X_date/`. À faire **avant** de grosses modifications : tout pourra être remis tel quel.

## 30. Mode hors ligne : préparer sans la PS3

Pas besoin que la PS3 soit allumée pour préparer tes jeux. Si **Ma PS3** n'arrive pas à se connecter (ou si aucune adresse n'est renseignée), l'app passe en **mode hors ligne** (pastille rouge, « · hors ligne » à côté du profil) et travaille sur les copies de ta dernière connexion :

![Mode hors ligne](img/guide/39_hors_ligne.png)

Ce qui marche hors ligne :
- **✎ Ouvrir / dater**, platine instantané, dates cohérentes… (l'éditeur ne dépend pas de la console) ;
- **＋ Ajouter un jeu du stock…** : le jeu apparaît en **⬆ pas encore sur la PS3** ;
- **✔ Re-signer pour ma PS3** : adapte les jeux sélectionnés au compte, au profil et à l'IDPS mémorisés lors de la dernière connexion (sans la console) ;
- **Copier sur clé USB…**, **Ouvrir le dossier**, la case *Objectif platine*.

![Re-signature hors ligne](img/guide/41_resigner.png)

Ce qui demande la console : Actualiser, Envoyer, Redémarrer, les saves (l'app le dit si tu cliques dessus).

**À la prochaine connexion**, tous les jeux préparés (✎ modifiés et ⬆ nouveaux) sont listés avec leurs dates, et l'app propose de les envoyer d'un coup :

![Envoi à la connexion](img/guide/40_envoi_a_la_connexion.png)

**Oui** les envoie (re-signature, copie de sécurité, inscription dans l'index, comme au [§ 23](#23-envoyer-sur-la-ps3)), **Non** les garde en attente : ils ne sont jamais écrasés par l'actualisation tant qu'ils ne sont pas envoyés.

> Il faut s'être connecté **au moins une fois** au profil : c'est là que l'app mémorise son nom, son compte PSN et la liste des jeux déjà sur la console.
