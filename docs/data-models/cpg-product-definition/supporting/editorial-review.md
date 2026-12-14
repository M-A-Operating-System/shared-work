# Editorial review: CPG - Product Definition Data Model Design Document

| | |
|---|---|
| Document file name | document.md |
| Line count | 1,148 |
| Reviewer | independent agent given the document only |

---

## 1. The reading

I read the document once, top to bottom. The first 117 lines (the Version table, the "In brief" paragraph and sections 1.1 and 1.2) are about the consultancy and its method, not about the design. I skimmed them. Section 1.3 is where the document starts, and it is the best part. The six business questions are concrete and a food-industry reader will recognise them at once. The prose paragraphs around them are dense. The logical product, variant, "local" product, "version" and formulation are packed together in one paragraph, and I had to read it twice. The scope tables (2.2 and 2.3) are clear. The out-of-scope table, with the model that owns each excluded item, is the clearest thing in the document. The assumptions table (2.5) is candid, but it holds things a business owner needs to decide on or know about (Northern Ireland, EU member states, the claim-naming swap, formulations that differ by market). They are buried in single-sentence rows.

Sections 3 and 4 are readable. The requirements read like regulation, not like the company's own needs, so an owner can agree that they are true but cannot tell which ones the company has chosen to meet. The "Mistakes it must prevent" column in section 4 is a good idea. Section 5 is where most business readers will fall away. The ID scheme is never explained. The vocabulary shifts between "area", "domain", "subject" and "Canonical Roles". The role definitions in 5.3 are a fixed template, repeated 14 times. Concepts in 5.5 follow another fixed template ("You can rely on it for... It is not..."). Every one of roughly 80 attribute rows in 5.7 ends with the same sentence ("This fact is kept in this one place for a ..."). The allergen tables in 5.6 are pleasant to scan. I stopped reading 5.7 closely after about the third table. The text is so formulaic that nothing in it prompts a business owner to agree or disagree.

The people who could read this and respond are the regulatory, quality and commercial leads named as owners in section 3, up to the end of section 4 and parts of 5.6. Past that point it needs a modeller beside them. A technical lead could follow 5.4 to 5.7. Nobody reading the document can find what they are being asked to decide. The introduction says the audience "decide whether this design is recorded" in DDA. Section 2.6 says "None" and section 6 says "No design choice remains open", and these sit beside assumptions that admit unknowns. There is no worked example anywhere, so no reader sees what a recipe, a market listing or an allergen entry looks like as data.

Where I lost faith in the document was in the places where a headline claim does not survive contact with the body. The six business questions in 1.3 are the promise. Two of them ("which properties did we check" and "what must its pack say there") cannot be answered by the model as the body describes it (F04, F05). The shape of the claim taxonomy is stated as three kinds in one requirement and four everywhere else (F01). Formulation is stated to vary by market, and nothing in the model records the market (F03). "Version" and "recipe" are used in ways that contradict each other (F02). A client who reads the whole document, as I did, will find these.

---

## 2. Findings

Ordered by severity. "Wording only" means a text change. "Definition" means a definition or description has to be rewritten. "Requirement" means a requirement has to be restated. "Structural" means a structural question has to be settled.

### Blocking for sending to a client

**F01. Requirement says three kinds of claim; the rest of the document says four.**
- Where: REQ048 (section 3), against 1.3, SCI013, DRQ033, 5.6 "Kinds of claim", ATR048, SRC050.
- Quoted: REQ048 "A claim is of one of three kinds: about the nutrition of the food, about a relationship between the food and health, or about reducing the risk of a disease." SRC050 "What each of the three kinds of claim means." Against 5.6 "The four kinds of claim a pack can make" and 1.3 "A claim is a nutrition claim, a comparison, a health claim or a claim of lower disease risk."
- What is wrong: the requirement that is supposed to establish the taxonomy lists three kinds and leaves out the comparison, which the design makes a fourth kind. The traced requirement does not support the design it traces to.
- Reader takes away: either the design has a kind with no requirement behind it, or the requirement is wrong. They cannot tell which.
- Suggested: "A claim is one of four kinds: about what the food contains, a comparison with another food, a relationship between the food and health, or a reduction in the risk of a disease. The kind decides what the claim must meet." Change the note beside SRC050 to say that the Regulation defines three kinds and treats a comparison as a form of nutrition claim, and that the design lists it separately.
- Classification: factual. Severity: blocking. Effort: a requirement to restate.

