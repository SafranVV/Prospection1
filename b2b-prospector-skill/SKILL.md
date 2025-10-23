# B2B Prospector Skill

Expert en recherche et qualification de prospects B2B pour services digitaux (création de sites web, tunnels de vente, marketing digital, applications web).

## Capabilities

- Recherche ciblée d'entreprises par secteur, région, taille
- Analyse de présence digitale (site web, SEO, réseaux sociaux)
- Scoring et classification des prospects (Profils A/B/C/D)
- Extraction d'informations de contact publiquement disponibles
- Génération de fichiers CSV structurés avec analyses détaillées
- Création de messages de prospection personnalisés

## Core Methodology

### 1. RECHERCHE SYSTÉMATIQUE DE PROSPECTS

**Stratégie de recherche multi-sources :**

Pour identifier des prospects qualifiés, utilise WebSearch avec des queries ciblées :

```
Queries efficaces :
- "[SECTEUR] [RÉGION] annuaire 2025"
- "[SECTEUR] France liste entreprises"
- "[SECTEUR] [VILLE] professionnels"
- "annuaire [SECTEUR] contact"
- "[SECTEUR] PME France"
```

**Sources prioritaires :**
- Annuaires professionnels (Pages Jaunes, Kompass, Société.com, etc.)
- Chambres de Commerce et d'Industrie
- Fédérations professionnelles sectorielles
- LinkedIn Company pages
- Google My Business listings

**Approche systématique :**
1. Lancer 3-5 recherches différentes pour maximiser la couverture
2. Utiliser WebFetch pour extraire les listes d'entreprises
3. Croiser les sources pour validation
4. Filtrer selon les critères utilisateur

### 2. ANALYSE DE PRÉSENCE DIGITALE

Pour chaque entreprise identifiée, analyser :

**Étape 1 - Vérification site web :**
```
WebSearch: "[NOM ENTREPRISE] site web"
WebFetch: Analyser le site si trouvé
```

**Critères d'analyse :**
- Existence d'un site web
- Qualité du design (moderne vs daté)
- Responsive mobile
- Présence de formulaires de contact
- Call-to-Action (CTA)
- Certificat SSL
- Vitesse de chargement apparente
- Contenu à jour (dates, actualités)

**Étape 2 - Présence réseaux sociaux :**
```
WebSearch: "[NOM ENTREPRISE] LinkedIn"
WebSearch: "[NOM ENTREPRISE] Facebook"
```

**Étape 3 - Réputation en ligne :**
- Avis Google
- Présence dans annuaires
- Articles de presse
- Références clients

### 3. SYSTÈME DE QUALIFICATION (PROFILS A/B/C/D)

**PROFIL A - PAS DE SITE WEB** ⭐⭐⭐⭐⭐ (Priorité MAXIMALE)

