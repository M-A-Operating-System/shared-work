# Editorial review: CPG - Product Definition Data Model Design Document (Lite edition, 15 December 2026)

Scope of this reading: the whole rendered document, in order, from the cover and Document details through 1 Introduction (1.1 to 1.4), 2 Scope (2.1 to 2.6), 3 Business Requirements, 4 Data Requirements (4.1, 4.2), 5 Data Model (5.1 with 5.1.1 and 5.1.2, 5.2 to 5.7) and Appendix A. Nothing else was opened. Nothing was changed.

Cost tags used in the findings, as the method asks: **wording only** (no artefact change), **definition** (rewrite a definition, step 8), **requirement** (restate a requirement, step 3), **structure** (a structural question, steps 5 to 8).

---

## 1. The reading

The document is, in the main, a careful and unusually honest piece of work, and it is readable by the people it names. The front matter is short, the identifier key on the cover is enough to decode the REQ/DRQ/SBJ codes, and the counts in 1.3 reconcile with the body: 56 requirements (the per-owner table sums to 56 and the category splits agree with the rows), 30 data requirements, 69 sources, 14 roles, 9 relationships, 21 concepts of which 4 are existing, and 19 lists of which 4 are existing (two of them receive 3 + 6 = 9 added values, two are reused unchanged). The worked example in 1.4 is the best thing in the document: it takes one business question and walks it through requirement, data requirement and concept, and a reader who stops there understands what the design is for. The "You can rely on it ... It is not ..." form of the concept definitions in 5.5 is also good. A business owner can tell what each concept is for and what it is not. The two diagrams repay their space and agree with the tables (all nine edges in 5.1.1 are the nine relationships; every arrow in 5.1.2 matches a "Belongs under" cell).