**F02. "Version", "variant", "local product" and "recipe" are used in ways that contradict each other.**
- Where: 1.3 paragraph 2; 2.1; SCI001; SCA010; SCA018; REQ009; REQ010; REQ035; ROL003; 5.6 "Ways variants differ" and "Kinds of consumer goods product"; SBJ003; SBJ012.
- Quoted: 1.3 "Each size, pack and recipe is a product in its own right"; 2.1 "its variants (the sizes, packs and recipes that are sold)". But REQ035 "Versions of one product that differ only in size, format or pack count" and the list "Ways variants differ" holds only Size, Format and Pack count. REQ009 "A change to the declared ingredients... makes a different product." REQ010 "What goes into a product changes over time while it remains the same product."
- What is wrong, in three parts:
  1. Recipes are called variants in the summary and scope, but the requirement and the list of allowed values do not allow a recipe to be a variant.
  2. REQ009 and REQ010 read as opposites. They can be reconciled (declared ingredients versus other ingredients), but the document does not do it, and the 1.3 example question ("We reformulate to cut sugar by 30%") does not say whether that makes a new product or a new formulation version.
  3. "Version" means a sellable pack ("the versions that belong together", SCA010, "Each version of a product is a product in its own right"), and also a dated formulation ("Product Formulation Versions") that is explicitly the same product. "Variant", "Local product" and "version" are three words for one thing (ROL003, LOCAL, SCA010), and SCA018 admits the Variant role and the Logical/Local kind "are expected to agree; the design does not enforce it."
- Reader takes away: they cannot say whether changing a recipe makes a new product or a new version, which is the commonest change in their business.
- Suggested: use one word for each. For example, "pack variant" for a sellable member of a logical product, and "formulation version" for a dated recipe of the same product, and never bare "version". State the identity rule once, in one place, in plain terms, and say which side a sugar reduction falls on. Remove "recipes" from the variant descriptions, or add it to the list of ways variants differ and reconcile REQ035.
- Classification: factual, with clarity. Severity: blocking. Effort: a definition to rewrite and a requirement to restate.

**F03. Formulation versions are said to apply by market, and nothing in the model records the market.**
- Where: SBJ003 (5.5), SCA022, 5.7 "Product Formulation Versions", REL001 link attributes.
- Quoted: SBJ003 "There is one of these for each version of a product's formulation, with the date it applies from and the market it applies in." SCA022 "Where a product's formulation differs by market, the batch does not say which market's version it was made to."
- What is wrong: SBJ003 has two attributes, Version and Effective From. No market attribute exists, and the concept sits under Product, not under Product Markets. The formulation-line link has "Formulation Version" as a text field. A reader is told that formulation differs by market and cannot find where.
- Reader takes away: either market-specific recipes are supported and the document is silent about how, or they are not supported and the description is wrong.
- Suggested: if the market is held, add it to 5.7 and to the 5.1.3 diagram. If not, remove "and the market it applies in" and restate SCA022.
- Classification: factual. Severity: blocking. Effort: a definition to rewrite (and possibly a structural question).

**F04. The headline question "which stated properties did we check" is answered by a flag that sits at the wrong level.**
- Where: 1.3 question 5; DRQ012; SBJ017; ATR014; REL008.
- Quoted: 1.3 "Which of this ingredient's stated properties did we check, and which did we take on the supplier's word?" SBJ017 "it is not whether the organisation checked the statement, which is kept with the link to the product." ATR014 "Whether the organisation checked what the document states about the product."
- What is wrong: the question is per property. Document Declarations holds one row per property. The Verified flag sits on the link between a document and an ingredient, which is per document. A document that states five properties, two of which were checked, cannot be recorded.
- Reader takes away: the question is answerable per property. As built, it is answerable per document.
- Suggested: either restate the question as "per supplier document", or move the flag to the individual statement and fix SBJ017 and ATR014.
- Classification: factual. Severity: blocking. Effort: a definition to rewrite (or a structural question).

**F05. The headline question "what must its pack say there" has nothing in the body that supports "must".**
- Where: 1.3 question 6; DRQ007; SBJ007; 5.6 "Label items"; SBJ019.
- Quoted: 1.3 "Where and through which channels is this product sold, and what must its pack say there?" DRQ007 "Is everything this market requires on this pack present". SBJ019 "it is not the rules of the market, which are applied through the label items and claims."
- What is wrong: the label-item list is flat, with no market against any item. The one hint is "Batch number... Required in some markets only", and batch is out of scope. Label Items store what the pack prints. Nothing records which items a market requires. The design can compare pack text with itself but not with a market rule.
- Reader takes away: the design checks a pack against market requirements. It records what is printed.
- Suggested: reword both the question and DRQ007 to "what does its pack say there", or add where the market requirement is held.
- Classification: factual. Severity: blocking. Effort: a requirement to restate (or a structural question).

