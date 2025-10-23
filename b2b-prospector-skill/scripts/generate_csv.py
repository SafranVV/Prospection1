#!/usr/bin/env python3
"""
Script helper pour générer des fichiers CSV de prospects B2B
"""

import csv
from datetime import datetime
from typing import List, Dict, Any


def calculer_score(prospect: Dict[str, Any]) -> float:
    """
    Calcule le score prioritaire d'un prospect (1-10)

    Args:
        prospect: Dictionnaire contenant les informations du prospect

    Returns:
        Score entre 1.0 et 10.0
    """
    score = 0.0

    # 1. Profil (40% du score total)
    profil_scores = {
        "A": 4.0,  # Pas de site : priorité max
        "B": 3.0,  # Site obsolète : priorité haute
        "C": 2.0,  # Site sans conversion : priorité moyenne
        "D": 1.0   # Optimisation : priorité basse
    }
    score += profil_scores.get(prospect.get("profil", ""), 0)

    # 2. Secteur d'activité (25% du score)
    secteurs_premium = [
        "conseil", "expertise", "ingénierie", "formation",
        "recrutement", "services b2b", "bet", "architecture"
    ]
    secteurs_moyens = [
        "commerce", "artisanat", "santé", "immobilier"
    ]

    secteur = prospect.get("secteur_activite", "").lower()
    if any(s in secteur for s in secteurs_premium):
        score += 2.5
    elif any(s in secteur for s in secteurs_moyens):
        score += 1.5
    else:
        score += 1.0

    # 3. Taille entreprise / Budget potentiel (20% du score)
    taille = prospect.get("taille", "")
    if "PME" in taille or "ETI" in taille:
        score += 2.0
    elif "TPE" in taille:
        score += 1.5
    else:
        score += 1.0

    # 4. Accessibilité contact (15% du score)
    if prospect.get("email_general") and prospect["email_general"] != "Non trouvé":
        score += 0.75
    if prospect.get("telephone") and prospect["telephone"] != "Non trouvé":
        score += 0.75

    # 5. Bonus
    if prospect.get("linkedin_entreprise") and "linkedin.com" in prospect.get("linkedin_entreprise", ""):
        score += 0.3
    if prospect.get("nom_dirigeant") and prospect["nom_dirigeant"] != "Non trouvé":
        score += 0.2

    # Arrondir et limiter à 1-10
    score = round(score, 1)
    return min(10.0, max(1.0, score))


def generer_csv(prospects: List[Dict[str, Any]], nom_fichier: str) -> str:
    """
    Génère un fichier CSV formaté à partir d'une liste de prospects

    Args:
        prospects: Liste de dictionnaires contenant les infos prospects
        nom_fichier: Chemin du fichier CSV à créer

    Returns:
        Chemin du fichier créé
    """
    headers = [
        "Nom Entreprise", "Secteur", "Description", "Ville", "Region",
        "Site Web", "Email", "Telephone", "LinkedIn", "Dirigeant",
        "Profil", "Score", "Budget Estimé", "Pain Points",
        "Justification", "Opportunité", "Date Analyse"
    ]

    # Calculer scores si pas déjà fait
    for p in prospects:
        if "score_priorite" not in p or p["score_priorite"] == 0:
            p["score_priorite"] = calculer_score(p)

    # Trier par score décroissant
    prospects_tries = sorted(prospects, key=lambda x: x.get("score_priorite", 0), reverse=True)

    with open(nom_fichier, 'w', newline='', encoding='utf-8-sig') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers, quoting=csv.QUOTE_ALL)
        writer.writeheader()

        for p in prospects_tries:
            # Formater pain points
            pain_points_str = ", ".join(p.get("pain_points", [])) if isinstance(p.get("pain_points"), list) else p.get("pain_points", "")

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
                "Pain Points": pain_points_str,
                "Justification": p.get("justification_detaillee", ""),
                "Opportunité": p.get("opportunite", ""),
                "Date Analyse": datetime.now().strftime("%Y-%m-%d")
            })

    return nom_fichier