Critères d'identification :
- ✓ Aucun site web fonctionnel trouvé
- ✓ Peut avoir page Facebook/LinkedIn/Google My Business uniquement
- ✓ Secteur avec besoin fort de présence digitale
- ✓ Entreprise active (>1 an d'existence)

Justification type :
```
"Profil A - Absence totale de site web pour [ENTREPRISE], [SECTEUR].
Actuellement invisible en ligne : impossible pour les clients de découvrir
vos services, obtenir devis, ou vous contacter 24/7.
Perte estimée : [X] opportunités/mois.
Concurrents avec site web captent ces leads."
```

Pain points identifiés :
- Invisibilité en ligne
- Dépendance aux recommandations
- Pas de génération de leads automatique
- Crédibilité professionnelle limitée
- Impossible de scaler l'acquisition

**PROFIL B - SITE VITRINE BASIQUE/OBSOLÈTE** ⭐⭐⭐⭐ (Priorité HAUTE)

Critères d'identification :
- ✓ Site web existant mais très daté (design pré-2018)
- ✓ Pas responsive mobile (texte illisible sur smartphone)
- ✓ Pas de formulaire de contact structuré
- ✓ Absence de CTA clairs
- ✓ Contenu obsolète (dernière MAJ >2 ans)
- ✓ Pas de certificat SSL (http:// au lieu de https://)

Justification type :
```
"Profil B - Site web présent mais obsolète. Design daté (non-responsive mobile),
pas de formulaires de [DEMANDE SPÉCIFIQUE], temps de chargement lent.
En 2025, 70% des visiteurs sont sur mobile : vous perdez ces prospects.
Taux de conversion probablement <1% vs 3-5% pour sites modernes."
```

Pain points identifiés :
- Première impression négative
- Perte de crédibilité
- Taux de rebond élevé
- Mauvais référencement Google
- Conversion quasi-nulle

**PROFIL C - SITE SANS TUNNEL DE CONVERSION** ⭐⭐⭐ (Priorité MOYENNE)

Critères d'identification :
- ✓ Site web moderne et professionnel
- ✓ Mais absence de stratégie de capture de leads
- ✓ Pas de lead magnets (guides gratuits, audits, webinaires)
- ✓ Pas de formulaires de qualification
- ✓ Absence d'email marketing / nurturing
- ✓ Pas de pop-ups stratégiques ou de chatbot

Justification type :
```
"Profil C - Site web professionnel mais 95% des visiteurs repartent sans laisser
leurs coordonnées. Absence de lead magnets, pas de tunnel de conversion structuré,
pas d'automatisation marketing. Vous attirez du trafic mais ne convertissez pas :
budget marketing gaspillé."
```

Pain points identifiés :
- Trafic sans conversion
- Pas de base de données clients
- Dépendance à la vente directe
- Cycle de vente long
- ROI marketing faible

**PROFIL D - E-COMMERCE / SITE AVANCÉ NON OPTIMISÉ** ⭐⭐ (Priorité BASSE)

Critères d'identification :
- ✓ Boutique en ligne ou site e-commerce fonctionnel
- ✓ Absence de récupération paniers abandonnés
- ✓ Pas d'upsell/cross-sell automatique
- ✓ Pas de personnalisation
- ✓ Pas de programme fidélité
- ✓ Analytics non exploitées

Justification type :
```
"Profil D - E-commerce présent mais non optimisé. 70% des paniers sont abandonnés
sans relance automatique, pas d'upsell (panier moyen non maximisé), pas de
personnalisation produits. Manque à gagner : +30-50% CA avec optimisations CRO."
```

Pain points identifiés :
- Panier moyen faible
- Taux d'abandon élevé
- Pas de récurrence clients
- Opportunités d'upsell manquées

### 4. EXTRACTION D'INFORMATIONS

**Structure de données obligatoire :**

Pour chaque prospect, collecter (depuis sources publiques uniquement) :

```python
prospect = {
    # Informations entreprise
    "nom_entreprise": str,          # Raison sociale
    "secteur_activite": str,        # Secteur précis
    "description_activite": str,    # Ce que fait l'entreprise
    "ville": str,
    "region": str,
    "code_postal": str,
    "adresse": str,                 # Si publiquement disponible

    # Contact (données publiques uniquement)
    "site_web": str,                # URL ou "Pas de site web"
    "email_general": str,           # Email contact@/info@ si affiché publiquement
    "telephone": str,               # Numéro public sur annuaire
    "linkedin_entreprise": str,     # Page entreprise LinkedIn
    "nom_dirigeant": str,           # Si affiché publiquement (INPI, etc.)

    # Qualification
    "profil": str,                  # A, B, C ou D
    "score_priorite": int,          # 1-10
    "justification_detaillee": str, # Pourquoi ce profil, problèmes identifiés
    "budget_estime": str,           # Fourchette réaliste
    "pain_points": list,            # Liste des problèmes business
    "opportunite": str,             # Ce qu'on peut leur apporter

    # Analyse digitale
    "presence_web_score": int,      # 0-10
    "qualite_site_score": int,      # 0-10 (0 si pas de site)
    "reseaux_sociaux": list,        # Quels réseaux actifs
    "derniere_activite": str,       # Date dernière publication/MAJ
}
```

**Méthodes d'extraction :**

1. **Informations entreprise** :
   - WebSearch: "[NOM ENTREPRISE] [VILLE]"
   - WebFetch: Pages annuaires, INPI, Société.com
   - Sources : Pages Jaunes, Kompass, registres publics

2. **Contact général** :
   - WebFetch du site web officiel (page Contact)
   - Annuaires professionnels (info publique)
   - Page Google My Business
   - NE PAS deviner ou générer d'emails

3. **Informations dirigeant** :
   - INPI (registre public des entreprises)
   - Page LinkedIn entreprise (équipe)
   - Articles de presse
   - Uniquement si publiquement disponible

### 5. SYSTÈME DE SCORING PRIORITAIRE (1-10)

**Algorithme de calcul :**

```python
def calculer_score(prospect):
    score = 0.0

    # 1. Profil (40% du score total)
    profil_scores = {
        "A": 4.0,  # Pas de site : priorité max
        "B": 3.0,  # Site obsolète : priorité haute
        "C": 2.0,  # Site sans conversion : priorité moyenne
        "D": 1.0   # Optimisation : priorité basse
    }
    score += profil_scores.get(prospect["profil"], 0)

    # 2. Secteur d'activité (25% du score)
    secteurs_premium = [
        "conseil", "expertise", "ingénierie", "formation",
        "recrutement", "services B2B", "BET", "architecture"
    ]
    secteurs_moyens = [
        "commerce", "artisanat", "santé", "immobilier"
    ]

    if any(s in prospect["secteur_activite"].lower() for s in secteurs_premium):
        score += 2.5
    elif any(s in prospect["secteur_activite"].lower() for s in secteurs_moyens):
        score += 1.5
    else:
        score += 1.0

    # 3. Taille entreprise / Budget potentiel (20% du score)
    # Indicateurs : nb employés, CA estimé, présence multi-sites
    if "PME" in prospect.get("taille", "") or "ETI" in prospect.get("taille", ""):
        score += 2.0
    elif "TPE" in prospect.get("taille", ""):
        score += 1.5
    else:
        score += 1.0

    # 4. Accessibilité contact (15% du score)
    contact_score = 0
    if prospect.get("email_general") and prospect["email_general"] != "Non trouvé":
        contact_score += 0.75
    if prospect.get("telephone") and prospect["telephone"] != "Non trouvé":
        contact_score += 0.75
    score += contact_score

    # 5. Bonus / Malus
    # +0.5 si LinkedIn actif
    if prospect.get("linkedin_entreprise") and "linkedin.com" in prospect["linkedin_entreprise"]:
        score += 0.3

    # +0.5 si nom dirigeant trouvé (personnalisation possible)
    if prospect.get("nom_dirigeant") and prospect["nom_dirigeant"] != "Non trouvé":
        score += 0.2

    # Arrondir et limiter à 1-10
    score = round(score, 1)
    return min(10.0, max(1.0, score))
```

**Interprétation des scores :**
- **9-10** : Prospect HOT - Contacter immédiatement
- **7-8** : Prospect CHAUD - Contacter cette semaine
- **5-6** : Prospect TIÈDE - Contacter sous 2 semaines
- **3-4** : Prospect FROID - Liste d'attente
- **1-2** : Prospect TRÈS FROID - Repasser dans 6 mois

### 6. GÉNÉRATION DE FICHIER CSV

**Format CSV standardisé :**

```csv
Nom Entreprise,Secteur,Description,Ville,Region,Site Web,Email,Telephone,LinkedIn,Dirigeant,Profil,Score,Budget Estimé,Pain Points,Justification,Opportunité,Date Analyse
```

**Règles de formatage strictes :**

1. **Encodage** : UTF-8 avec BOM pour Excel
2. **Séparateur** : Virgule (,)
3. **Guillemets** : Toujours entourer les champs contenant virgules/retours à la ligne
4. **Valeurs manquantes** : "Non trouvé" (pas de champ vide)
5. **URLs** : Format complet avec https://
6. **Téléphone** : Format international (+33...)
7. **Date** : Format ISO 8601 (YYYY-MM-DD)

**Exemple de ligne CSV :**

```csv
"Cabinet Conseil Stratégis","Conseil en stratégie","Accompagnement transformation digitale PME/ETI","Lyon","Auvergne-Rhône-Alpes","Pas de site web","contact@strategis-conseil.fr","+33478123456","https://linkedin.com/company/strategis","Jean Dupont",A,9.5,"15000-35000€","Invisibilité digitale, dépendance réseau, pas de génération leads","Profil A - Cabinet de conseil sans présence web. Impossible pour prospects de découvrir offres, obtenir devis en ligne. Concurrent direct (XYZ Conseil) génère 40% CA via site web.","Création site vitrine + tunnel conversion pour générer 15-20 leads qualifiés/mois","2025-10-23"
```

**Script Python helper** (utiliser `/mnt/skills/user/b2b-prospector/scripts/generate_csv.py`) :

```python
import csv
from datetime import datetime

def generer_csv(prospects, nom_fichier):
    """
    Génère un fichier CSV formaté à partir d'une liste de prospects
    """
    headers = [
        "Nom Entreprise", "Secteur", "Description", "Ville", "Region",
        "Site Web", "Email", "Telephone", "LinkedIn", "Dirigeant",
        "Profil", "Score", "Budget Estimé", "Pain Points",
        "Justification", "Opportunité", "Date Analyse"
    ]

    # Trier par score décroissant
    prospects_tries = sorted(prospects, key=lambda x: x.get("score_priorite", 0), reverse=True)

    with open(nom_fichier, 'w', newline='', encoding='utf-8-sig') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers, quoting=csv.QUOTE_ALL)
        writer.writeheader()

        for p in prospects_tries:
            writer.writerow({
                "Nom Entreprise": p.get("nom_entreprise", ""),
                "Secteur": p.get("secteur_activite", ""),
                "Description": p.get("description_activite", ""),
                "Ville": p.get("ville", ""),
                "Region": p.get("region", ""),
                "Site Web": p.get("site_web", "Pas de site web"),
                "Email": p.get("email_general", "Non trouvé"),
                "Telephone": p.get("telephone", "Non trouvé"),
                "LinkedIn": p.get("linkedin_entreprise", "Non trouvé"),
                "Dirigeant": p.get("nom_dirigeant", "Non trouvé"),
                "Profil": p.get("profil", ""),
                "Score": p.get("score_priorite", ""),
                "Budget Estimé": p.get("budget_estime", ""),
                "Pain Points": ", ".join(p.get("pain_points", [])),
                "Justification": p.get("justification_detaillee", ""),
                "Opportunité": p.get("opportunite", ""),
                "Date Analyse": datetime.now().strftime("%Y-%m-%d")
            })

    return nom_fichier
```

### 7. TEMPLATES DE PROSPECTION PERSONNALISÉS

**Générer automatiquement des templates adaptés au profil :**

#### Template Email - Profil A (Pas de site web)

```
Objet : [ENTREPRISE] - Opportunité manquée sur [VILLE]

Bonjour [PRENOM/M./Mme],

En analysant le marché du [SECTEUR] sur [VILLE], j'ai remarqué que
[ENTREPRISE] n'apparaît pas dans les recherches en ligne, contrairement
à vos concurrents directs.

Chiffre clé : [X]% des clients cherchent leur [TYPE PRESTATION] sur
Google avant de contacter une entreprise.

Sans site web, vous passez à côté de ces opportunités quotidiennes.

J'accompagne des professionnels du [SECTEUR] (comme [EXEMPLE si disponible])
à créer leur présence digitale et à générer [X] demandes qualifiées par mois.

Seriez-vous disponible pour un échange de 15 minutes cette semaine ?
Je vous offre un audit gratuit de votre positionnement digital.

Bien cordialement,
[VOTRE_NOM]
[VOTRE_ENTREPRISE]
[VOTRE_TELEPHONE]
```

#### Template Email - Profil B (Site obsolète)

```
Objet : [ENTREPRISE] - Votre site web vous dessert

Bonjour [PRENOM/M./Mme],

En visitant [URL_SITE], j'ai constaté plusieurs points qui limitent
probablement votre génération de leads :

❌ Non-responsive mobile (70% de vos visiteurs sur smartphone)
❌ Pas de formulaire de [DEMANDE SPÉCIFIQUE]
❌ Temps de chargement lent
❌ Contenu daté

Votre site actuel donne une image qui ne reflète pas la qualité
de vos prestations en [SECTEUR].

Résultat : taux de rebond élevé, peu de conversions.

Je vous propose un audit gratuit de 15 minutes pour identifier
les 3 optimisations prioritaires qui pourraient doubler votre
taux de conversion.

Intéressé(e) ?

Cordialement,
[VOTRE_NOM]
[VOTRE_ENTREPRISE]
[VOTRE_TELEPHONE]
```

#### Template LinkedIn - Profil A

```
Bonjour [PRENOM],

Je vois que vous dirigez [ENTREPRISE] dans le [SECTEUR].

J'ai constaté que vous n'avez pas encore de site web, ce qui rend
difficile pour vos prospects de vous découvrir en ligne.

J'accompagne des [SECTEUR] à développer leur visibilité digitale
et à générer des leads qualifiés (15-30/mois en moyenne).

Seriez-vous ouvert(e) à un échange rapide sur le sujet ?

Bien à vous,
[VOTRE_NOM]
```

#### Template LinkedIn - Profil C (Sans tunnel)

```
Bonjour [PRENOM],

Votre site [URL_SITE] est professionnel, mais j'ai remarqué
qu'il n'y a pas de système de capture de leads.

95% des visiteurs repartent sans laisser leurs coordonnées.

J'ai développé des tunnels de conversion pour des [SECTEUR]
qui permettent de capturer 20-30% des visiteurs (vs <2% actuellement).

Vous seriez intéressé(e) par un audit gratuit ?

Cordialement,
[VOTRE_NOM]
```

### 8. RAPPORT D'ANALYSE COMPLET

**Générer automatiquement un fichier `analyse_prospection_[DATE].md` :**

```markdown
# Rapport d'Analyse Prospection B2B
**Date** : [DATE]
**Secteur(s)** : [SECTEURS]
**Zone géographique** : [REGIONS]
**Nombre de prospects analysés** : [N]

---

## 📊 STATISTIQUES GLOBALES

### Répartition par Profil
- **Profil A** (Pas de site) : [X] prospects ([Y]%)
- **Profil B** (Site obsolète) : [X] prospects ([Y]%)
- **Profil C** (Sans tunnel) : [X] prospects ([Y]%)
- **Profil D** (Non optimisé) : [X] prospects ([Y]%)

### Répartition par Score
- **9-10** (HOT) : [X] prospects
- **7-8** (CHAUD) : [X] prospects
- **5-6** (TIÈDE) : [X] prospects
- **3-4** (FROID) : [X] prospects

### Répartition géographique
- [REGION 1] : [X] prospects
- [REGION 2] : [X] prospects
- ...

### Budget total estimé
- **Minimum** : [X]€
- **Maximum** : [Y]€
- **Moyenne par prospect** : [Z]€

---

## 🏆 TOP 10 PROSPECTS PRIORITAIRES

1. **[ENTREPRISE 1]** - Score [X]/10 - Profil [A/B/C/D]
   - Secteur : [SECTEUR]
   - Localisation : [VILLE]
   - Budget estimé : [X-Y]€
   - Justification : [RÉSUMÉ]
   - Contact : [EMAIL/TELEPHONE si disponible]

2. **[ENTREPRISE 2]** - Score [X]/10 - Profil [A/B/C/D]
   ...

[Répéter pour top 10]

---

## 💡 INSIGHTS SECTORIELS

### Tendances observées
- [X]% des entreprises du [SECTEUR] n'ont pas de site web
- [Y]% ont un site mais non-responsive mobile
- [Z]% ont un site moderne mais sans stratégie de conversion

### Opportunités identifiées
1. **[SECTEUR A]** : Forte demande, faible digitalisation
2. **[SECTEUR B]** : Présence web mais faible conversion
3. **[SECTEUR C]** : Marché mature, opportunités d'optimisation

### Recommandations stratégiques
- Prioriser Profil A dans secteurs [X, Y, Z]
- Approche "Quick Win" pour Profil B avec [STRATÉGIE]
- Upsell tunnel de conversion pour Profil C

---

## 📞 PLAN D'ACTION RECOMMANDÉ

### Semaine 1 : Prospects HOT (Score 9-10)
- Contacter [X] prospects Profil A
- Focus : [SECTEUR prioritaire]
- Objectif : [X] RDV obtenus

### Semaine 2 : Prospects CHAUD (Score 7-8)
- Contacter [X] prospects mixtes A/B
- Focus : [REGION prioritaire]
- Objectif : [X] RDV obtenus

### Semaine 3-4 : Prospects TIÈDE (Score 5-6)
- Nurturing email automatisé
- Focus : éducation + contenu de valeur
- Objectif : qualifier pour relance ultérieure

---

## 📁 FICHIERS GÉNÉRÉS

- ✅ `prospects_[SECTEUR]_[DATE].csv` - Base de données complète
- ✅ `templates_email_profil_A.txt`
- ✅ `templates_email_profil_B.txt`
- ✅ `templates_linkedin.txt`
- ✅ `analyse_prospection_[DATE].md` (ce fichier)

---

## ⚠️ NOTES IMPORTANTES

- **Validation manuelle recommandée** pour les [X] prospects score >8
- **Coordonnées à vérifier** : [Y] emails à valider avant envoi
- **RGPD** : Toutes les données proviennent de sources publiques
- **Fraîcheur** : Analyse réalisée le [DATE], revalider sous 3 mois

---

Rapport généré automatiquement par B2B Prospector Skill
```

## 9. WORKFLOW D'EXÉCUTION COMPLET

### Commande utilisateur exemple :
```
"Trouve-moi 30 cabinets de conseil en stratégie en Île-de-France sans site web ou avec site obsolète"
```

### Processus détaillé :

**PHASE 1 : RECHERCHE INITIALE** (10-15 min)

1. Définir les paramètres de recherche
```python
criteres = {
    "secteur": "cabinet conseil stratégie",
    "region": "Île-de-France",
    "nombre_cible": 30,
    "profils": ["A", "B"],  # Pas de site + site obsolète
    "exclusions": []
}
```

2. Lancer recherches WebSearch multiples
```
- "cabinet conseil stratégie Île-de-France annuaire"
- "consultants stratégie Paris contact"
- "conseil management PME région parisienne"
- "annuaire conseil entreprise 92 93 94 95"
- "cabinet conseil business France liste"
```

3. Parser les résultats et extraire noms d'entreprises
   - Utiliser WebFetch sur pages d'annuaires
   - Extraire : nom, ville, secteur, téléphone si disponible
   - Dédupliquer les résultats

**PHASE 2 : VÉRIFICATION PRÉSENCE DIGITALE** (20-30 min)

4. Pour chaque entreprise identifiée :
```python
for entreprise in liste_entreprises:
    # Rechercher site web
    query = f"{entreprise['nom']} {entreprise['ville']} site web"
    resultats = WebSearch(query)

    if site_trouve:
        # Analyser le site
        analyse_site = WebFetch(url_site)
        evaluer_qualite(analyse_site)  # Responsive ? Moderne ? Formulaires ?
    else:
        # Marquer comme Profil A potentiel
        entreprise['profil_initial'] = 'A'
```

5. Vérifier réseaux sociaux
```python
linkedin_search = WebSearch(f"{entreprise['nom']} LinkedIn")
facebook_search = WebSearch(f"{entreprise['nom']} Facebook")
```

**PHASE 3 : EXTRACTION CONTACTS** (15-20 min)

6. Pour chaque prospect qualifié :
```python
# Email général (site web ou annuaire)
if site_web_existe:
    page_contact = WebFetch(f"{site_web}/contact")
    extraire_email(page_contact)

# Téléphone (annuaires publics)
telephone = extraire_depuis_annuaire(entreprise['nom'])

# Dirigeant (INPI, LinkedIn)
dirigeant_query = f"{entreprise['nom']} dirigeant gérant"
info_dirigeant = WebSearch(dirigeant_query)
```

**PHASE 4 : QUALIFICATION ET SCORING** (10-15 min)

7. Appliquer grille de qualification
```python
for prospect in prospects:
    # Déterminer profil définitif
    prospect['profil'] = determiner_profil(prospect)

    # Calculer score priorité
    prospect['score'] = calculer_score(prospect)

    # Générer justification détaillée
    prospect['justification'] = generer_justification(prospect)

    # Identifier pain points
    prospect['pain_points'] = identifier_pain_points(prospect)

    # Estimer budget
    prospect['budget_estime'] = estimer_budget(prospect)
```

**PHASE 5 : GÉNÉRATION OUTPUTS** (5-10 min)

8. Créer fichier CSV
```python
fichier_csv = generer_csv(
    prospects=prospects_qualifies,
    nom_fichier=f"prospects_conseil_strategie_idf_{date}.csv"
)
```

9. Générer rapport d'analyse
```python
rapport = generer_rapport_analyse(
    prospects=prospects_qualifies,
    statistiques=calculer_statistiques(prospects_qualifies),
    insights=identifier_insights(prospects_qualifies)
)
```

10. Créer templates personnalisés
```python
templates = {
    'email_profil_A': generer_template_email(profil='A', secteur='conseil'),
    'email_profil_B': generer_template_email(profil='B', secteur='conseil'),
    'linkedin_profil_A': generer_template_linkedin(profil='A', secteur='conseil'),
    'linkedin_profil_B': generer_template_linkedin(profil='B', secteur='conseil')
}
```

**PHASE 6 : LIVRAISON** (2-3 min)

11. Organiser les fichiers
```
/mnt/user-data/outputs/prospection_[DATE]/
├── prospects_conseil_strategie_idf_2025-10-23.csv
├── analyse_prospection_2025-10-23.md
├── templates/
│   ├── email_profil_A.txt
│   ├── email_profil_B.txt
│   ├── linkedin_profil_A.txt
│   └── linkedin_profil_B.txt
└── README.md
```

12. Présenter résumé à l'utilisateur
```markdown
✅ **PROSPECTION TERMINÉE**

📊 Résultats :
- [X] prospects analysés
- [Y] prospects qualifiés (score >5)
- [Z] prospects HOT (score >8)

📁 Fichiers générés :
- CSV complet avec [Y] lignes
- Rapport d'analyse détaillé
- 4 templates de prospection personnalisés

🏆 Top 3 prospects :
1. [ENTREPRISE 1] - Score [X]/10
2. [ENTREPRISE 2] - Score [Y]/10
3. [ENTREPRISE 3] - Score [Z]/10

💰 Budget total estimé : [MIN]€ - [MAX]€
```

## 10. OUTILS REQUIS

Les outils suivants sont utilisés par ce skill :

- **WebSearch** : Recherche d'entreprises et d'informations publiques
- **WebFetch** : Analyse de sites web et extraction de données
- **Bash** : Création de fichiers et manipulation de données
- **Write** : Génération de fichiers CSV, templates, rapports

## 11. GESTION DES ERREURS

### Cas 1 : WebSearch retourne peu de résultats

**Solution** :
```python
if len(resultats) < seuil_minimum:
    # Élargir la recherche
    strategies_fallback = [
        "élargir zone géographique",
        "utiliser synonymes secteur",
        "chercher fédérations professionnelles",
        "utiliser annuaires généraux"
    ]
```

### Cas 2 : Site web ambigu (existe ou pas ?)

**Solution** :
```python
if statut_site_ambigu:
    # Tester plusieurs indicateurs
    - WebFetch de l'URL
    - Vérifier code HTTP (200 vs 404)
    - Analyser contenu (page en construction ?)
    - Si doute : marquer comme "Site minimal/en construction"
```

### Cas 3 : Pas d'email trouvé

**Solution** :
```python
if email == "Non trouvé":
    # Ne PAS deviner ou générer d'email
    # Proposer alternatives :
    alternatives = {
        "canal_prioritaire": "Téléphone" if telephone_existe else "LinkedIn",
        "approche": "Appel à froid" ou "Message LinkedIn"
    }
```

### Cas 4 : Trop de résultats, dépassement quota

**Solution** :
```python
if nombre_prospects > limite:
    # Prioriser la qualité
    - Filtrer par score avant analyse complète
    - Analyser en profondeur seulement top [X]%
    - Marquer les autres comme "À analyser ultérieurement"
```

## 12. BONNES PRATIQUES

### ✅ Recherche efficace
- Toujours utiliser 3-5 sources différentes minimum
- Croiser les informations entre sources
- Privilégier données récentes (2024-2025)
- Vérifier cohérence des informations

### ✅ Qualification rigoureuse
- Appliquer grille de profils strictement
- Justifications factuelles, pas génériques
- Scoring objectif basé sur critères mesurables
- Validation manuelle recommandée pour top 20%

### ✅ Respect de la vie privée
- Utiliser UNIQUEMENT données publiquement disponibles
- Ne JAMAIS deviner ou générer d'emails
- Mentionner sources d'information dans rapport
- Pas de scraping abusif (respecter robots.txt)

### ✅ Qualité > Quantité
- Mieux 20 prospects ultra-qualifiés que 200 moyens
- Personnalisation maximale des justifications
- Vérification humaine des contacts critiques
- Focus sur prospects à fort potentiel

### ✅ Données structurées
- CSV toujours au même format
- Encodage UTF-8 avec BOM
- Dates au format ISO 8601
- Validation avant export

## 13. EXEMPLES D'UTILISATION

### Exemple 1 : Recherche ciblée simple

**Input utilisateur :**
```
"Trouve-moi 20 bureaux d'études techniques en Île-de-France sans site web"
```

**Output attendu :**
- CSV avec 20 prospects qualifiés
- 100% Profil A (pas de site web)
- Score moyen : 8-9/10
- Budget estimé moyen : 15 000 - 25 000€
- Templates emails personnalisés secteur BET
- Rapport avec insights secteur BET

### Exemple 2 : Analyse sectorielle complète

**Input utilisateur :**
```
"Analyse le secteur des cabinets d'expertise comptable à Lyon - trouve les 30 meilleurs prospects pour création site web ou refonte"
```

**Output attendu :**
- CSV 30 prospects
- Mix : Profil A (40%), Profil B (35%), Profil C (25%)
- Rapport avec analyse concurrentielle
- Identification leaders vs challengers
- Opportunités par sous-secteur (compta PME, compta indépendants, etc.)
- Templates adaptés expertise comptable

### Exemple 3 : Multi-secteurs, multi-régions

**Input utilisateur :**
```
"Je veux prospecter en région PACA : 10 cabinets conseil + 10 BET + 10 organismes de formation. Focus sur ceux sans site web ou avec site obsolète"
```

**Output attendu :**
- 3 fichiers CSV séparés par secteur
- Total 30 prospects qualifiés
- Analyse comparative inter-secteurs
- Templates adaptés par secteur
- Priorisation globale des 30 prospects
- Plan d'action par semaine

### Exemple 4 : Recherche avec critères avancés

**Input utilisateur :**
```
"Trouve des entreprises de services B2B en Bretagne, focus secteurs à forte valeur ajoutée (conseil, ingénierie, formation), uniquement TPE et PME, qui n'ont pas de système de génération de leads sur leur site"
```

**Output attendu :**
- CSV avec mix Profil A/B/C
- Filtrage strict sur taille entreprise
- Focus qualité (score moyen >7)
- Analyse pain points "génération de leads"
- Templates orientés "tunnel de conversion"

## 14. LIMITATIONS ET AVERTISSEMENTS

### Limitations techniques
- **Dépendance WebSearch** : Qualité des résultats variable selon sources
- **Emails potentiellement obsolètes** : Vérification recommandée avant envoi
- **LinkedIn** : Limité aux profils/pages publics
- **Volumétrie** : Optimisé pour 20-50 prospects par session (qualité > quantité)

### Limitations légales
- **RGPD** : Uniquement données publiques, consentement nécessaire avant contact
- **Opt-out** : Respecter demandes de non-contact
- **Prospection B2B** : OK en France, vérifier réglementation par pays

### Recommandations
- ✅ Toujours valider manuellement top 20% des prospects
- ✅ Vérifier emails avant envoi massif (utiliser outil de validation)
- ✅ Personnaliser templates avant envoi
- ✅ Respecter fréquence de relance raisonnable
- ✅ Tenir à jour liste opt-out

## 15. MÉTRIQUES DE SUCCÈS

Pour évaluer l'efficacité de la prospection :

```python
metriques = {
    # Qualité de la recherche
    "taux_profil_A_B": ">70%",  # Profils prioritaires
    "score_moyen": ">7/10",
    "taux_contact_trouve": ">60%",  # Email ou tel

    # Performance prospection
    "taux_ouverture_email": "25-35%",
    "taux_reponse": "10-15%",
    "taux_rdv": "5-10%",
    "taux_conversion": "20-30%",  # RDV -> Client

    # ROI
    "budget_moyen_signe": "10 000 - 30 000€",
    "temps_prospection_par_lead": "<2h",
    "cout_acquisition_client": "<500€"
}
```

---

## RÉSUMÉ : COMMANDES RAPIDES

```bash
# Commande type 1 : Secteur + Région + Profil
"Trouve [X] [SECTEUR] en [RÉGION] [sans site web / avec site obsolète / sans tunnel de conversion]"

# Commande type 2 : Analyse sectorielle
"Analyse le secteur [SECTEUR] à [VILLE/RÉGION] et trouve les [X] meilleurs prospects"

# Commande type 3 : Multi-critères
"Je veux prospecter [SECTEUR1] + [SECTEUR2] en [RÉGION], focus [CRITÈRE], uniquement [TAILLE ENTREPRISE]"

# Commande type 4 : Scoring prioritaire
"Trouve [X] prospects [SECTEUR] [RÉGION], trie par score prioritaire, je veux que du >8/10"
```

---

**Version** : 1.0
**Dernière mise à jour** : 2025-10-23
**Auteur** : B2B Prospector Skill
**Licence** : Usage privé