**F06. Section 1.2 describes stakeholder engagement and approval that the document says did not happen.**
- Where: 1.2 (opening paragraph, "Step 1", "Step 4", "Step 5"); the opening paragraph before the Version table; Appendix A intro; SCA004; Section 3 "Proposed owner".
- Quoted: 1.2 "We engage business stakeholders and data-consuming groups... Their needs are captured as plain-English business requirements"; "approved as the scope and source of knowledge for the design"; "approved logical data models". Against SCA004 "This design is built from published sources alone. The owner named for each requirement is proposed from those sources." Intro: "Every part of the design traces back to the requirement that made it necessary and to the source that evidences it." Appendix A: "Every statement in this design rests on at least one of these."
- What is wrong:
  1. A client who reads 1.2 expects their requirements, gathered from their people, and approved. Section 3 holds statements from public sources, with proposed owners.
  2. "Step 4 — Identify Lifecycle Events" is described as producing "what data must be captured at each stage", yet no section of the document is about lifecycle events. The nearest is the "stops being..." sentence at the end of each role.
  3. "Every part of the design traces" and "Every statement" are stronger than the document can support. The assumptions in 2.5 carry no sources, and ATR-level facts carry only a DRQ reference.
- Reader takes away: the process in 1.2 was followed in full. It was not.
- Suggested: say once, near the top, "This version is built from published sources. Requirement owners are proposed and have not yet confirmed the requirements." Make 1.2 a description of the method in general, labelled as such, with a sentence saying which steps this document covers.
- Classification: factual (front to back). Severity: blocking. Effort: wording, plus a structural question about where the method description lives.

### Should fix

**F07. The summary says there are "four stated limits" and the body states more.**
- Where: 1.3 paragraph 3; SCA012, SCA014, SCA020, SCA021, SCA022, SCA019.
- Quoted: "The design has four stated limits." The body also states that Northern Ireland has no entry of its own, so "a pack rule that differs for Northern Ireland alone is not held" (SCA014); that EU member countries are not mapped (SCA012); that a product split in two cannot be recorded (SCA021); that formulation differing by market is not tied to a batch (SCA022); that the register for Northern Ireland health claims "has not been read" (SCA019); and that the US structure/function claim is treated as a health claim (SCA020).
- What is wrong: the summary reads as the full list of limits. The biggest practical one for a UK business (Northern Ireland) is only in 2.5.
- Suggested: "The design has these limits" followed by a short list that includes Northern Ireland and the EU treatment, or "The main limits are..." with a pointer to 2.5.
- Classification: structure. Severity: should fix. Effort: wording only.

**F08. The summary says no source describes a shelf-life rule; REQ025 states one.**
- Where: 1.3 paragraph 3; REQ025; SRC024, SRC025, SRC061.
- Quoted: 1.3 "It keeps a shelf life for each product and does not work one out from the shelf lives of its ingredients, because none of the sources describe a rule for doing so." REQ025 "the shelf life of a finished product cannot exceed that of its shortest-lived ingredient unless processing extends it." SRC061: "it limits the shelf life of what is made from it."
- What is wrong: REQ025 is a rule, with two sources behind it. SRC025 says it does not say that, but SRC061 and SRC024 are quoted as supporting it.
- Reader takes away: either a rule is stated and the design chose not to apply it, or no rule exists.
- Suggested: "It does not work a product's shelf life out from its ingredients, because the rule depends on the processing, which the sources do not describe."
- Classification: factual. Severity: should fix. Effort: wording only.

**F09. "Open questions: None" and "No design choice remains open" sit beside admitted unknowns, and speak in process terms.**
- Where: 2.6, 6, SCA006, SCA019.
- Quoted: 2.6 "None." 6 "No design choice remains open." SCA019 "The register that authorises a claim in Northern Ireland has not been read". SCA006 "Whether the others exist is not known."
- What is wrong: the unread register and the unknown existence of the commercial and digital marketing models are open. "Outstanding Decisions" is a project-status heading. Two near-empty sections add nothing, and the one decision the introduction says the reader has to make (whether to record the design in DDA) appears nowhere.
- Suggested: merge 2.6 and 6 into one section, "What we need you to confirm", listing the unknowns in SCA006 and SCA019 and the NI position in SCA014, with an owner against each. If there is truly nothing, delete both sections.
- Classification: structure and process. Severity: should fix. Effort: a structural question.

**F10. "Ingredient" includes packaging, and the attributes behave as if it does not.**
- Where: ROL002; SCI002; SCA007; REQ028; DRQ014; ATR001, ATR002, ATR004; 5.6 "Units of measure".
- Quoted: ATR004 "Where the ingredient falls in the declared list for the product, worked out from the quantities used, heaviest first", Required: Yes. ATR001 "How much of the ingredient is used... by weight, as weighed at the time of use." The unit list includes Litre, Each and Per cent. ROL002: "A product is an Ingredient while it goes into another product, or may go into one." DRQ014: "ingredient or packaging item".
- What is wrong:
  1. ROL002 never says that packaging is an ingredient. A reader of "Ingredient" would not think so.
  2. A packaging line cannot have a position in the ingredient list, but Declaration Order is required for every line.
  3. "By weight" and "heaviest first" cannot be worked out across lines whose units are litres, each or per cent.
  4. SCA018 says an ingredient "is found from the formulations it appears in". ROL002 adds "or may go into one" and "cleared for none", which are different tests.
