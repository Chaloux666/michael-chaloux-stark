# Human × AI — a research coevolution experiment

**Michael Chaloux Stark × ChatGPT (OpenAI)**  
PRC–Ω / CSU–Ω Research Lab

[Research lab](../README.md) · [Flagship experiments](FLAGSHIP.md) · [Research method](METHOD.md) · [Break-It Challenge](CHALLENGE.md)

## Two complementary roles

| Human research architect | AI research assistant |
|---|---|
| Michael Chaloux Stark defines research directions, conceptual vocabulary, priorities and constraints. | ChatGPT assists with formalization, implementation, counterexample search, experimental design, documentation and revision. |
| Chooses which hypotheses to investigate and which artifacts to release. | Helps translate hypotheses into executable models and identifies assumptions, defects and open obligations. |
| Retains responsibility for scientific claims, publication and decisions. | Generates fallible suggestions; outputs require testing and independent scrutiny. |

This is an AI-assisted independent research program, not an institutional partnership with OpenAI. ChatGPT is credited as a tool and contributor to the research workflow, not as a human author, autonomous scientific authority or legal rights holder. Historical sessions may have involved different model versions; this documentation was prepared with GPT-6.2.

## What coevolution means here

Coevolution refers to the reciprocal revision of the human research method and the external computational artifacts used with an AI assistant. The human proposes a structure; the assistant helps formalize and test it; observations can challenge both the proposal and the method; the human chooses the next research direction. Revised contracts, code, tests, evidence and documentation persist in external artifacts.

This is **workflow-level adaptation**, not a claim that conversations changed the underlying model weights, produced a new conscious entity, or modified OpenAI's infrastructure. Contextual behavior and a specialized external research framework are distinct from model training.

## The cycle

```mermaid
flowchart LR
    H[Human: hypothesis and constraints] --> A[AI: formalization and candidates]
    A --> X[Execute and compare]
    X --> V[Check, falsify and review]
    V --> R[Versioned evidence and decisions]
    R --> H
    R --> A
```

Negative results remain in the record. Neither participant's confidence substitutes for evidence.

## Proposed coevolution experiment

Does the structured CSU–Ω human–AI workflow improve research quality compared with ordinary assistance?

Compare three conditions on the same held-out problems:

- A: the same model and tools, with a standard task prompt.
- B: the same model and tools, with CSU–Ω contracts and an evidence ledger.
- C: condition B with scheduled human review and explicit counterexample feedback.

Freeze model version, task set, evaluation rubric and resource limits. Account for human time, token use, tool calls, verification cost and failed attempts. Use blinded grading where feasible; report correct solutions, false claims, reproducibility, abstentions, latency and total cost. Preserve raw outputs and disclose contamination or evaluator dependence.

A positive result would support a claim about the workflow on the tested tasks, not a claim that the model itself has been retrained or is superior in every domain. No comparative coevolution benchmark is claimed by this document.

## Français

**Michael Chaloux Stark × ChatGPT — duo de recherche humain–IA.** Michael définit la vision, les hypothèses, les contraintes et les décisions de publication. ChatGPT contribue à la formalisation, au code, aux tests, aux contre-exemples et à la documentation. La coévolution désigne la révision réciproque de la méthode humaine et des artefacts externes, enrichis à chaque cycle de critique et de validation. Elle ne démontre ni modification des poids du modèle, ni conscience émergente, ni partenariat institutionnel avec OpenAI.

L'ambition est de mesurer la valeur du système humain–IA composé, à modèle, tâches et ressources comparables. La responsabilité scientifique et éditoriale reste humaine.