Where it loses the reader is in three places. First, the document is not yet a final design in the sense the brief intends. It carries the marks of a change package and of an engagement: "This design creates seventeen concepts ... in DDA", a column headed "In DDA: New" in three sections, "DDA already holds this list, created without values. This design adds these six values", a proposed description for a model, a cover paragraph saying the owners "ha[ve] not yet confirmed" the requirements, a whole section (2.6) that asks the reader to confirm things, and a sentence about what the "full edition" adds. A client reading this learns the state of an approval and the state of a DDA load, not only the design. Second, the allergens and substances concept, which the design leans on for its most distinctive claims (one place for allergens and for the other substances a market wants flagged, and "the statement a pack must carry follows from them"), is where the document is least consistent with itself. Assumption SCA024 says the design holds "the declared amount and how it was arrived at" for substances such as polyols and caffeine; the attribute table for that concept has no amount, and the nutrient list that could carry one does not contain those substances. The statement a market requires is said to be "held with the value in the list" but is prose in a Meaning cell, and for the three added-sugars values the list says there is none. The contained / may-be-present status, which is an allergen idea grounded in REQ045, is applied to substances with no requirement behind it and no explanation of what it does to a statement. The question list in 1.3 promises that the design answers "which statements must the pack carry because of them" while SCA023 and SCA024 say the design does not evaluate or work out any of this. Third, the summary in 1.3 describes the design more narrowly and more strongly than the body does: it omits about a third of what the design holds (nutrition values, certifications, fraud assessments, origins, pictures, identifiers, alternatives), it promises answers the body disclaims, and it states one limit (ingredient shelf life does not limit the product's) that appears nowhere in the body.

I stumbled, stopped and re-read, in this order: the third and fourth paragraphs of 1.3 (long, with "(proposed, see SCQ006)" pointing at a rule the reader has not yet met); SCA024 (three ideas in one cell); the 5.5 definition of Product Allergens And Substances (about 230 words, six ideas, and a switch from "a product declares" to "an ingredient has its own entries"); REL007 ("A labelled product names as responsible responsible businesses"); the Logical product definitions (the same document says a logical product "holds nothing of its own beyond its name and identifiers" and, 400 lines later, that it "holds what its variants share"); and the 5.6 allergens list, where I believed that every substance carries "the statement the market requires" and then met "No statement of its own". I skimmed Section 3's source column (rows of long URLs, the same BSI link repeated eight times), the 5.6 sales-channel and picture-file lists, and the sixteen substance rows for the United Kingdom, which repeat the European Union rows word for word with no note saying so. At the end I still did not know where an amount of caffeine or plant sterol is held, whether a "may contain" sweetener triggers a statement, who enforces the no-loop rule in DRQ001, and whether the fourth reader-facing promise in 1.3 is a capability or a hope.

The document can be read by the named owners (regulatory lead, quality manager, commercial lead, technical lead, procurement lead, data steward) for their own requirements and for the concept definitions. A data owner without a modeller would manage Sections 1, 2, 4.1 and the 5.5 definitions; Section 5.7 is dense but plain. The weakest reader experience is the mixed vocabulary (domain / area, Nation / Country, five different pairs of date attribute names) and the number of places where a reader meets design status rather than design. None of the defects is hidden; most are cheap to fix. But the allergens and substances concept needs a decision, not only wording, before this goes to a client.

---

## 2. Findings

### Blocking

**F01. Amounts for flagged substances are said to be held, and are not.**
Severity: blocking. Class: factual (contradiction between assumptions and the attribute tables). Cost: structure (add an amount to the substance concept or to the nutrient list) or wording only (narrow SCA024).
Location: 2.5 SCA024: "The design holds the judgement as an entry for the substance on each product and ingredient, and the declared amount and how it was arrived at, and does not work any of them out." Against 5.7, Product Allergens And Substances (SBJ005): attributes are Type, Is From Ingredient, Is Supplier Declared, Presence, Explanation, Applies From, Applies Until. No amount, no basis. 5.6 Nutrients (LKP003) holds energy, fat, saturates, carbohydrate, sugars, protein, salt, trans fat, cholesterol, sodium, fibre, added sugars, vitamin D, calcium, iron, potassium. Not polyols, caffeine, plant sterols, liquorice. Also 5.6 EU-CAFFEINE: "with the caffeine in mg per 100 ml"; EU-PLANTSTEROL: "gives the amount in its list of ingredients"; EU-POLYOLS: "more than 10% polyols"; REQ060 "a statement, an amount and warnings where plant sterols or stanols are put in".
What is wrong: the document tells the reader the amount and its basis are held for each substance, and then gives no place to hold them for any substance except added sugars (which is a nutrient). Three of the eight flagged substances need an amount to decide whether a statement applies or to print it.
What a reader takes away: that the design records how much caffeine, polyol or sterol a product holds and how that was established. It does not. A regulatory lead who relies on SCA024 will look for the field and not find it. A reader who notices will doubt the rest of the concept.
Suggested wording if the design stays as it is: "The design holds the judgement as an entry for the substance on each product and ingredient. It does not hold the amount, except for added sugars, which is a nutrition value, and does not work out whether a substance reaches the level that needs a statement."

### Should-fix

**F02. "The statement is held once with the value in the list" is not true for every substance, and is prose not a field.**
Severity: should-fix. Class: factual. Cost: definition (and, if a field is wanted, structure).
Location: 5.6 intro to Allergens and other substances by market: "A substance that is not an allergen carries in its definition the statement the market requires because it is present." DRQ034 rule: "The statement is held once with the value in the list of substances, not typed for each product." SBJ005: "which statement the market requires because of it, which is held with the value in the list." Against EU-ADDEDSUGARS and GB-ADDEDSUGARS: "No statement of its own. It decides the 'with sugar(s) and sweetener(s)' statement and whether a pack may claim to have no added sugars." and US-ADDEDSUGARS: "shown on their own line of the nutrition label".
What is wrong: three of the substance values hold no statement, which contradicts "carries in its definition the statement". The statement for the sweetener value depends on whether an added-sugars entry also exists, so it cannot be "held once with the value" in the sense that a given value yields a given statement. In every case the "statement" is the text of a Meaning cell, not an attribute, so the design cannot return "the statement this pack must carry" as a fact; a person has to read it.
What a reader takes away: a mechanism (statement follows from entry) that the structure does not provide.
Suggested wording: say plainly in the list intro that the statement is the wording in the value's meaning, that added sugars carry none and only decide other statements, and that the person who completes the label reads it from there.

**F03. "Contained / may be present" is carried over to substances with no requirement and no stated effect.**
Severity: should-fix. Class: substance / clarity. Cost: requirement (REQ045 covers allergens only) or wording only.
Location: DRQ034: "...for each product and ingredient in each market, and whether it is contained or only may be present"; LKP018: "The allergen or substance is not an ingredient but could be present through cross-contact that cannot be avoided"; ATR093 Presence is Required for every entry. REQ045 is about allergens. REQ059 to REQ061 apply "where it holds a sweetener", "where it holds aspartame".
What is wrong: nothing says what a "may contain" caffeine, sweetener, aspartame or added-sugars entry means, or whether it triggers the statement (REQ061: "a food that holds aspartame must carry the statement"). "May contain no added sugars" would have a consequence for a no-added-sugars claim that the document does not discuss.
What a reader takes away: that "which statements must the pack carry because of them" is answerable from this concept without knowing which status counts.
Suggested wording: state that only a "Contains" entry brings a statement, or that "May contain" applies to allergens only.

**F04. A logical product both holds nothing and holds what its variants share.**
Severity: should-fix. Class: factual (contradiction). Cost: definition.
Location: 4.1 TRM007: "It holds nothing of its own beyond its name and identifiers"; 5.3 ROL004 repeats it; 5.6 Kinds of consumer goods product, Logical: "It holds what its variants share and is never made, bought or sold." Also SBJ022 gives a logical product a Product CPG Definition (the Logical/Local kind, and optionally Legal Name and Net Quantity), which is "something of its own".
What is wrong: three statements about what a logical product holds, two of which exclude the third.
What a reader takes away: an uncertainty about whether common facts (legal name, net quantity, shelf life) sit on the grouping or the variants.
Suggested wording: "A logical product holds only its name, its identifiers and its kind. What the variants share is held on each variant."

**F05. The summary promises answers the body says the design does not give.**
Severity: should-fix. Class: factual (front to back). Cost: wording only.
Location: 1.3 question list: "Which allergens and other flagged substances does each ingredient of this product carry, does the declaration in each market include them, and which statements must the pack carry because of them?" and 1.3 paragraph 4: "the statement a pack must carry follows from them". Against SCA023: "It does not evaluate the rules or judge whether what a pack prints is correct." SCA024: "...and does not work any of them out." SCA017: "the design does not evaluate it."
What is wrong: the design records what the regulatory lead decides and lists what ingredients carry. It does not derive the statement. The summary reads as though it does.
What a reader takes away: a derivation that would, in practice, have to be done by a person.
Suggested wording: "...and, from the entries the regulatory lead records, which statements the market requires for them."

**F06. The summary describes less than the design holds, and states a limit the body never states.**
Severity: should-fix. Class: factual (front to back). Cost: wording only (1.3) plus one added assumption if the limit is real.
Location: 1.3 opening paragraphs. The summary and the "What the business can answer" list never mention nutrition values (and their basis and tolerance), certifications, fraud assessments, country of origin, pictures, identifiers, or ingredient alternatives (SCI010, SCI014, SCI015, SCI017; REQ011, REQ021, REQ029, REQ033, REQ043). The limits paragraph says: "It holds a shelf life for each ingredient but does not use it to limit the product's, which stays a judgement for the quality manager." No assumption in 2.5 says this, and REQ025 says the finished product's shelf life "cannot exceed that of its shortest-lived ingredient". Other limits in the body are absent from 1.3: SCA017 and SCA026 (no evaluation of claims or misleading wording), SCA021 (one successor only), SCA023 and SCA024 (no evaluation of label requirements or added sugars).
What a reader takes away: a narrower design than is on the page, and a limit they cannot check.
Suggested wording: add one sentence naming the remaining things the design holds; add an assumption in 2.5 for the shelf-life limit (or delete it from 1.3).

**F07. Large parts of the document describe a change to DDA rather than the design.**
Severity: should-fix. Class: structure / substance (reads as record of changes). Cost: wording only for most, structure for the "In DDA" columns.
Location: 1.3: "This design creates seventeen concepts, fourteen roles, nine relationships and fifteen lists of values in DDA, gathers the relationships into the existing CPG - Product Definition model, adds nine values to two existing lists, and reuses three existing domains, four existing concepts and two existing lists of values unchanged." 2.4: "This design adds to Documents a list of kinds of document, a concept for what a document declares and two relationships ... Products is held in DDA as an area but has no concepts yet, and this design adds them." 5 intro: "DDA already holds a model for this field ... with nothing yet in it ... The description proposed for it reads:". 5.2 Products row: "The domain has no concepts in DDA yet, so this design adds them." 5.4, 5.5, 5.6: a column "In DDA" whose value is "New" for 9 relationships, 17 concepts and 15 lists. 5.6 Identifier types: "Adds three identifier types ..."; Units of measure: "DDA already holds this list, created without values. This design adds these six values."; "Values this design contributes to the existing list".
What is wrong: these describe the load into DDA. "New" is relative to the state of DDA on a date, and will read as wrong the day after the load. The same facts are available as present-tense design facts ("Units of measure has six values").
What a reader takes away: a status report. The brief says this is a current design.
Suggested wording: "The design has seventeen concepts, fourteen roles, nine relationships and fifteen lists of values of its own, and reuses three domains, four concepts and four lists of values already in DDA." Replace the "In DDA" column by the DDA link where one exists and "Defined here" otherwise.

**F08. Approval and edition status inside the design.**
Severity: should-fix. Class: structure / substance. Cost: wording only; the question of whether 2.6 stays is for the document owner.
Location: Cover "In brief": "the owner named beside each requirement is proposed, and has not yet confirmed it ... This lite edition leaves out the checks of the sources and the conformance of the design to DDA's standards; the full edition, which adds them, is available on request." 2.5 SCA004: "The owners named in section 3 are proposals until they are confirmed (see 2.6)." 2.6 in full ("What we need you to confirm", SCQ002 to SCQ006); SCQ002: "DDA's own review decides the change, and this is the business's agreement that it should be proposed." Section 3 intro: "the owner named beside each is asked to confirm that it applies."
What is wrong: an approval gate and an edition note sit inside the document. The sentence about checks that were not done names method steps. It also tells the reader that the "traces to the requirement and source" claim on the cover has not been verified in this edition. Whether a client-send version should carry an engagement request is a decision for the owner, but as a "current design" these passages are status, not design.
What a reader takes away: that the document is a draft awaiting sign-off and that checking was left out.
Suggested wording: move the confirmation request to the covering note; keep the open items that change the design (SCQ004, SCQ005, SCQ006) as "Open points in the design", and keep SCA004 only if the owners stay proposed.

**F09. A design rule rests on an unconfirmed reading and is stated as settled in the definitions.**
Severity: should-fix. Class: clarity / substance. Cost: requirement (REQ058 is not a business requirement) and definitions.
Location: 3 intro: "REQ058 is the design's own reading." REQ058: "...whether or not the two tests in REQ009 are met, because the list of ingredients each pack declares then differs ... This is the design's own reading of the identity rules." 2.6 SCQ006: "It multiplies the products held for every market where the recipe differs." SCA025. Against 5.5 SBJ003: "A recipe that differs from one market to another is not held as a version that applies in one market: each is a different product, with its own formulation." SBJ012, ATR063 and TRM009 state the rule without qualification; 1.3 says "(proposed, see SCQ006)".
What is wrong: the heaviest consequence in the design (every market-specific recipe is a separate product) is stated as fact in four definitions and as an open question in two. REQ058's justification also does not cover the case it names: a difference in quantities alone does not change the list of ingredients a pack declares, other than possibly its order.
What a reader takes away: either that the rule is decided or that the model will change when SCQ006 is answered; the document does not say which parts change.
Suggested wording: in 2.6, say what the design does if the answer is no (for example, the market-specific recipe is held as a formulation version with a market). Restate REQ058's reason as "because the declared ingredients or their order then differ".

**F10. The Product Allergens And Substances definition is overloaded, changes actor, and overclaims against its own optional fields.**
Severity: should-fix. Class: clarity. Cost: definition.
Location: 5.5 SBJ005, about 230 words, in one cell. It says "that a product declares in a market" and later "An ingredient has its own entries, one for each market list it is used under." It says "Allergens are the first kind." It says "The business enters them. The design then lists, for any product, what its ingredients carry". It says "You can rely on it to say ... how each came to be associated with the product". Against ATR094 Explanation, Required "No"; ATR035 Is From Ingredient, Required "Yes", "It is worked out and never typed in."
What is wrong: (a) an ingredient does not "declare"; (b) "the business enters them" and "never typed in" read as contradictory until the reader works out that one is the entry and one is a derived flag; (c) a stored, derived, required fact is described as not typed in, with no statement of what computes it (SCA003: "It does not keep the calculation"); (d) "rely on it to say how" is untrue where the reason is optional; DRQ029 asks "Why does this product carry this allergen or substance?"; (e) the ingredient entries are one per market list, so wheat flour has three entries (Wheat (US), Cereals containing gluten (EU), Cereals containing gluten (GB)) which the business types separately, and the definition does not say so.
What a reader takes away: that the concept is simpler and more automatic than it is.
Suggested wording: split into three short sentences: what an entry is; what is entered by people and what is derived; what is held for ingredients.

**F11. The market is held three different ways and 1.3 describes only one.**
Severity: should-fix. Class: coherence / clarity. Cost: wording for the explanation; structure if aligned.
Location: 1.3: "the items on its pack, the claims it makes and the sales channels it uses belong to that listing." But 5.5 SBJ005 Product Allergens And Substances belongs under Product and takes its market from a prefix on the list value (ATR034: "The value says which market's list it belongs to"); 5.7 SBJ006 Product Nutrition Values has Market as free Text, optional (ATR117); label items, claims and channels belong under Product Markets, which takes a country or a wider region from lists.
What is wrong: three mechanisms, none explained together. The guard in DRQ007 ("Every pack item belongs to a market the product is sold in") has no counterpart for allergen or nutrition entries, so an allergen entry for a market the product is not listed in is possible.
What a reader takes away: that all market-specific facts hang from the product's market listing. Allergens and nutrition do not.
Suggested wording: one paragraph at the head of 5.5 saying which concepts hang from a market listing and which carry the market as a value, and why.

**F12. Scope does not mention flagged substances.**
Severity: should-fix. Class: completeness. Cost: wording only.
Location: 2.2 SCI004 "What must be declared on pack — ingredients, allergens, nutrition, origin, date marks and claims"; SCI011 "for each the allergens a product must name". Nothing in 2.2 covers the substances and statements (REQ059 to REQ061, DRQ034, TRM025, 18 of the 55 values in the allergens-and-substances list). 2.3 does not exclude them either.
What a reader takes away: that statements triggered by sweeteners, aspartame, polyols, liquorice, caffeine, plant sterols and protective gas are not part of the design; the body says they are.
Suggested wording: add SCI018: "What a pack must say because of what is in the food, such as a sweetener, aspartame, caffeine or added sugars".

**F13. The no-loop rule in DRQ001 is not found in the structure.**
Severity: should-fix. Class: clarity. Cost: wording or structure.
Location: 4.2 intro: "Some of the rules in the column headed Rule the design keeps are built into the structure ... The rest ... are rules that the people who keep the data uphold." DRQ001 rule: "A product cannot be listed as an ingredient of itself, directly or through other products: the arrangement between a product and what it is made from is not allowed to loop back on itself." 5.4 REL001 Product Composition: "Many to many", "Dates kept: Yes". Nothing in 5.x states the prohibition.
What a reader takes away: that the design prevents a loop. They cannot tell whether it does or people must.
Suggested wording: mark each rule in 4.2 as "built in" or "kept by people", or say in 5.4 how REL001 forbids a loop.

### Minor

**F14. The United Kingdom is described as keeping the same regulation and as having rules of its own.**
Severity: minor. Class: factual. Cost: wording only.
Location: REQ054: "The United Kingdom keeps the same regulation in its own law." REQ040: "Great Britain applies rules of its own and Northern Ireland applies the European Union regulation." SCA014: "Northern Ireland applies Regulation (EU) No 1169/2011 and Great Britain its own rules." Reader takes away: is UK law the same as the EU's or not?
Suggested wording: "Great Britain keeps the substance of the same regulation in retained law, and Northern Ireland applies it directly."

**F15. "Ingredient" is defined by a possibility and identified by a record.**
Severity: minor. Class: factual. Cost: wording.
Location: ROL002 and TRM004: "A product is an Ingredient while it goes into another product, or may go into one." 1.3 and SCA018: "Whether a product is an ingredient is identified from the formulations it appears in." An ingredient that "may go into one" and has an authorised supplier (REL005) appears in no formulation. Reader takes away: two tests for the same role.

**F16. The universal-allergens list is said to be used by every value of the allergens-and-substances list.**
Severity: minor. Class: factual. Cost: wording.
Location: 5.6 Universal allergens, Used for: "allergens and other substances by market (each names one of these)". The 18 substance values (US 2, EU 8, GB 8) name no universal allergen. DRQ031 gets it right ("Each market allergen names one food").

**F17. Mixed vocabulary and awkward constructions.**
Severity: minor. Class: language / coherence. Cost: wording only.
Locations and suggestions:
- 5.4 REL007: "A labelled product names as responsible responsible businesses." Suggested: "A labelled product names the businesses that are responsible for it."
- 5.3 ROL013: "its pack names another party as answerable for it. The pack names who is answerable for it." The second sentence repeats the first.
- "Area" and "domain" are used interchangeably (5.1.2 "Concept Models by Domain", 1.3 "(domains)", 5.2 "An area is what DDA calls a domain"). Choose one in the headings.
- ATR080 "Nation" against ATR092 "Country" and ATR056 "Country".
- Date attributes use six naming patterns (and the cover and 5.4 speak of "dates kept"): Start Date/Expiry Date, Effective From, Applies From/Until, Sold From/Until, Current From, Made On. They also differ in how they end (a stated last day or nothing).
- 5.2 lists the areas in order DOM001, DOM003, DOM002; 5.5 Documents concepts SBJ016, SBJ017 then Legal Entities SBJ013 to SBJ015.
- 5.7 headings read "Product Composition (relationship) (REL001)".
- "Master record" and "Successor field" (SCO011, SCA021, 1.4) are used as though known; SCO011 defines them only inside an out-of-scope row.
- ATR004 "Declaration Order" and ATR005 "May Be Listed Last": the second is a judgement the reader cannot tell from the first.

**F18. Abbreviations used before or without definition.**
Severity: minor. Class: language. Cost: wording only.
Location: FDA (first in REQ050: "must be authorised by FDA"), GS1 (5.6 Sides of a product picture, "as set by GS1"), QUID and GTIN (codes in 5.6). The cover defines only DDA and CPG. A business reader will know FDA, may not know GS1 or QUID.

**F19. Source descriptions that claim more than the source is.**
Severity: minor. Class: factual / substance. Cost: wording only.
Location: Appendix A SRC045: "The international rule for when an allergen is stated as possibly present", for an FAO newsroom story. SRC019 (a vendor blog on batch tracking) backs REQ007 and REQ031. SRC021 is a forum thread. SRC010 and SRC029 are an industry blog and a university extension note. The appendix is candid about SRC021 and SRC026, which is to its credit; SRC045 is not described as candidly. Against the cover claim that every part "traces back ... to the source that evidences it".

**F20. Scope assigns ownership to models that may not exist.**
Severity: minor. Class: clarity. Cost: wording only.
Location: 2.3 column "Owned by another model" for SCO007 (Commercial model), SCO008 (Digital marketing model), SCO011 (Master data (general)), SCO012 (Universal core data model). SCA006 says "Whether the others exist is not known." 2.3 intro mentions only that CPG Manufacturing is proposed. A reader of the table assumes four existing owners.

**F21. Two unit mechanisms.**
Severity: minor. Class: clarity. Cost: wording.
Location: 5.6 Units of measure: "used wherever a quantity of food, an ingredient, packaging or product is recorded, so that kilograms are never mixed up with litres." Six values: KG, G, L, ML, EA, PCT. But ATR108 Value Unit is free text ("kilojoules, kilocalories, grams, milligrams or micrograms"); ATR032 Limit "stated with its unit"; ATR040 Tolerance is text. Milligrams and kilojoules are not on the list.

**F22. Two requirements that do not read as requirements.**
Severity: minor. Class: structure. Cost: requirement.
Location: REQ032: "...and of any loss of a site's certification. The loss of a site's certification is out of scope (SCO014)." REQ053: "Whether customers are expected to notice a change is the business's own decision" (3 intro calls it so, yet it is cited to two GS1 sources). A requirement that says part of itself is not met asks the procurement lead to confirm something the design does not do.

**F23. A requirement about revocation has no matching field.**
Severity: minor. Class: completeness. Cost: structure.
Location: REQ033 "can be revoked" and ROL011 "The certification can be revoked", against REL006 attributes (Scheme, Certificate Number, dates). Authorisations have "Suspended On"; certifications have no revocation marker. DRQ016's rule handles lapse by end date only.

**F24. The worked example does not show the allergens-and-substances story it is closest to.**
Severity: minor. Class: substance. Cost: wording only.
Location: 1.4. The biscuit story is about sugar, yet the table row for Product Allergens And Substances shows only gluten and wheat. It does not show an added sugars entry (US), the ingredient-level entries, or Is From Ingredient, which are the new ideas in that concept.

**F25. Sixteen substance rows repeat verbatim.**
Severity: minor. Class: substance. Cost: wording only.
Location: 5.6, rows EU-SWEETENER to EU-PROTECTIVEGAS and GB-SWEETENER to GB-PROTECTIVEGAS, identical apart from "European Union" and "United Kingdom". No note says the United Kingdom list mirrors the Union's, so the reader checks sixteen rows to find that out. A one-sentence note would let a reader skip them.

**F26. Some "It is not ..." clauses are filler.**
Severity: minor. Class: substance. Cost: wording only.
Location: 5.5, for example SBJ020 "It is not a named customer, and it is not a price" (already SCA009 and SCO007), SBJ021 "it is not a document that gives evidence, which is a document", SBJ019 "it is not the way the product is sold there, which is the sales channel". The pattern is good where it separates two things a reader might confuse (SBJ004, SBJ010). Where it does not, it makes each cell longer.

**F27. A batch number is a label item while batches are out of scope.**
Severity: minor. Class: clarity. Cost: wording only.
Location: 5.6 Label items, BATCH ("The batch or lot the food was made in."), against SCO003 and SBJ001 ("It is not a batch"). The row explains it ("kept because the business shows it on pack"), but 2.3 does not say that the number as printed text is in scope.

**F28. "You can rely on it" overclaims against optional fields.**
Severity: minor. Class: factual. Cost: wording only.
Location: 5.5 SBJ002 "You can rely on it to say which identifiers belong to which product and who issued each", against ATR025 Scope, "Who issued the identifier ...", Required "No". (See F10 for the same pattern in SBJ005.)

---

## 3. Design observations (questions, not defects)

These are about the model. The document states each design clearly; they are recorded so they are not confused with defects.

1. **Allergen entries and market listing.** Should a Product Allergens And Substances entry belong to a Product Markets listing, like label items and claims, so that an allergen cannot be held for a market where the product is not sold? As designed, the market comes from the list value and nothing ties it to the listing (see F11).
2. **Ingredient allergens per market list.** The design has a universal list so that "the same food is recognised in every market", yet an ingredient carries one entry per market list. Wheat flour in three markets is three entries typed three times (and three more per extra market). Would one entry per universal food, with the markets it applies to derived from the lists, be simpler and less likely to disagree with itself?
3. **Status of substances.** Is "contained / may be present" meaningful for a sweetener, caffeine or an added sugar? If not, is the substance a separate concept from an allergen, with only a yes/no entry and an amount? (See F01 and F03.) Held together, the concept has the generality of allergens and the data needs of nutrients.
4. **No-added-sugars claim and the allergen-style guard.** REQ045 says a "may be present" statement is "not used for an allergen that is also declared as contained or claimed as absent". The model guards contained versus may-contain on one product and market (DRQ029) but has nothing that connects a "free of" claim (ABSENCE, SCA017) to the entries. Is that left to the regulatory lead on purpose?
5. **Document declarations and ingredients.** A document may declare properties of several ingredients (REL008 is many to many), but the declarations (Property, Value, Verified) hang from the document, not the ingredient. When one certificate covers two ingredients, which ingredient does a property belong to? Also, there is no link from Is Supplier Declared on an allergen entry to the declaration it rests on, though 1.3 says the design "records who declared it and whether it was checked".
6. **Comparison difference on the relationship.** ATR009 Difference sits on the link between a claiming product and a comparator, "as a percentage", with no nutrient. A product that claims less sugar and less salt than the same comparator has one link and one difference. Should it hang from the claim?
7. **Identity change and the resulting product.** A Product Identity Change is recorded against the original and carries no link to the product that results, which is only found through the Successor field outside the design (SCO011), and not at all where one product is replaced by two (SCA021). A recipe that differs between markets (REQ058) is described as a "change" with a "Made On" date though nothing has changed. Is the market-divergence case a change at all?
8. **Two ways of dating a formulation.** A formulation version has Effective From, and each composition line has relationship dates. Which governs where they disagree?
9. **Variants differ on one dimension.** REL002 holds one Difference Type and one Difference Value per variant. A pack that differs in size and in pack count (a 6 x 200 g against a 4 x 150 g) has two differences. Is that a gap?
10. **Derived facts stored.** Is From Ingredient (ATR035) and Difference (ATR009) are "worked out and never typed in" yet appear as required or optional stored attributes. Is the design storing a derived value, or describing a view? SCA003 says the design does not keep the calculation.
11. **Added sugars twice.** Added sugars is a substance (is it present) and a nutrient (how much). The document explains this in TRM016 and handles it consistently, but it makes two entries for one fact for the United States, and nothing keeps them consistent.
12. **Great Britain and Northern Ireland as one market.** The document records that the law differs (SCA014) and asks the regulatory lead (SCQ005). The value prefix GB for "the United Kingdom, Northern Ireland included" will mislead anyone who reads GB as Great Britain. Is a separate value worth its cost?

---

## 4. What works

- The worked example in 1.4 and the pairing of every concept with "what you can rely on it for / what it is not". Do not disturb either.
- The counts in 1.3 and the owner table in Section 3 reconcile with the rows. The identifier note on the cover (gaps are normal) pre-empts the obvious worry about missing IDs (SCI008, SCO009, SCQ001, SCA011, DRQ020 to DRQ022, DRQ028).
- The two diagrams agree with the tables edge for edge. 5.1.1 shows nine relationships; 5.1.2 matches the "Belongs under" column.
- The limits paragraph in 1.3 is direct, and SCA018 openly says that agreement between Logical/Local and the variant relationship "is not enforced". The Appendix says plainly when a source is a consultancy's summary or a forum.
- The Universal allergens list, with groups and "Part of" parents, is a clear answer to REQ047 (celery in one market is the same food in another), and the lists of allergens by market carry thresholds and exclusions (sesame since 1 January 2023, coconut, 10 mg/kg sulphites) in plain words.
- The 4.2 "When" column and its introductory paragraph state clearly whether an answer is needed for a past date. The "exactly one of region and country" rule on Product Markets and on Responsible Businesses is stated beside the two facts.

---

## 5. Count by severity

| Severity | Count | Findings |
|---|---|---|
| Blocking | 1 | F01 |
| Should-fix | 12 | F02 to F13 |
| Minor | 15 | F14 to F28 |
| **Total** | **28** | |

By primary class: factual 10 (F01, F02, F04, F05, F06, F14, F15, F16, F19, F28); clarity 8 (F03, F10, F11, F13, F17 in part, F20, F21, F27); structure/substance 8 (F07, F08, F09, F12, F22, F23, F24, F25, F26 overlap); language 2 (F17, F18). Classes overlap in places; the severity table is the count that matters. A factual finding means the document contradicts itself or its own tables; F01, F02, F04, F05 and F06 should be decided knowingly before a client send, not by default.