- Suggested: say in ROL002 that packaging counts as an ingredient for formulation and supplier purposes, but not for the declared list. Make Declaration Order not required (or applicable to ingredients only). Say how mixed units are compared.
- Classification: factual. Severity: should fix. Effort: a definition to rewrite.

**F11. Role definitions say "It is not X" about roles that the document says one product can play together.**
- Where: 5.3 (every row); 5.3 intro; ROL001, ROL003, ROL007, ROL008, ROL011, ROL013.
- Quoted: 5.3 intro "The same product can play several roles at once." ROL003 "It is not a Made Product, which is defined by what goes into it." ROL001 "It is not a Variant." ROL013 "It is not a Certification Holder."
- What is wrong: a Variant has its own formulation (1.3, SCA010), so it is a Made Product. A labelled product commonly holds a certification. The sentences mean "is a different thing from", but they read as "cannot be both".
- Also, every role ends with a near-identical sentence ("A product that... stops being ..., and its earlier ... remains on record"). It is the same statement 14 times and adds nothing about this model. Some are odd ("A document stays an Issued Document for good, because who issued it does not change").
- Suggested: "It is separate from a Variant: a Variant is about the group a product belongs to; a Made Product is about what goes into it. A product can be both." State the "remains on record" principle once at the head of 5.3.
- Classification: clarity and substance. Severity: should fix. Effort: wording only.

**F12. The Comparator role is a product, but the comparison basis may not be a product.**
- Where: ROL008; REL004; ATR008, ATR009.
- Quoted: ROL008 "A product is a Comparator while it is used to compare another product... whether a named product or an average of leading brands." ATR008 "a named product, the average of leading brands, or a food composition database."
- What is wrong: the relationship is between two products. An average of leading brands or a database is not a product. A reader cannot tell what plays the Comparator.
- Suggested: say what is held when the comparator is not a product (for example, a pseudo-product, or the text in Basis only).
- Classification: clarity. Severity: should fix. Effort: a definition to rewrite.

**F13. The US/EU claim-name swap is correct but risky, and the "Health claim" value says something the US half contradicts.**
- Where: 5.6 "Kinds of claim"; SCA020; REQ049, REQ050; ATR099.
- Quoted: HEALTH "...It rests on an authorisation and on conditions of use. The United States calls this a structure/function claim." RISK_REDUCTION "...The United States calls this a health claim." REQ050 "A claim about how a nutrient affects the structure or function of the body is not authorised in advance".
- What is wrong:
  1. The same words mean different things in the two systems. A US regulatory reader seeing "Health claim" will assume FDA-authorised. A US reader seeing "Reduction of disease risk" will not recognise their own "health claim".
  2. HEALTH is described as "rests on an authorisation", yet REQ050 says the US form is not authorised in advance, and the Authorisation attribute mentions "the notice given to FDA".
- Suggested: put the mapping in a small table in 2.5 or 5.6 (EU/UK term, US term, model value), and reword the HEALTH meaning to "Authorised in advance in the EU and UK. In the US, a notification to FDA."
- Classification: clarity and factual. Severity: should fix. Effort: wording only.

**F14. The nutrient list is a UK/EU declaration and cannot hold a US one. The reference basis is not recorded.**
- Where: 5.6 "Nutrients"; ATR038; ATR037; 1.3 ("three markets").
- Quoted: "energy, fat, saturates, carbohydrate, sugars, protein and salt. Others may be shown as well." Elsewhere in 5.6: "Each list is a fixed set of allowed answers." ATR038 "per the reference quantity stated on the pack, in the unit for that nutrient."
- What is wrong:
  1. A US panel needs trans fat, cholesterol, sodium, fibre, added sugars, vitamin D and others. The list is closed, so "others may be shown" cannot be recorded. The design is declared to cover the United States.
  2. Value is "per the reference quantity", but neither the quantity (per 100 g, per serving) nor the unit is an attribute.
- Reader takes away: a US nutrition panel can be kept. It cannot.
- Suggested: either extend the list to the US required nutrients, or say plainly that the nutrition declaration is held to the EU/UK set. Add the reference quantity and unit, or say where they are.
- Classification: factual/substance. Severity: should fix. Effort: a definition to rewrite.

**F15. "Free of" statements are mentioned and cannot be held.**
- Where: REQ045; DRQ008; 5.6 "Whether an allergen is contained or may be present"; 5.6 "Kinds of claim".
- Quoted: REQ045 "...not used for an allergen that is also declared as contained or claimed as absent." DRQ008 mistake: "A product declared free of an allergen one of its ingredients carries."
- What is wrong: Presence has two values, Contains and May contain. The kinds of claim are four, none of them an absence claim ("gluten free", "nut free"). The mistake the model is supposed to prevent cannot be entered.
- Suggested: add the form of an absence claim, or remove the reference.
- Classification: substance (completeness). Severity: should fix. Effort: a structural question.

