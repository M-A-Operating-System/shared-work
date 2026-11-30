# Private Equity Data Model - Working Folder

Working folder for the Private Equity data model. The design document is the **target state**: the intended final design, which leads the Data Design Authority (DDA) rather than following it.

| File | Purpose |
|---|---|
| `private-equity-data-design-document.md` | Data Model Design Document (package PE-STRUCT-20261114-01, dated 2026-11-14) |
| `*.json` | Package definition files (domains, roles, relationships, concepts, attributes, lookups, requirements, sources, state and so on) |
| `dda-changeset.json` | The changes DDA needs to reach this target state, including retirements to confirm before applying |

## Target state compared with DDA (2026-11-14)

| Area | Target design | DDA today |
|---|---|---|
| Transaction parties | One role and one relationship (`LegalEntityTransactionParty`), with the side (paid or received), amount, purpose and units on each party | Relationship DMR000000037 exists, but its description says the amount belongs to the transaction (open decision DEC004) |
| Valuations | One `Valuation` concept with a measure list (net asset value, equity value, enterprise value), linked to the fund valued (`ValuationPrivateEquityFundValued`) and to the portfolio company valued (`ValuationPrivateEquityPortCoValued`) | Matches. DMR000000039 now links to the fund and DMR000000050 to the portfolio company; `LegalEntityValuations` (DMC000000112) and the general valued-entity role (DMO000000019) are still to be retired |
| Instrument traded | `TransactionInstrumentTraded` | Not yet created |
| Accounts | Not in this design; open question SCQ001 (needs an agreed requirement, owner and source) | The Private Equity model includes `AccountTransactionBooking` (DMR000000038) and `PrivateEquityFundAccountBeneficialOwnership` (DMR000000051) |

Open design decisions are in section 10 of the document (DEC001 to DEC005).

## Not yet refreshed

- `validation.json` is the report from the 2026-10-28 baseline and has not been re-run. It records one blocking defect (RN03, change vocabulary), which appears to come from the standard MAOS introduction text and needs confirming, and 22 advisory items.
- The generator scripts that produce these files are not in this folder.

## DDA status as at 2026-11-29

The design is the target state and stays ahead of DDA. Since the last baseline, DDA has gained the lists ValuationMeasures (DLT000000176), TransactionTypes (DLT000000177) and UniversalTransactionComponentTypes (DLT000000178), and the attributes ValuationMeasure (DMA000000988), TransactionType (DMA000000989) and TransactionLegComponent (DMA000000990). The retired valuation records (the LegalEntityValuations concept, the Valued Legal Entity role and six old attributes) have been deleted in DDA. The retire operations in `dda-changeset.json` are marked as applied.

## Status as at 2026-11-30

Scope: target-state design for the fund and ownership core of the private equity model, with transactions, valuations and accounts attached to the fund. It is an MVP for discussion, not a finished model.

- Descriptions of the model, its relationships, roles, concepts and attributes in DDA were rewritten in plain executive English on 2026-11-30. The wording in this folder is the target-state wording and still differs from DDA in places.
- The legacy Position concept (DMC000000149) is marked retired in DDA.
- The verb pair on the company valuation link (DMR000000050) is now "Appraises" and "Is Appraised By", so the two valuation links no longer share a pair.
- Known gaps: Transaction Party is not joined to Limited Partner, Fund and Portfolio Company (needs role generalisation on the platform; draft issue prepared); board and advisory seats are a separate cluster; instruments are held only by an ID on a leg.
- Open decisions: DEC001-003 and DEC005 (DEC005 also raises validation item S07), and the convention for two-way relationships ([#1186](https://github.com/M-A-Operating-System/datadesign/issues/1186)).
- Leg party and account IDs stay. A leg records who and which account for that leg. The transaction party and account booking relationships give navigation at transaction level.
- Validation as at 2026-11-30: one blocking item (the editorial review has not been recorded) and one material item (S07).
