# Michael Chaloux Stark — CSU–Ω Research Lab

![Bannière CSU Omega](assets/csu-omega-banner.svg)

[Commencer ici](START-HERE.md) · [English](README.md) · [Atlas des projets](research/PROJECTS.md) · [Résultats et limites](research/EVIDENCE.md) · [Contribuer](CONTRIBUTING.md)

## Michael Chaloux Stark × ChatGPT — coévolution humain–IA

Un duo de recherche : Michael apporte la vision architecturale, les hypothèses et les décisions ; ChatGPT (OpenAI) contribue à la formalisation, au code, aux tests, aux contre-exemples et à la rédaction. Nous faisons évoluer la méthode et les artefacts externes par une boucle de critique, d'expérimentation et de validation.

[Découvrir la coévolution et son protocole comparatif](research/COEVOLUTION.md). Ce travail ne suppose ni modification des poids du modèle ni partenariat institutionnel avec OpenAI. La responsabilité scientifique et éditoriale demeure humaine.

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

## Galerie scientifique — 80 dossiers individuels

[Pages et graphiques de chaque projet](research/gallery/README.md) · [Galerie interactive](docs/gallery.html) · [Huit nouvelles pistes](research/gallery/FRONTIERS.md).

Chaque fiche présente la question scientifique, le mécanisme, le schéma, l'état des sources, la reproduction et les limites. Les 80 fiches incluent des familles et sous-projets qui se recouvrent. Les huit nouvelles références sont exécutables avec `python -m lab.frontiers`, sans prétendre restaurer les moteurs originaux.

## Expansion : 52 entrées de recherche

[Registre détaillé](research/expansion/README.md) · [Audit des sources](research/expansion/SOURCE_AUDIT.md) · [Atlas interactif](docs/expansion.html). Les 52 entrées comprennent des sous-projets des vingt programmes initiaux. Les 32 démonstrations sont des modèles de référence bornés, pas les moteurs historiques complets. Les archives originales restent privées avant revue.

## Démarrer

```bash
git clone https://github.com/Chaloux666/michael-chaloux-stark.git
cd michael-chaloux-stark
python -m unittest discover -s tests -v
python lab/reference.py
python -m lab.experiments
python -m lab.flagship
python -m lab.expansion
```

Le second banc compare l'index spatial à un balayage exhaustif, un mélange de prévisions à trois politiques fixes, et les tailles de compression avec et sans coût de référence. Les expériences sont volontairement petites et lisibles. Elles distinguent modèles idéalisés, résultats rapportés et preuves effectivement vérifiées. Le programme ne revendique ni preuve de l'hypothèse de Riemann, ni résultat quantique matériel, ni supériorité universelle.

La [vitrine HTML](docs/index.html) fonctionne localement sans dépendance externe. Le document historique [Architecture Quantum-Fractale 12D et Processeur Photonique](Architecture%20Quantum-Fractale%2012D%20et%20Processeur%20Photonique.pdf) reste intact et n'est pas présenté comme un dispositif construit.

Attribution humaine : Michael Chaloux Stark — PRC-Ω / CSU Lab. Assistance IA : ChatGPT (OpenAI), dont GPT-6.2 pour cette révision. [Droits et périmètre](RIGHTS.md).

## Recherches et obligations actuelles

[Trois nouvelles études reproductibles](research/studies/README.md) · [Registre ROOT des corrections et publications](research/maintenance/README.md). Le nouveau banc couvre les graphes affines signés, la grille de Newton modulaire et IAAFT. L'audit structurel porte sur tous les fichiers suivis. Les obligations historiques ouvertes restent visibles.

### Relire la vitrine sans la publier

La vitrine est une candidate de publication distincte du dépôt privé. Les **80 dossiers** n’équivalent ni à 80 inventions indépendantes ni à 80 résultats reproduits. Pour examiner la version candidate, commencez par les [conditions de publication](publication/PUBLICATION-GATE.md) et [l’état des vérifications](publication/READINESS.md). Chaque modification du générateur exige un nouveau contrôle de la vitrine produite.
