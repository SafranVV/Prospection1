# 🎯 B2B Prospector Skill

Skill Claude Code pour automatiser la recherche et la qualification de prospects B2B dans le secteur des services digitaux.

## 📋 Description

Ce skill vous permet de :
- ✅ Rechercher des prospects qualifiés selon des critères précis (secteur, région, profil)
- ✅ Analyser leur présence digitale (site web, réseaux sociaux)
- ✅ Qualifier automatiquement les prospects (profils A/B/C/D, scoring 1-10)
- ✅ Extraire les informations de contact publiquement disponibles
- ✅ Générer des fichiers CSV structurés avec justifications détaillées
- ✅ Créer des templates de prospection personnalisés (emails, LinkedIn)

## 🚀 Installation

Le skill est déjà installé dans `/mnt/skills/user/b2b-prospector/`

Pour l'utiliser, lancez simplement des commandes à Claude Code dans votre terminal.

## 📖 Guide d'utilisation

### Commandes de base

#### 1. Recherche simple par secteur et région

```
Trouve-moi 20 cabinets de conseil en stratégie en Île-de-France sans site web
```

#### 2. Recherche multi-critères

```
Je veux prospecter des bureaux d'études techniques en région PACA,
focus sur ceux sans site web ou avec site obsolète, uniquement PME
```

#### 3. Analyse sectorielle complète

```
Analyse le secteur de la formation professionnelle en Bretagne
et donne-moi les 30 meilleurs prospects
```

#### 4. Multi-secteurs

```
Je cherche : 10 cabinets conseil + 10 BET + 10 organismes de formation
en région Auvergne-Rhône-Alpes, tous sans site web
```

#### 5. Scoring prioritaire

```
Trouve 40 entreprises de services B2B en Occitanie,
trie par score prioritaire, je veux que du >8/10
```

### Formats de commande

**Template général :**
```
Trouve [NOMBRE] [SECTEUR] en [RÉGION] [CRITÈRE PROFIL] [CRITÈRES ADDITIONNELS]
```

**Exemples de secteurs :**
- Cabinets de conseil (stratégie, management, RH, IT)
- Bureaux d'études techniques (BET)
- Cabinets d'expertise comptable
- Agences de recrutement
- Organismes de formation professionnelle
- Cabinets d'architecture
- Sociétés d'ingénierie
- Agences immobilières
- Entreprises de services B2B

**Exemples de régions :**
- Île-de-France, PACA, Auvergne-Rhône-Alpes, Bretagne, Occitanie...
- Ou villes : Paris, Lyon, Marseille, Toulouse, Bordeaux...
- Ou "France" pour national

**Critères de profil :**
- "sans site web" → Profil A uniquement
- "avec site obsolète" → Profil B uniquement
- "sans tunnel de conversion" → Profil C uniquement
- "sans site ou site obsolète" → Profils A + B
- (aucun critère) → Tous profils

**Critères additionnels :**
- "uniquement TPE/PME/ETI"
- "secteurs à forte valeur ajoutée"
- "budget estimé >20K€"
- "score >8/10"

## 📊 Système de qualification

### Profils de prospects

**Profil A - PAS DE SITE WEB** ⭐⭐⭐⭐⭐ (Priorité MAXIMALE)
- Aucun site web identifié
- Peut avoir : page Facebook, LinkedIn, Google My Business
- Opportunité : Création site from scratch
- Budget estimé : 5 000 - 35 000€

**Profil B - SITE OBSOLÈTE** ⭐⭐⭐⭐ (Priorité HAUTE)
- Site web daté (design pré-2018)
- Non-responsive mobile
- Pas de formulaires optimisés
- Opportunité : Refonte complète
- Budget estimé : 8 000 - 25 000€

**Profil C - SANS TUNNEL DE CONVERSION** ⭐⭐⭐ (Priorité MOYENNE)
- Site web moderne
- Absence de système de capture de leads
- Pas de lead magnets
- Opportunité : Implémentation tunnel
- Budget estimé : 5 000 - 15 000€

**Profil D - NON OPTIMISÉ** ⭐⭐ (Priorité BASSE)
- E-commerce ou site avancé existant
- Opportunités d'optimisation (CRO, SEO)
- Opportunité : Optimisation/consulting
- Budget estimé : 3 000 - 10 000€