def calculer_statistiques(prospects: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Calcule des statistiques sur une liste de prospects

    Args:
        prospects: Liste de prospects

    Returns:
        Dictionnaire de statistiques
    """
    stats = {
        "total": len(prospects),
        "par_profil": {"A": 0, "B": 0, "C": 0, "D": 0},
        "par_score": {"hot_9_10": 0, "chaud_7_8": 0, "tiede_5_6": 0, "froid_3_4": 0, "tres_froid_1_2": 0},
        "par_region": {},
        "contact_trouve": {"email": 0, "telephone": 0, "linkedin": 0},
        "score_moyen": 0.0,
        "budget_total_min": 0,
        "budget_total_max": 0
    }

    total_score = 0

    for p in prospects:
        # Profils
        profil = p.get("profil", "")
        if profil in stats["par_profil"]:
            stats["par_profil"][profil] += 1

        # Scores
        score = p.get("score_priorite", 0)
        total_score += score
        if score >= 9:
            stats["par_score"]["hot_9_10"] += 1
        elif score >= 7:
            stats["par_score"]["chaud_7_8"] += 1
        elif score >= 5:
            stats["par_score"]["tiede_5_6"] += 1
        elif score >= 3:
            stats["par_score"]["froid_3_4"] += 1
        else:
            stats["par_score"]["tres_froid_1_2"] += 1

        # Régions
        region = p.get("region", "Non spécifiée")
        stats["par_region"][region] = stats["par_region"].get(region, 0) + 1

        # Contacts
        if p.get("email_general") and p["email_general"] != "Non trouvé":
            stats["contact_trouve"]["email"] += 1
        if p.get("telephone") and p["telephone"] != "Non trouvé":
            stats["contact_trouve"]["telephone"] += 1
        if p.get("linkedin_entreprise") and p["linkedin_entreprise"] != "Non trouvé":
            stats["contact_trouve"]["linkedin"] += 1

        # Budget
        budget = p.get("budget_estime", "")
        if budget and "-" in budget:
            try:
                parts = budget.replace("€", "").replace(" ", "").split("-")
                stats["budget_total_min"] += int(parts[0])
                stats["budget_total_max"] += int(parts[1])
            except:
                pass

    # Score moyen
    if len(prospects) > 0:
        stats["score_moyen"] = round(total_score / len(prospects), 1)

    return stats


def generer_rapport_analyse(prospects: List[Dict[str, Any]], nom_fichier: str, secteurs: str, regions: str) -> str:
    """
    Génère un rapport d'analyse markdown

    Args:
        prospects: Liste de prospects
        nom_fichier: Chemin du fichier markdown à créer
        secteurs: Secteurs analysés
        regions: Régions analysées

    Returns:
        Chemin du fichier créé
    """
    stats = calculer_statistiques(prospects)
    date = datetime.now().strftime("%Y-%m-%d")

    # Trier par score pour top 10
    top_10 = sorted(prospects, key=lambda x: x.get("score_priorite", 0), reverse=True)[:10]

    rapport = f"""# Rapport d'Analyse Prospection B2B
**Date** : {date}
**Secteur(s)** : {secteurs}
**Zone géographique** : {regions}
**Nombre de prospects analysés** : {stats['total']}

---

## 📊 STATISTIQUES GLOBALES

### Répartition par Profil
- **Profil A** (Pas de site) : {stats['par_profil']['A']} prospects ({round(stats['par_profil']['A']/stats['total']*100, 1) if stats['total'] > 0 else 0}%)
- **Profil B** (Site obsolète) : {stats['par_profil']['B']} prospects ({round(stats['par_profil']['B']/stats['total']*100, 1) if stats['total'] > 0 else 0}%)
- **Profil C** (Sans tunnel) : {stats['par_profil']['C']} prospects ({round(stats['par_profil']['C']/stats['total']*100, 1) if stats['total'] > 0 else 0}%)
- **Profil D** (Non optimisé) : {stats['par_profil']['D']} prospects ({round(stats['par_profil']['D']/stats['total']*100, 1) if stats['total'] > 0 else 0}%)

### Répartition par Score
- **9-10** (HOT) : {stats['par_score']['hot_9_10']} prospects
- **7-8** (CHAUD) : {stats['par_score']['chaud_7_8']} prospects
- **5-6** (TIÈDE) : {stats['par_score']['tiede_5_6']} prospects
- **3-4** (FROID) : {stats['par_score']['froid_3_4']} prospects
- **Score moyen** : {stats['score_moyen']}/10

### Répartition géographique
"""

    for region, count in sorted(stats['par_region'].items(), key=lambda x: x[1], reverse=True):
        rapport += f"- {region} : {count} prospects\n"

    rapport += f"""
### Contacts trouvés
- **Email** : {stats['contact_trouve']['email']} prospects ({round(stats['contact_trouve']['email']/stats['total']*100, 1) if stats['total'] > 0 else 0}%)
- **Téléphone** : {stats['contact_trouve']['telephone']} prospects ({round(stats['contact_trouve']['telephone']/stats['total']*100, 1) if stats['total'] > 0 else 0}%)
- **LinkedIn** : {stats['contact_trouve']['linkedin']} prospects ({round(stats['contact_trouve']['linkedin']/stats['total']*100, 1) if stats['total'] > 0 else 0}%)

### Budget total estimé
- **Minimum** : {stats['budget_total_min']:,}€
- **Maximum** : {stats['budget_total_max']:,}€
- **Moyenne par prospect** : {round(stats['budget_total_min']/stats['total'], 0) if stats['total'] > 0 else 0:,}€ - {round(stats['budget_total_max']/stats['total'], 0) if stats['total'] > 0 else 0:,}€

---

## 🏆 TOP 10 PROSPECTS PRIORITAIRES

"""

    for i, p in enumerate(top_10, 1):
        rapport += f"""
{i}. **{p.get('nom_entreprise', 'N/A')}** - Score {p.get('score_priorite', 0)}/10 - Profil {p.get('profil', 'N/A')}
   - Secteur : {p.get('secteur_activite', 'N/A')}
   - Localisation : {p.get('ville', 'N/A')}
   - Budget estimé : {p.get('budget_estime', 'N/A')}
   - Justification : {p.get('justification_detaillee', 'N/A')[:150]}...
   - Contact : {p.get('email_general', 'Email non trouvé')} / {p.get('telephone', 'Tél non trouvé')}
"""

    rapport += f"""
---

## 💡 INSIGHTS SECTORIELS

### Tendances observées
- {round(stats['par_profil']['A']/stats['total']*100, 1) if stats['total'] > 0 else 0}% des entreprises n'ont pas de site web
- {round(stats['par_profil']['B']/stats['total']*100, 1) if stats['total'] > 0 else 0}% ont un site obsolète ou non-responsive
- {round(stats['par_profil']['C']/stats['total']*100, 1) if stats['total'] > 0 else 0}% ont un site moderne mais sans stratégie de conversion

### Opportunités identifiées
1. **Profil A** : Opportunité de création de site web from scratch
2. **Profil B** : Opportunité de refonte complète avec approche moderne
3. **Profil C** : Opportunité d'implémentation de tunnel de conversion

### Recommandations stratégiques
- Prioriser les {stats['par_score']['hot_9_10']} prospects HOT (score 9-10)
- Focus sur Profil A et B pour quick wins
- Approche tunnel de conversion pour Profil C

---

## 📞 PLAN D'ACTION RECOMMANDÉ

### Semaine 1 : Prospects HOT (Score 9-10)
- Contacter les {stats['par_score']['hot_9_10']} prospects prioritaires
- Objectif : {round(stats['par_score']['hot_9_10'] * 0.3)} RDV obtenus (taux 30%)

### Semaine 2 : Prospects CHAUD (Score 7-8)
- Contacter les {stats['par_score']['chaud_7_8']} prospects chauds
- Objectif : {round(stats['par_score']['chaud_7_8'] * 0.2)} RDV obtenus (taux 20%)

### Semaine 3-4 : Prospects TIÈDE (Score 5-6)
- Nurturing email automatisé pour {stats['par_score']['tiede_5_6']} prospects
- Focus : éducation + contenu de valeur
- Objectif : qualifier pour relance ultérieure

---

## 📁 FICHIERS GÉNÉRÉS

- ✅ CSV complet avec {stats['total']} prospects
- ✅ Templates de prospection personnalisés
- ✅ Rapport d'analyse (ce fichier)

---

## ⚠️ NOTES IMPORTANTES

- **Validation manuelle recommandée** pour les prospects score >8
- **RGPD** : Toutes les données proviennent de sources publiques
- **Fraîcheur** : Analyse réalisée le {date}, revalider sous 3 mois

---

Rapport généré automatiquement par B2B Prospector Skill
"""

    with open(nom_fichier, 'w', encoding='utf-8') as f:
        f.write(rapport)

    return nom_fichier


if __name__ == "__main__":
    # Test rapide
    test_prospects = [
        {
            "nom_entreprise": "Test Conseil SARL",
            "secteur_activite": "Conseil en stratégie",
            "ville": "Paris",
            "region": "Île-de-France",
            "site_web": "Pas de site web",
            "email_general": "contact@testconseil.fr",
            "telephone": "+33123456789",
            "profil": "A",
            "score_priorite": 9.5,
            "budget_estime": "15000-35000",
            "pain_points": ["Invisibilité digitale", "Pas de génération leads"],
            "justification_detaillee": "Cabinet conseil sans présence web",
            "opportunite": "Création site + tunnel conversion"
        }
    ]

    print("Test génération CSV...")
    generer_csv(test_prospects, "/tmp/test_prospects.csv")
    print("✅ CSV généré : /tmp/test_prospects.csv")

    print("\nTest génération rapport...")
    generer_rapport_analyse(test_prospects, "/tmp/test_rapport.md", "Conseil", "France")
    print("✅ Rapport généré : /tmp/test_rapport.md")

    print("\nTest statistiques...")
    stats = calculer_statistiques(test_prospects)
    print(f"✅ Stats : {stats}")