**F16. Process, status and research-state language is in the design.**
- Where: Version table; SCA004; SCA019; 2.6; 6; Appendix A column "Why it is included".
- Quoted: "Method version 31.5". SCA019 "has not been read". SRC026 "The one source read that ties..." SRC024 "It is read beside the regulator's own guidance." SRC021 "It is read beside the standard's own wording". SCO013 and SCA008: "none is included here by choice". 6 "Outstanding Decisions".
- What is wrong: "Method version" means nothing to the owner. The sources column describes how the author read, not what the source supports. There is no document version, author, owner or status. "By choice" is a defence of a decision no one has questioned.
- Suggested: replace "Method version" with document version, prepared-for, prepared-by and status. Rewrite the source notes as what each source establishes, and say how reliable it is where that matters.
- Classification: structure (process in design). Severity: should fix. Effort: wording only.

**F17. One idea, many names: area, domain, subject; concept, subject; list, lookup, list of values.**
- Where: 1.2 Step 2; 1.3 table; 5.1.1; 5.2 title and columns; 5.3 "Area"; 5.5 IDs (SBJ); 5.6 title; 5.7 intro.
- Quoted: 1.2 "map them to domains representing the immutable subjects of the data". 5.2 "Subject Domains" (column "Domain"). 5.3 column "Area". 5.5 IDs "SBJ001 Product". 5.6 "Lookups and Values", each "List". 1.3 "Areas of the business covered (domains)". Also "consumer goods definition" (1.3, SCA018) is the concept "Product CPG Definition". Link names ("Product Variants (the link)") first appear in 5.6 ("Used for: Product Variants") and 5.7, and are never tied to 5.4.
- What is wrong: SBJ stands for subject but marks concepts; "subject" in 1.2 means domain. A reader who learns "domain" in 1.3 meets "area" in 5.3 and "subject" in 1.2 and 5.5, and is left to work it out.
- Suggested: choose one word for each (for example, "area" throughout the text, with "domain" only as DDA's term in 5.2) and say once what each ID prefix means. Rename SBJ or explain it. Give the link groups their names in 5.4.
- Classification: language and coherence. Severity: should fix. Effort: wording only, plus an ID legend.

**F18. Modelling and consultancy vocabulary where the document promises plain English.**
- Where: 1.2; DRQ001; 5.2; 5.3; 5.4; SCO011; SCA021.
- Quoted (with a plain version as a suggestion):
  - 1.2 "Subject-Based Data Modelling... immutable subjects of the data... mastered subjects". The business reader takes it to mean nothing in particular. Plain: "We start from the things the business keeps information about (products, organisations, documents), which do not change from one process to the next."
  - DRQ001 "The relationship is a composition, which cannot loop back on itself". Plain: "A product cannot be listed as an ingredient of itself, directly or through other products." The rule is not visible in 5.4 either: REL001 is shown as "Many to many".
  - SCO011 "held on the general Master record as a Successor field (DMA000000910)". A DDA code in a scope table. Plain: "held in DDA for every kind of record, not just products."
  - 5.3 heading "Canonical Roles", 5.4 heading "Role–Verb–Role Relationships", 5.6 heading "Lookups and Values". Plain: "Roles", "How roles relate", "Lists of allowed values".
  - 1.3 "hang from that listing", "is found from the formulations it appears in". Plain: "belong to that listing", "is identified by looking at the formulations it appears in".
  - 1.2 "The methodology deliberately avoids overly technical terminology", yet the document uses the above.
  - "Summary of Findings": the design is not a set of findings. Plain: "Summary".
- Classification: language. Severity: should fix. Effort: wording only.

**F19. Formulaic text is repeated until it carries no information.**
- Where: 5.7 (about 80 rows); 5.3 (14 rows); 5.5 (20 rows); 1.3, SCO013 and SCA008 (the markets sentence).
- Quoted: "This fact is kept in this one place for a product." (ends every attribute description). "You can rely on it for ... It is not ..." (every concept). "It holds a market as a value in its lists, so it extends to any other country or wider region without a change of structure, but none is included here by choice." (three times, nearly word for word, and again as SCA008's first half).
- What is wrong: the repeated sentence has no meaning for a business reader and hides the real descriptions. The exceptions that matter (for example "worked out from the facts it names and is never typed in", ATR004, ATR009, ATR035) disappear among rows that look the same.
- Suggested: say the "one place" rule once at the head of 5.7 and cut it from rows. Keep the "worked out and never typed in" note, and show it in a separate column or with a marker. Keep the markets sentence in 2.3 only.
- Classification: substance. Severity: should fix. Effort: wording only.

**F20. LKP009 describes a model that does not exist as contributing to a list.**
- Where: 5.6 "Units of measure"; 2.3; SCA006.
- Quoted: "DDA already holds this list, created without values. CPG Manufacturing and Supply Chain contributes the same values and adds one more, for cases." Against 2.3 "The CPG Manufacturing and Supply Chain model is proposed and is not yet in DDA."
- What is wrong: a model not yet in DDA cannot contribute values. A reader cannot tell what this design adds and what is someone else's. "Adds one more, for cases" is also about packing, which SCO010 puts out of scope.
- Suggested: "This design adds these six values. The proposed manufacturing model is expected to add 'case'."
- Classification: factual (contradiction). Severity: should fix. Effort: wording only.

**F21. Responsible Business wording does not cover the importer, and the verb differs between places.**
- Where: ROL013, ROL014; REQ042; REL007; the model description quoted in section 5.
- Quoted: REQ042 "...or, where that business is not established in the market, the importer". ROL014 "An organisation is a Responsible Business while it markets a product under its own name and address." Model description: "A Labelled Product names a Responsible Business". REL007: "is marketed by".
- What is wrong: an importer does not market the product under its own name. The relationship is read "names" in one place and "is marketed by" in another.
- Suggested: ROL014 "...while the pack names it as answerable for the product: the business it is marketed under, or the importer where that business is not established in the market." Use one verb.
- Classification: clarity. Severity: should fix. Effort: a definition to rewrite.

**F22. Sections 1.1 and 1.2 are about the consultancy, sit before the design and restate their own headings.**
- Where: 1.1, 1.2.
- Quoted: heading "1.1 About M&A Operating System" followed by "M&A Operating System — AI & Data Advisory Practice" (the same words again). 1.1 lists services for "Legal Entity, Beneficial Owner, People, Securities" and "customer identity, segmentation, personalization".
- What is wrong: a client for a food-and-beverage design gets 70 lines of marketing and method before the first line about their business. The capability list is unrelated to this client. The sub-heading repeats the heading.
- Suggested: move 1.1 and 1.2 to an appendix, or cut each to a short paragraph. Start section 1 with the summary.
- Classification: substance and structure. Severity: should fix. Effort: a structural question.

**F23. Section 2.4 says Products is "used as DDA already holds" it, and 5.2 says DDA holds nothing for it.**
- Where: 2.4, 5.2, 5, 1.3.
- Quoted: 2.4 "These are used as DDA already holds them." 5.2 "The domain has no concepts in DDA yet, so this design adds them." 5 "CPG - Product Definition (DMM000000005), with nothing yet in it."
- What is wrong: Products is "shared with other models" but the design creates all its concepts, 16 of 17 new ones. The statement is true of Legal Entities and Documents only.
- Suggested: say that Legal Entities and Documents are reused as held, and that Products is held in DDA as a domain but with no concepts, which this design adds.
- Classification: factual. Severity: should fix. Effort: wording only.

**F24. The two domain-level diagrams add nothing to the tables, and the text around them has slips.**
- Where: 5.1 intro; 5.1.1; 5.1.2; 5.7 intro.
- Quoted: 5.1.1 "Areas DDA already holds are solid." All three boxes are drawn the same, so the sentence describes a distinction that does not appear. 5.1 intro lists "areas in 5.2, roles in 5.3, relationships in 5.4, concepts in 5.5 and lists of values in 5.6" and omits attributes (5.7). 5.7 intro says "the links between products", but the links include document-to-product and product-to-organisation.
- What is wrong:
  1. The nine relationships appear three times: 5.1.1, 5.1.2, 5.4. 5.1.1 has three boxes and nine arrows, four of them loops on one box, each labelled with a full sentence. It is the least legible of the three and adds nothing.
  2. 5.1.2 shows the same nine edges grouped by area, which is a useful picture of which roles live in which area.
  3. 5.1.3: every arrow is labelled "may have many, or none". Fourteen identical labels carry no information, and every box repeats its area name ("Product / PRODUCTS").
- I found no edge without a relationship row behind it. The diagrams and tables agree.
- Suggested: drop 5.1.1 or fold it into 5.1.2. Remove the "solid" sentence. Fix the two intro slips. Label arrows only where they differ.
- Classification: structure. Severity: should fix. Effort: a structural question.

**F25. The count table in 1.3 shows different numbers from the sentence above it, without saying why.**
- Where: 1.3.
- Quoted: "This design creates seventeen concepts... fifteen lists of values" and the table "Concepts... 21", "Lists of allowed values 19". The domain row says "3 (3 already in DDA)".
- What is wrong: it reconciles if the reader works out that four concepts and four lists already exist, but nothing says so beside the table.
- Suggested: "Concepts 21 (17 new, 4 already in DDA)"; "Lists of allowed values 19 (15 new, 4 already in DDA)".
- Classification: clarity. Severity: should fix. Effort: wording only.

**F26. There is no worked example, no ID legend and no plain statement of who reviews what.**
- Where: whole document; 5 intro; 3.
- What is wrong: the document is 1,148 lines for a business reader and never shows what the data looks like. An owner cannot judge "Product Claims" or "Product Markets" without seeing one product, one market, one claim. The prefixes REQ, DRQ, SCI, SCO, SCS, SCA, DOM, ROL, REL, SBJ, LKP, ATR and SRC are never explained. No section says which owner (technical lead, regulatory lead, quality manager, commercial lead, procurement lead, data steward) is expected to confirm which sections. The owners in 3 are role titles only.
- Suggested: add a half-page worked example (a biscuit in the UK and the US: its formulation, one allergen, one claim, one pack item) near the start of 5, a one-paragraph ID legend after the Table of Contents, and a "who confirms what" table.
- Classification: substance (completeness). Severity: should fix. Effort: a structural question.

### Minor

**F27. The "In brief" paragraph is the first paragraph of 1.3 again.** Lines 13 and 120 repeat the same opening sentence ("This design covers what a food or beverage product is, what goes into it, where it is sold, what it must be, how long it lasts, who may supply its ingredients and what may be said about it on pack."). The "In brief" line then points to 1.3 for "the full summary". Keep the sentence once. Classification: substance. Wording only.

**F28. Identifiers jump and some are out of order.** REQ034, 036 to 038 and 044 are absent. SCI008, SCO009 and SCA011 are absent. SRC012 to 014, 031 to 034 and 040 are absent. Role IDs skip ROL005, 006, 009 and 015. In 5.2 the order is DOM001, DOM003, DOM002. The 5.5 order is SBJ001 to 012, 019 to 022, 016, 017, 013 to 015. 5.7 puts ATR093 to ATR099 in the middle, and ATR001 to ATR014 at the end. In 3, REQ035, 039 and 043 follow REQ011, and REQ022 and 023 follow them. A client will ask "what is REQ034?" Say once that numbers are not reused and gaps are removed items, or renumber. Classification: structure. Wording only.

**F29. SRC042 and SRC062 are the same source twice.** Both are Regulation 1169/2011 Article 8 at the same URL (lines 1125 and 1145) with different IDs and descriptions. Merge. Some type labels look off: SRC045 (FAO) and SRC029 (Michigan State University Extension) are "Industry practice"; SRC018 (a SALSA news page) is "Industry standard". Several requirements rest on vendor or forum pages (SRC019, SRC021, SRC010). The document is honest about it in the notes, but a client may question a requirement that rests on a batch-tracking vendor blog. Classification: factual (duplicate) and substance. Wording only.

**F30. Small inconsistencies in the allergen lists.**
- Names: "Nuts (EU)" against "Tree nuts (US)" and "Tree nuts (GB)"; "Egg (EU)" against "Eggs (GB)"; "Crustacean shellfish (US)" against "Crustaceans".
- Thresholds: EU sulphites "more than 10 mg/kg or 10 mg/L"; GB "above ten parts per million". The same rule is stated two ways.
- GB gluten: "Declared by the cereal", while the EU row says "Wheat, including spelt and khorasan...". The two are meant to be the same fourteen, so the difference is unexplained. "Khorasan" is capitalised in one and not in the other.
- "Tree nuts" is labelled "Group" in the universal list and has no members listed beneath it, unlike gluten cereals, which does.
- Value codes: "MAY-CONTAIN" (hyphen) against "RISK_REDUCTION" (underscore). "QUID" and "OPERATOR" are unexplained code names for label items.
Classification: language. Wording only.

**F31. The "When" column in section 4 mixes meanings.** "Today", "On any past date" and "Today and on any past date" appear. "On any past date" in most rows seems to mean "now and at any earlier time", and the question beside it (for example DRQ011 "what did it have to be on a past date") says so. DRQ032 is "On any past date", but SBJ022 (the CPG definition) has no date attribute. Tidy the wording, and check DRQ032 and DRQ006. Classification: clarity. Wording only.

**F32. Requirements read as regulation, not as what the company needs.** REQ004 "Ingredients are declared heaviest first" and REQ013 "An allergen is declared by the food it comes from" are facts about the world. The owner can say "true", but cannot say "we need this", and the "Proposed owner" column does not change that. Consider a short lead-in to section 3 saying the requirements are those the business is subject to, and that the owner confirms them as applicable. Some wording is awkward (REQ018 "taking account of a range of foods of that category"; SCI012 "The core product, and the hierarchy of what goes into what"). Classification: clarity. Wording only.

**F33. DRQ001 cites a "cannot loop" rule that the relationship row does not show.** 5.4 gives REL001 as "Many to many". The "composition" rule is the document's only protection against a product being an ingredient of itself and it is not stated where the relationship is described. See also F18. Classification: clarity. Wording only.

**F34. "Dates kept" is Yes for several relationships, but no start or end date appears among the attributes.** REL001 to REL007 say "Dates kept: Yes". DRQ014 and DRQ016 depend on "a start and an end date". 5.7 lists Programme and Suspended On for REL005, and Scheme and Certificate Number for REL006. The reader has to infer that the dates are implicit. Say so once in 5.4 or 5.7. Classification: clarity. Wording only.

---

## 3. Design observations (questions, not findings)

These are questions about the design as stated. They are not corrections.

1. Allergens and nutrition values sit under Product, while label items, claims and channels sit under Product Markets. Is it intended that a product can carry a US allergen entry or a US nutrition value without being listed for sale in the US? DRQ007 prevents this for pack items; nothing prevents it for allergens.
2. Are a product's allergen entries typed in, or generated from the formulation? DRQ008 says they are "worked out from everything in its formulation", and ATR035 says one attribute is "never typed in", but SBJ005 describes "one of these for each allergen a product declares".
3. The comparison link (REL004) joins two products. A product can make more than one comparative claim, in more than one market. How is a given claim joined to its comparator? ATR009 "Difference" says nothing about which nutrient it is the difference in.
4. The kind (Logical or Local) and the Variant/Logical Product relationship record the same fact two ways, and SCA018 says "the design does not enforce" agreement. Why hold both?
5. Legal Name and Net Quantity (SBJ022) overlap with the label items NAME and NETQUANTITY (SBJ007). Which is the source for a pack, and what happens when they differ?
6. The formulation version on each line is a text field (ATR003) while SBJ003 is a concept. Is the line meant to point at the version?
7. Shelf-life storage condition is free text (ATR054) but the "answer" in DRQ013 is "under each storage condition". How would a user ask for all products with the same storage condition?
8. Images are tied "by its trade item number" (REQ043), but Product Images sits under Product, not under the identifier. Is a picture for a given identifier recorded, and does it matter?
9. The UK is one market and Northern Ireland is not held. Given REQ040 states the law differs, what is a UK business to do for a Northern Ireland-only pack?
10. SCA020 treats the US structure/function claim and the EU/UK health claim as equivalent. Is that a legal equivalence or a modelling convenience, and who in the business agrees to it?
11. Is "Ingredient" the right name for a role that includes packaging (F10)?
12. Universal allergen "Wheat" is a child of the gluten group, and US allergen "Wheat (US)" maps to the child while EU maps to the group. If an ingredient contains rye, what does the US declaration hold?

---

## 4. What works

Do not disturb these.

- **1.3 "What the business can answer"**: six concrete questions in the language of the business. Fix the two that are not supported (F04, F05) and keep the form.
- **2.3 Out of scope**, with "Owned by another model" against each row. It is the clearest scope statement in the document.
- **2.5 Assumptions**, for their candour (the Northern Ireland entry, the EU-as-one-market entry, and the "does not check against a register" entries). These are the entries a business owner most needs. Make them easier to find (F07, F09).
- **Section 4's "Mistakes it must prevent" and "How the design prevents them"**. They state the point of the model in the reader's terms.
- **5 "How to read this section"**: five short definitions, in plain words. Keep it.
- **5.4 "How it reads"**: each relationship written as two sentences, one each way. This is the best readable form of the model.
- **5.6 universal and market allergen lists**, with a universal food above each market's entry, are explained well. REQ047 shows why.
- **Anchors and cross-references**: requirement, role, relationship and data-requirement links work consistently. I found no broken in-document reference.
- **Counts that I noticed agree** between 1.3, 5.2 and the tables (roles 14, relationships 9, requirements 46, data requirements 29, sources 56). The allergen counts (nine, fourteen, fourteen) match the lists.

---

## 5. Coverage

I read all of the document, in order, once through before working through the checks.

- Title and opening paragraph: read.
- Version table: read.
- "In brief": read.
- Table of Contents: read.
- 1 Introduction: read.
- 1.1 About M&A Operating System: read.
- 1.2 About the MAOS Practical Data Modelling Approach: read (including the Five-Step Process, Steps 1 to 5).
- 1.3 Summary of Findings: read (summary paragraphs, six questions, count table).
- 2 Scope: read.
- 2.1 The business: read.
- 2.2 In scope: read.
- 2.3 Out of scope: read.
- 2.4 Shared with other models: read.
- 2.5 Assumptions: read.
- 2.6 Open questions: read.
- 3 Business Requirements: read (all 46 rows).
- 4 Data Requirements: read (all 29 rows).
- 5 Data Model, opening ("How to read this section", "The model" and the quoted description): read.
- 5.1 Diagrams: read.
- 5.1.1 Domains Data Model: read.
- 5.1.2 Roles Data Model: read.
- 5.1.3 Concept Models by Domain: read (Products, Documents, Legal Entities).
- 5.2 Subject Domains: read.
- 5.3 Canonical Roles: read.
- 5.4 Role–Verb–Role Relationships: read.
- 5.5 Concepts: read.
- 5.6 Lookups and Values: read (all lists, from Kinds of document to Units of measure).
- 5.7 Attributes: read (concept tables and the link tables REL001 to REL008).
- 6 Outstanding Decisions: read.
- Appendix A — Sources: read (SRC001 to SRC064 as listed).