### Scoring (1-10)

- **9-10** : Prospect HOT - Contacter immédiatement
- **7-8** : Prospect CHAUD - Contacter cette semaine
- **5-6** : Prospect TIÈDE - Contacter sous 2 semaines
- **3-4** : Prospect FROID - Liste d'attente
- **1-2** : Prospect TRÈS FROID - Repasser dans 6 mois

## 📁 Fichiers générés

Après chaque recherche, le skill génère automatiquement :

### 1. Fichier CSV principal
**Nom :** `prospects_[SECTEUR]_[DATE].csv`
**Localisation :** `/mnt/user-data/outputs/prospection_[DATE]/`

**Contenu :**
```csv
Nom Entreprise,Secteur,Description,Ville,Region,Site Web,Email,Telephone,LinkedIn,Dirigeant,Profil,Score,Budget Estimé,Pain Points,Justification,Opportunité,Date Analyse
```

### 2. Rapport d'analyse
**Nom :** `analyse_prospection_[DATE].md`
**Contenu :**
- Statistiques globales (répartition par profil, score, région)
- Top 10 prospects prioritaires
- Insights sectoriels
- Plan d'action recommandé

### 3. Templates de prospection
**Localisation :** `/mnt/user-data/outputs/prospection_[DATE]/templates/`
- `email_profil_A.txt` : Templates emails pour prospects sans site
- `email_profil_B.txt` : Templates emails pour sites obsolètes
- `linkedin_profil_A.txt` : Messages LinkedIn pour Profil A
- `linkedin_profil_B.txt` : Messages LinkedIn pour Profil B

## 🛠️ Scripts helper

### Génération CSV manuelle

Si vous avez une liste de prospects et voulez générer un CSV :

```python
from scripts.generate_csv import generer_csv

prospects = [
    {
        "nom_entreprise": "Exemple SARL",
        "secteur_activite": "Conseil",
        "ville": "Paris",
        "profil": "A",
        # ... autres champs
    }
]

generer_csv(prospects, "mes_prospects.csv")
```

### Calcul de scoring

```python
from scripts.generate_csv import calculer_score

prospect = {
    "profil": "A",
    "secteur_activite": "Conseil en stratégie",
    "taille": "PME",
    "email_general": "contact@example.com",
    "telephone": "+33123456789"
}

score = calculer_score(prospect)
print(f"Score : {score}/10")
```

### Statistiques

```python
from scripts.generate_csv import calculer_statistiques

stats = calculer_statistiques(prospects)
print(stats)
```

## 📚 Documentation détaillée

