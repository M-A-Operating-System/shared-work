# CPG - Product Definition Data Model - Working Folder

Package for the **CPG - Product Definition** data model (Food and Beverage; DDA model DMM000000005, which DDA currently names "CPG Food & Beverage Products"). It sits beside `../cpg-manufacturing/`, the model for factories, batches, packing and the supply chain. Product Definition owns what a product is, what it is made from and what it must be; Manufacturing owns where and how it is made and moved.

| File | Purpose |
|---|---|
| `*.json` (16 files) | The package: scope, sources, requirements, data requirements, domains, subjects, roles, verbs, attributes, lookups, country regions, state, baseline, validation, derived and the DDA change package |
| `cpg-product-definition-data-design-document.md` | The Data Design Document, lite edition, projected from the package. Regenerate it, never edit it. The PDF is built from it by the repository's own workflow |
| `supporting/previous-document/` | The earlier document (28 September 2026), markdown and PDF, moved here from `docs/data-models/`. **Out of date** |
| `supporting/cpg-product-definition-design-review.md` | Architect review of the 17 November 2026 document, findings ranked by severity, with decisions needed |
| `supporting/editorial-review.md` | The same-agent reading of the 10 November 2026 version. It applies to that version only |
| `supporting/render-scripts/` | `render.py <package> <static-source.md> <out.md>` and the static source it copies the cover and sections 1.1 and 1.2 from |

## Status (2026-11-30)

- **Evidence and wording fixes (30 November 2026):** claims and comparison requirements (REQ017, REQ018) now cite Regulation (EC) 1924/2006 chapter III and Article 7 and 21 CFR 101.13 instead of the Australian and Hong Kong sources, which are withdrawn (SRC012–SRC014; E01); REQ004 cites Annex VII and REQ009 cites the GS1 declared net content rule (E04, E05); four practitioner sources are no longer typed as regulator or law (E02); the comparison basis names the category of foods and the range taken into account (M07); `CASE` is removed from the unit list here, and the list shared with Manufacturing needs agreeing (M09, DEC003); the limit on language by member country is stated in SCA012 (S01); the single successor limit is stated in SCA021 and SCQ005 is withdrawn; "product definition" for the grouping is now "logical product"; the section 1.3 summary is held in `state.json` and rendered from it. Five new sources (SRC056–SRC060). Applied by `supporting/render-scripts/apply_json_fixes_1130.py` and `render.py`.

- **Health claims (29 November 2026):** health claims are in scope (review D-3). The claims concept (`ProductClaims`, SBJ008) holds four kinds in one list (LKP006): nutrition content, comparison, health, and reduction of disease risk. A claim also holds the authorisation it relies on where one is needed (ATR099). The United States structure/function claim is treated as a health claim and its health claim as a reduction of disease risk claim (SCA020). Six new sources (SRC050–SRC055) and four requirements (REQ048–REQ051). Applied by `supporting/render-scripts/apply_health_claims.py`.

- **Decisions (24 November 2026):** the model is named "CPG - Product Definition" and the change package renames the DDA record; the United Kingdom market includes Northern Ireland (SCA014, new source SRC049, allergen list described as the United Kingdom's); Appendix B is dropped from the lite edition; DEC006 (a logical product exists only where there are variants) and DEC002 (acting on a supplier's notice is out of the design) are decided, so the document holds no open choice. Applied by `supporting/render-scripts/apply_decisions_1124.py` and `render.py`.

- **Consumer goods definition (19 November 2026):** Product is used across industries, so a new concept, `ProductCPGDefinition` (SBJ022), is a one-to-one child of Product and holds the facts only a consumer goods product has: the legal name, net quantity and unit (moved from Product, identifiers kept) and an optional drop-down, `CPGProductType` (ATR098, list LKP019), with the values Logical and Local. Local is a version of a logical product that can be sold. Ingredient is not a kind: it is a role found from the formulations a product appears in (SCA018). One question is open (DEC006). Applied by `supporting/render-scripts/apply_cpg_definition.py` and `apply_cpg_kind_roles.py`.

- **Review fixes (19 November 2026):** claims name the nutrient they rest on; the stored claim-condition value and the logical-product flag are withdrawn; the two formulation rules and the model description are reworded; one assumption added (SCA017). Applied by `supporting/render-scripts/apply_review_fixes.py`.

- **Scope (17 November 2026):** the markets covered are the United States, the United Kingdom and the European Union, and no others. The design extends to other markets by adding list values; none is included by choice (SCI011, SCO013, SCA008).

- Validator v31.5 (`validate.py <package>`): **0 blocking, 0 material, 2 advisory** (the word *entity* in one concept and one list definition, the field's own word).
- Run with `--document`, the document reports four hits: three come from the supplied house text (the full-edition section names, "review" in the cover paragraph, "changed" in section 1.1) and ER02, because the recorded editorial review applies to an earlier version.
- 46 requirements, 29 data requirements, 3 domains (all reused), 21 concepts (4 reused, 17 new), 18 roles, 9 relationships, 86 attributes, 19 lists of values (15 new, 2 extended, 2 reused), 52 sources, 40 test cases (37 pass, 3 accepted limits). The change package has 148 operations.
- Reconciled with DDA on 2026-11-16: the baseline (13 domains, 86 lookup types, 28 standards) is refreshed. The unit-of-measure list is `UniversalUnitOfMeasureCodes` (DLT000000156), shared with Manufacturing.

## Decisions

- **DEC003** (decided): the unit-of-measure list is shared with CPG Manufacturing and Supply Chain.
- **DEC002** and **DEC006** (decided 24 November 2026): see the status above.
- **DEC005** (withdrawn 19 November 2026): a product sold and used as an ingredient is Local, and an ingredient by its formulations.
- **DEC004** (decided 18 November 2026): this model creates Product and holds the hierarchy of products and ingredients; CPG Manufacturing and Supply Chain refers to them. Manufacturing now refers to it (DEC009 decided the same day).

## Still open

- An independent reading of the current document (ER02). The recorded editorial review applies to an earlier version.
- Evidence items E01–E05 and the design findings M05–M09, X02 in the review.
- The change package is unapplied, and the unit-of-measure list in DDA (DLT000000156) still has no values.
