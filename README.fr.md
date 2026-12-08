# Michael Chaloux Stark — CSU–Ω Research Lab

![Bannière CSU Omega](assets/csu-omega-banner.svg)

[English](README.md) · [Atlas des projets](research/PROJECTS.md) · [Résultats et limites](research/EVIDENCE.md) · [Contribuer](CONTRIBUTING.md)

## Défi public : réfuter la règle, pas seulement le code

[![Défi Break-It](assets/break-it.svg)](research/CHALLENGE.md)

Quatre axes distinctifs : géométrie exécutable, méta-vérification, évolution bornée et fédération de preuves. Le [laboratoire interactif](docs/playground.html) illustre trois mécanismes ; le [défi scientifique](research/CHALLENGE.md) invite à les réfuter et les améliorer. [Dossier de recherche](research/FLAGSHIP.md) · [Textes à partager](research/SHARE.md).

## Une architecture de recherche auditable

Le programme CSU–Ω étudie la composition de moteurs spécialisés : optimisation, géométrie computationnelle, mémoire, systèmes distribués, cryptographie, vérification formelle et simulation. Chaque hypothèse doit être reliée à son domaine, à une méthode de réfutation, à une référence comparative et à une mesure reproductible.

Le laboratoire public présente vingt familles de recherche, sept dossiers thématiques et des démonstrations de référence autonomes. Les archives privées ne sont pas automatiquement publiées.

| Axe | Projets |
|---|---|
| Mathématiques | RIEMANN Ω24, Ω-PROOF-FABRIC, Ω-ACI |
| Calcul | CSU-Core, Ω-ROUTER, CHIMERA, CSU–LLM |
| Géométrie | Ω-GEOMETRY, Ω-RITUAL, SIGMA, SFS |
| Données | Fractal-Bit, μ-NEXUS, Ω-MEMORY, CSU-FEDERATION |
| Adaptation | Ω-CELLULAR, QSAGA |
| Résilience | Ω-QUANTUM, ROOT GUARD, Trust Continuity, Ω-SENTINEL |

## Démarrer

```bash
git clone https://github.com/Chaloux666/michael-chaloux-stark.git
cd michael-chaloux-stark
python -m unittest discover -s tests -v
python lab/reference.py
python -m lab.experiments
python -m lab.flagship
```

Le second banc compare l'index spatial à un balayage exhaustif, un mélange de prévisions à trois politiques fixes, et les tailles de compression avec et sans coût de référence. Les expériences sont volontairement petites et lisibles. Elles distinguent modèles idéalisés, résultats rapportés et preuves effectivement vérifiées. Le programme ne revendique ni preuve de l'hypothèse de Riemann, ni résultat quantique matériel, ni supériorité universelle.

La [vitrine HTML](docs/index.html) fonctionne localement sans dépendance externe. Le document historique [Architecture Quantum-Fractale 12D et Processeur Photonique](Architecture%20Quantum-Fractale%2012D%20et%20Processeur%20Photonique.pdf) reste intact et n'est pas présenté comme un dispositif construit.

Attribution : Michael Chaloux Stark — PRC-Ω / CSU Lab. [Droits et périmètre](RIGHTS.md).