- **SKILL.md** : Documentation complète du skill (workflow, méthodologie)
- **scripts/generate_csv.py** : Scripts Python pour manipulation de données
- **templates/** : Templates prêts à l'emploi pour prospection

## ⚙️ Configuration avancée

### Personnaliser les critères de scoring

Éditez `/mnt/skills/user/b2b-prospector/scripts/generate_csv.py` :

```python
def calculer_score(prospect):
    # Modifier les pondérations ici
    profil_scores = {
        "A": 4.0,  # Ajuster selon vos priorités
        "B": 3.0,
        "C": 2.0,
        "D": 1.0
    }
    # ...
```

### Ajouter des secteurs premium

```python
secteurs_premium = [
    "conseil",
    "expertise",
    # Ajouter vos secteurs prioritaires ici
]
```

## 🎯 Exemples concrets

### Exemple 1 : Prospection locale ciblée

**Commande :**
```
Trouve 15 cabinets d'expertise comptable à Lyon sans site web
ou avec site obsolète, uniquement PME
```

**Résultat attendu :**
- 15 prospects qualifiés (mix Profil A/B)
- Score moyen >7/10
- Fichiers : CSV + rapport + templates
- Temps : ~20 minutes

### Exemple 2 : Analyse sectorielle nationale

**Commande :**
```
Analyse le secteur des bureaux d'études techniques en France,
focus sur ceux sans site web, donne-moi les 50 meilleurs prospects
```

**Résultat attendu :**
- 50 prospects Profil A
- Score moyen >8/10
- Analyse concurrentielle par région
- Temps : ~45 minutes

### Exemple 3 : Prospection multi-secteurs région

**Commande :**
```
Je veux prospecter en région PACA :
15 cabinets conseil + 15 BET + 15 formations pro
Focus uniquement Profil A (pas de site web)
```

**Résultat attendu :**
- 3 CSV séparés (45 prospects total)
- Analyse comparative inter-secteurs
- Templates adaptés par secteur
- Temps : ~60 minutes

## ⚠️ Limitations et bonnes pratiques

### Limitations

- **Volumétrie** : Optimisé pour 20-50 prospects par recherche (qualité > quantité)
- **Données publiques uniquement** : Pas de scraping abusif, respect RGPD
- **Fraîcheur** : Vérifier emails/téléphones avant utilisation massive
- **Dépendance WebSearch** : Qualité variable selon sources disponibles

### Bonnes pratiques

✅ **FAIRE :**
- Commencer petit (10-20 prospects) puis scaler
- Valider manuellement le top 20% des prospects
- Personnaliser les templates avant envoi
- Croiser plusieurs sources d'information
- Vérifier emails avec outil de validation avant campagne

❌ **ÉVITER :**
- Recherches trop larges (>100 prospects)
- Envoi massif sans personnalisation
- Utilisation d'emails non vérifiés
- Prospection sans stratégie de follow-up

## 🔐 Conformité RGPD

Le skill respecte le RGPD :
- ✅ Utilise uniquement des données publiquement disponibles
- ✅ Ne devine jamais d'emails (uniquement extraction de sources publiques)
- ✅ Mentionne les sources d'information dans les rapports
- ✅ Pas de scraping abusif (respect robots.txt)

**Rappel légal :**
En France, la prospection B2B par email est autorisée (article L34-5 du CPCE),
mais vous devez :
- Proposer un moyen de désinscription
- Respecter les demandes d'opt-out
- Identifier clairement votre entreprise

## 📞 Support et améliorations

### Bugs ou suggestions

Si vous rencontrez un problème ou avez une suggestion d'amélioration :
1. Vérifiez la documentation dans `SKILL.md`
2. Consultez les exemples dans ce README
3. Testez avec des recherches plus simples/ciblées

### Évolutions futures

Fonctionnalités prévues :
- [ ] Intégration API LinkedIn Sales Navigator
- [ ] Enrichissement données via Apollo.io / Hunter.io
- [ ] Export vers CRM (HubSpot, Salesforce, Pipedrive)
- [ ] Suivi automatique des relances
- [ ] A/B testing des templates

## 📊 Métriques de succès

Pour évaluer l'efficacité de vos campagnes :

**Prospection :**
- Taux d'ouverture emails : 25-35% (cible)
- Taux de réponse : 10-15% (cible)
- Taux de RDV : 5-10% (cible)
- Taux de conversion RDV → Client : 20-30% (cible)

**Qualité des données :**
- Taux profil A/B : >70%
- Score moyen : >7/10
- Taux contact trouvé : >60%

## 🎓 Ressources complémentaires

**Pour aller plus loin :**
- Documentation complète : `SKILL.md`
- Scripts Python : `scripts/generate_csv.py`
- Templates : `templates/`

**Secteurs couverts :**
- Services B2B (conseil, expertise, ingénierie)
- Professions libérales (avocats, comptables, architectes)
- Formation professionnelle
- Recrutement et RH
- Immobilier et BTP

---

**Version :** 1.0
**Dernière mise à jour :** 2025-10-23
**Auteur :** B2B Prospector Skill
**Licence :** Usage privé

---

## 🚀 Démarrage rapide (Quick Start)

**Pour commencer immédiatement :**

1. Ouvrez votre terminal Claude Code
2. Tapez une commande simple :
   ```
   Trouve-moi 10 cabinets de conseil en stratégie à Paris sans site web
   ```
3. Attendez la génération (5-10 minutes)
4. Consultez les fichiers dans `/mnt/user-data/outputs/`
5. Utilisez les templates pour votre prospection !

**Besoin d'aide ?** Consultez `SKILL.md` pour la documentation complète.
