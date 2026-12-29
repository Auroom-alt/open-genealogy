# Open Genealogy

Created by Īśvara Dāsa, in collaboration with Dot (OpenAI).

Project website: [isvaradasa.com](https://isvaradasa.com).

An open-source-oriented research toolkit starter for evidence-based genealogy. The goal is to help researchers recover family history across languages, jurisdictions, archives and calendars while preserving provenance, uncertainty and privacy. This is a clean scaffold, not a finished research engine or integrated AI plugin.

## Research workflow

**Intake (planned):** begin with a single usable clue or a free-form family story. Ask only the most informative missing questions, accept unknowns, preserve provenance and competing hypotheses, and establish which materials may be searched, stored or shared. Do not delay research until a full questionnaire is completed.

1. **Coordinator** defines research questions, date ranges and scope. Assign unique IDs to people and hypotheses; do not merge similarly named people.
2. **Discovery researcher** generates queries from combinations of spelling, place, era, profession, kinship, institution and record type. Searches repository catalogues, scans and independent collections.
3. **Transcriber** reads original folios or images independently. Records uncertain characters without silently correcting names or dates; preserves old-calendar and original-language forms.
4. **Verifier** checks exact repository, collection, volume, folio/page, stable link and excerpt; distinguishes a named record, transcription, catalogue entry, unconfirmed candidate and negative search.
5. **Synthesis reviewer** compares independent readings only after the first pass. Records evidence for and against identity, alternate explanations, confidence and the next falsifiable step.
6. **Publication reviewer** approves only generalized methods, code, public repository references and synthetic examples for export. Original files and personal findings stay in the private workspace.

The workflow is provider-neutral. A future implementation may invoke local models, hosted models or human researchers through the same role contract; no provider is required. Never send private documents to a model or service without the document owner's approval and a check of its retention and access controls.

## Initial workflow: Dot-first, model-independent

The first pilot uses a persistent cloud research workflow with Dot. The intended portable core will support other assistants through provider-neutral task and evidence records. This does not imply a particular provider API, unlimited agents, or uninterrupted execution. The design preserves checkpoints, task leases, and coverage independently of the active model.

**Research loop (planned):** identify a factual gap, generate diagnostic questions, propose competing hypotheses, identify source classes and repositories, check previous coverage, reserve a novel bounded task, inspect actual evidence, independently verify, and record a result or access blocker. A negative result must include the exact searched range. A temporary error has a bounded retry; a persistent access restriction is recorded and the task changes direction without bypassing restrictions.

**Novelty gate (planned):** identify records by repository, collection, item, folio/page and act, regardless of web mirror. Link duplicate copies to the same record; preserve separately any newly verified claim, corrected reading or independent confirmation. Never announce the same evidence as a new find. Keep separate people with similar names until independently established. The pilot will compare unique verified findings per hour, duplicated tasks, errors, and source coverage, not raw request counts.

**Discovery questions:** Who else would have created a record for the event? Which institution, jurisdiction, language or historical calendar applied? What source could contradict this hypothesis? Where might a lost register have been copied? What relevant record type or documented associate has not yet been checked? Turn answers into concrete new source targets, not speculative facts.

## Evidence format (synthetic example)

Use stable identifiers rather than real identities in shared examples:

- Question: Does PERSON-A appear in SOURCE-001?
- Claim: an entry exists in an index, but the original page has not been inspected.
- Evidence: REPOSITORY-X / COLLECTION-Z / ITEM-001 / page 5.
- Status: catalogue lead, not identity proof.
- Next action: inspect the page and compare date, occupation and locality against independent records.

Preserve source and claim separately. Never interpolate missing text, invent a citation, infer kinship solely from a shared surname, or treat absence from OCR as proof of absence.

## Public research documentation

- [Research methods (Russian)](docs/RESEARCH_METHODS.md): T01–T26 modules, 57 source types, adaptive intake, query generation, duplicate-copy search, blind review and search orchestration.
- [Repository catalogue (Russian)](docs/REPOSITORIES.md): 44 public repository categories, with access caveats and two additional manuscript subcollections.
- [Historical dates (Russian)](docs/HISTORICAL_DATES.md): historical Cyrillic numerals, dates written in words, eras, indictions and calendar conversion requirements with synthetic examples.

These documents describe proposed capabilities rather than implemented features. Public repository links do not grant permission to automate, download or republish content.

## Quick start

From the project directory with Python 3.10 or newer (standard library only):

```sh
python -B tools/privacy_preflight.py .
python -B -m unittest discover -s tests -v
```

The preflight is a warning-oriented, deliberately conservative check of the proposed public tree. It blocks unexpected paths, unreviewed file types, obvious secret patterns and probable contact details. It is not proof that publication is safe. Read [SECURITY.md](SECURITY.md) before adding files.

## Repository staging

Suggested repository name: `open-genealogy`. Start with a private repository, review its complete contents and history, then explicitly approve any public transition. The public release should contain no family dataset, private records or credentials. No software license has been selected in this scaffold; choose an OSI-approved license before releasing as open source.
