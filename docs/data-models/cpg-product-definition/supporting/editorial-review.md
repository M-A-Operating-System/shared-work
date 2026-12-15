# Editorial review: CPG - Product Definition Data Model Design Document (Lite edition, 15 December 2026)

Reviewer input: the rendered document only, read once top to bottom and then re-read against the questions. Nothing was changed.

## Severity summary

| Severity | Count |
|---|---|
| Blocking | 0 |
| Should-fix | 10 |
| Minor | 7 |
| Total findings | 17 |

Blocking means the document should not be issued until the finding is resolved. None of the findings reaches that bar. Findings 2 and 4 are factual (the document disagrees with itself) and are the ones to take knowingly rather than by default. Design questions are kept apart in the section "Design observations" and are not counted above.

Sections read: 1 (1.1 to 1.4), 2 (2.1 to 2.6), 3, 4 (4.1, 4.2), 5 (5.1 with 5.1.1 and 5.1.2, then 5.2 to 5.7) and Appendix A. The front matter, document details and table of contents were read too.

---

## 1. The reading

This is a serious, carefully built document, and most of it is readable by the people it names. The tables that define things (sections 4.1, 5.3, 5.5, 5.6 and 5.7) use a steady pattern of "there is one of these for each ... / you can rely on it to say ... / it is not ...". That pattern works. A quality manager or regulatory lead can read an attribute row such as "Is Supplier Declared" or a list value such as "Polyols over a tenth (EU)" and say whether it is true of their business. The requirements in section 3 are mostly short and concrete. The worked example in 1.4 is the best page in the document. It took one business question all the way to the stored facts, and after it I understood the design better than after the whole of 1.3.

The reader is lost mainly by density and by repetition, not by jargon. Section 1.3 is the front door and carries too much. Five long paragraphs come before the first list of questions. They introduce the Logical/Local kind, the two tests for a different product, five claim kinds with different names in different markets, six open or limiting assumptions cited by code, and a limits list that reads as a cross-reference index (for example "(SCA017, SCA023, SCA024 and SCA026)"). An executive reader gets the shape of the design from the first paragraph and the questions list, then starts skimming. I skimmed the rest of 1.3, most of 2.5, the cells of the long requirements in section 3, and the middle of the allergen list in 5.6. In 2.5 the single cell for SCA005 runs to about two hundred words. In 5.5 the Product Allergens And Substances definition runs to about a quarter of a page in one cell.

The document is largely consistent, and its counts reconcile. The concept, role, list and requirement counts in 1.3 match 5.2, and the edges in the 5.1.1 diagram match the nine rows of 5.4. The places where it contradicts itself are small and specific (findings 2 and 4). The bigger readability cost is the habit of re-stating the same caveat in every place it touches. The "different product when recipes differ between markets (the design's reading, open: SCQ006)" caveat appears about ten times. The two-test rule for a different product is restated in at least six places. By the fifth repeat a reader stops believing a new point is being made. A reader who meets the same hedge again and again also starts to wonder how much of the design rests on it, and the document never says. It does say that the answer to SCQ006 changes what has to be held (2.6), but not how much of the model depends on it.

Two terminology traps will stop a business reader who is reading carefully. The first is the claim kinds. The document says there are five, the same five are named three or four different ways, and the United States "health claim" is the document's fourth kind, not its third (finding 1). The second is the word "separate" in the role definitions, which means two different things (finding 3). The ID-heavy style (every cross-reference is a link plus a code) is fine on screen, and the counts and links held up on this reading, but it makes the printed document hard to follow.

---

## 2. Findings

Classes: factual (the document contradicts itself), clarity, language, structure, substance. "Cost" says what acting on the finding would take, as advice only.

### Should-fix

**1. The five claim kinds are named inconsistently, and the US names are crossed over. (language and clarity)**
- Where: 1.3; REQ048; TRM017; LKP006 (Kinds of claim); ATR048; SCA020.
- Quoted text: 1.3 says "Of the five kinds of claim, the European Union and the United Kingdom call the third a health claim and the fourth a claim of lower disease risk; the United States uses other names". REQ048 says "In law a claim is one of three kinds". TRM017 says "about what it contains, a comparison, a relationship to health, a lower risk of disease, or the absence of a substance". LKP006 names them "Nutrition content claim / Comparative claim / Health claim / Reduction of disease risk claim / Absence claim", and says the US calls the third "a structure/function claim" and the fourth "a health claim". ATR048 says "a content claim, a comparison, a health claim, a reduction of disease risk claim or an absence claim".
- What is wrong: the same kind is "a claim of lower disease risk", "a lower risk of disease", "reduction of disease risk" and "reduce the risk" (REQ050), and the first is "nutrition claim", "nutrition content claim", "content claim" and "what it contains". "Health claim" means the third kind in EU/UK and the fourth in the US. A reader who sees "health claim" in 1.4, DRQ033 or SCA019 cannot tell which is meant without reading 5.6. "One of three kinds" in REQ048 and "five kinds" elsewhere is explained inside REQ048, but a reader who only reads 1.3 and 5.6 never sees the explanation.
- What a reader takes away: that the US and EU use the same words for different things, and that the design might confuse them. They conclude the claim logic is unreliable, when it is in fact careful.
- Suggested wording: pick one name per kind and use it everywhere (for example "content claim, comparison claim, health-relationship claim, disease-risk claim, absence claim"), and give the market names once, in a small table in 5.6, rather than in running prose in 1.3, SCA020 and 5.6. Where the document means the US "health claim", say "US health claim (the design's disease-risk claim)".
- Cost: wording only for the prose; a list value rename in LKP006 and ATR048 would be a definition to rewrite (step 8).

**2. Worked-out facts are described as "never typed in" but marked Required, or as typed in. (factual)**
- Where: 5.7 introduction; ATR035; ATR004; ATR009.
- Quoted text: the 5.7 introduction says "A fact that is worked out is not typed in; where it cannot be worked out for an entry, it is left blank." ATR035 (Is From Ingredient) ends "It is worked out and never typed in." and is marked Required "Yes". ATR004 (Declaration Order) says "It is worked out from the quantities used where they are weights, and stated by the organisation where they are not."
- What is wrong: a fact that is never typed in and can be left blank cannot also be one that must always be given. ATR004 says the organisation does state it in some cases, which contradicts "is not typed in".
- What a reader takes away: either the Required column is unreliable, or the rule in the introduction is. A reader who is checking whether the allergen entry can be saved without the flag cannot tell.
- Suggested wording: in the introduction, "A fact that is worked out is filled in by the system; it is blank until it can be worked out, and the Required column does not apply to it." In ATR004, say "worked out where the quantities are weights; otherwise entered by the organisation".
- Cost: a definition to rewrite (step 8). If the model itself marks ATR035 as required, the model and the render disagree, and issuing the document unresolved is a decision to take knowingly.

**3. "Separate from" is used for two different relationships between roles. (clarity)**
- Where: 5.3 introduction; ROL001, ROL002, ROL003, ROL004, ROL007, ROL008, ROL011 to ROL014.
- Quoted text: "Where a definition says a role is separate from another, the two are different parts, and the same thing does not always play both." ROL001: "It is separate from an Ingredient, which is defined by where a product goes and not by what goes into it." The same introduction says "a Made Product that is also an Ingredient".
- What is wrong: for Made Product and Ingredient, "separate" means "different idea, but one product can play both". For Variant and Logical Product, or Certification Holder and Certifying Body, "separate" is closer to "cannot be the same thing". "Does not always play both" does not settle which is meant.
- What a reader takes away: that the roles overlap in a way they cannot predict. They will either assume a Variant can also be a Logical Product or assume that nothing can play two roles.
- Suggested wording: replace "separate from" with "not the same as" in each definition, and in the introduction state the one real overlap: "The same product can be both a Made Product and an Ingredient. The other roles are not combined."
- Cost: wording only.

**4. Section 3 describes its requirements as obligations that can be checked against a source, and Appendix A says every requirement rests on a source; neither is true of several rows. (factual and substance)**
- Where: section 3 introduction; REQ001, REQ002, REQ005, REQ008, REQ011, REQ027; REQ058; Appendix A introduction.
- Quoted text: section 3 says "Most of these are obligations the business is subject to and can be checked against the source beside them. Two are not". REQ005 says "The same ingredient goes into many products, and a product may be sold as it is and also used inside another." REQ027 says "An ingredient may be bought from several authorised suppliers". Appendix A says "Every requirement rests on at least one of these." REQ058 says "The sources give the identity rules and do not state this market rule."
- What is wrong: REQ001, REQ002, REQ005, REQ008, REQ011 and REQ027 are definitions or descriptions of how the business works, not obligations, and cannot be "checked against" the source beside them. REQ058 is the exception the document admits to in section 3, but Appendix A then says the opposite without qualification, and REQ058 lists two sources in its own row.
- What a reader takes away: they cannot tell which requirements they would be accountable for in an audit and which are modelling premises. The regulatory lead, owner of REQ058, may sign for a row that cites sources that do not support it.
- Suggested wording: in section 3, "Most of these are obligations. Some describe how the business works and are given so the design can be read against them. Two rest on a decision or a reading and not on a source: REQ053 and REQ058." In Appendix A, "Every requirement except REQ058 rests on at least one of these."
- Cost: wording only. If the reading of the requirements is to be split into obligations and premises, that is a requirement to restate (step 3).

**5. The same caveats and rules are restated so often that they stop carrying information. (substance)**
- Where: 1.3 (twice), 1.4, REQ009, REQ058, TRM009, SBJ003, SBJ012, ATR063, SCA010, SCA022, SCA025, SCQ006 for the market caveat; 1.3, 1.4, REQ009, TRM003, DRQ006, ATR063, ATR100 and ATR101 for the two tests.
- Quoted text: "(the design's reading, open: SCQ006)" appears in TRM009, SBJ003, SBJ012 and ATR063, and again as "(the design's own reading, open point SCQ006)" in 1.3. The two-test rule appears in full in 1.3, REQ009, DRQ006, and ATR063.
- What is wrong: each repeat is accurate, and none adds anything. The effect is to make the document longer and to hide the places where the caveat changes the design (SBJ003, SCQ006 itself).
- What a reader takes away: the design is riskier than it is, or they stop reading the caveat.
- Suggested wording: state the rule once where it belongs (REQ009 for the two tests, SCQ006 for the market question) and elsewhere use a bare cross-reference, such as "see SCQ006". Keep the full statement in ATR063, since an attribute definition has to stand alone.
- Cost: wording only, in about twelve cells.

**6. Several table cells are too long to read as a cell. (structure and clarity)**
- Where: SCA005 (2.5), SCA018, SCA024, REQ054, REQ060, SBJ005 (5.5).
- Quoted text: SCA005 begins "What changes over time is kept with dates: formulations, specifications, supplier authorisations, certifications, shelf lives, identifiers, allergen and substance entries, nutrition values, markets, channels, origins and pictures." and continues for another seven sentences in the same cell. SBJ005 runs nine sentences.
- What is wrong: a cell carrying five or six separate rules cannot be agreed or corrected a rule at a time. The accountable owner has to accept or reject the whole cell.
- What a reader takes away: they skim, then agree without having read, which defeats the purpose of the document.
- Suggested wording: split SCA005 into numbered rules (what is dated; how market periods work; what is not tracked). Move the worked-out behaviour in SBJ005 into 5.7 where ATR035 already holds it.
- Cost: wording only for SCA005. SBJ005 is a definition to rewrite (step 8).

**7. Section 1.3 is overloaded, and uses terms before they are defined. (clarity and structure)**
- Where: 1.3, paragraphs 3 and 4; the "limits" list.
- Quoted text: "Product is used by every industry, so the facts only a consumer goods product has sit in its consumer goods definition, which says whether a product is the grouping (Logical) or a variant that can be sold (Local)." The labelling limit reads "(SCA017, SCA023, SCA024 and SCA026)".
- What is wrong: the summary introduces a design mechanism (the consumer goods definition) and two kind names in the middle of a paragraph on what a product is. "Local" in particular reads as "local to a market", which it is not. The limits list sends the reader to four assumption codes for one limit.
- What a reader takes away: the summary is a compressed second copy of the design, not a summary. The business reader leaves 1.3 not knowing whether they are expected to know what a "Local" product is.
- Suggested wording: move the mechanism (consumer goods definition, Logical/Local) to 5.5 and TRM008, where it already is. Keep in 1.3 only "each size and pack is its own product, grouped under a logical product that is never sold". Where a limit cites assumptions, give the plain limit and put the codes in brackets only once.
- Cost: wording only. The name "Local" itself would be a definition rewrite (step 8), and is worth a design question (see D2).

**8. The text does not say how a comparison claim finds its comparator. (clarity; the document may be silent where the model is right)**
- Where: SBJ008 (Product Claims); REL004 (Product Claim Comparators); ATR009; ATR107.
- Quoted text: SBJ008: "the product a claim compares with is named through the comparison relationship." REL004: "A claiming product is compared with comparators."
- What is wrong: REL004 joins two products, not a claim and a product. A product that makes two comparison claims (for example one in each market, or two nutrients) has no stated way to say which comparator belongs to which claim. The SBJ008 sentence suggests there is such a link.
- What a reader takes away: that a claim carries its own comparator, when the model as drawn links the claiming product to the comparator. Either the document is silent about how the claim is tied to the pair, or the model has a gap (D3).
- Suggested wording: if the claim is tied through the product pair only, say so in SBJ008 and in the 1.4 table row: "the comparison is recorded between the two products and the claim records only the basis in words".
- Cost: wording only if the model is as intended; a structural question (steps 5 to 8) if it is not.

**9. The "Rule the design keeps" column is mostly about what people do, and the heading does not say so. (clarity)**
- Where: 4.2 introduction and the final two columns; DRQ001, DRQ008, DRQ014, DRQ016, DRQ023, DRQ026, DRQ027, DRQ029, DRQ034.
- Quoted text: DRQ001: "Kept by people: A product cannot be listed as an ingredient of itself, directly or through other products: the arrangement between a product and what it is made from is not allowed to loop back on itself." DRQ008: "Kept by people: ... The design lists the allergens each of its ingredients carries, so an allergen that the declaration leaves off can be seen."
- What is wrong: the 4.2 introduction does define "Kept by people". But the column heading "Rule the design keeps" and the sentence "not allowed to loop back" read as the design preventing the breach. About a dozen of the rules are people-kept, and one (DRQ008) describes something the data would allow a person to notice, with no one named to do it and no report named to show it. The summary in 1.3 does not mention how much depends on people.
- What a reader takes away: that a self-containing product, an overlapping market period or a lapsed supplier is prevented by the design. In fact the design relies on a person remembering.
- Suggested wording: rename the column "How it is guarded" and begin each people-kept entry "Not enforced by the design; the data steward (or named owner) keeps this". For DRQ008 say who compares the declaration with the ingredients' entries.
- Cost: wording only for the heading. Naming an owner for each people-kept rule is a requirement to restate (step 3).

**10. The link from the original product to the new product it becomes is held outside the document's model, and the document points to it three times without saying where it lives. (completeness as read)**
- Where: 1.4 ("What the design then holds", Product row); SBJ012; SCO011; SCA021.
- Quoted text: 1.4: "the original's successor is recorded on DDA's general record for the item (SCO011)". SBJ012: "a different product that results is a product of its own, named through the Successor field on DDA's general record for the item (SCO011) and not here." SCA021: "A product that is replaced by two products cannot be recorded with a single successor".
- What is wrong: the document's central question is "Why was a change to a product treated as a different product?" The answer is held by SBJ012 against the original, but the document gives no way, inside the model, to reach the new product from the identity change. The reader is sent to an outside record that is described three different ways ("general record", "Master record", "Master data (general)"). SCA021 shows the limit bites in a realistic case.
- What a reader takes away: that the design records why a product changed but may not record what it changed into. The model may be right and the document silent, or the dependency on DDA may be a real gap.
- Suggested wording: add one sentence to SBJ012 and 1.4 saying what a user does to find the new product ("open the original in DDA and read its Successor field"), and use one name for the DDA record throughout.
- Cost: wording only, unless the answer is that the model should link the two (D6).

### Minor

**11. Requirement categories do not match the requirements in them. (structure)**
- Where: section 3, Category column; the owner table.
- Quoted text: REQ039 (markets and trade channels) and REQ043 (pictures) are both category "Identity". REQ026 (date mark) and REQ046 (storage conditions on the pack) are category "Shelf life", owned by the regulatory lead.
- What is wrong: markets, channels and pictures are not about what makes a product the same product. Date marks and storage statements are label matters.
- What a reader takes away: the "Of which" counts in the owner table (for example "Identity 4") say less than they appear to.
- Cost: wording or a regrouping of the Category value; no artefact change to the model.

**12. Terminology drifts between sections. (language and coherence)**
- Where: 1.3 table ("Areas of the business covered (domains)"); 5 introduction ("A domain is an area"); 5.1.2 title ("Concept Models by Domain"); SCO004, SCA013 ("held here as a company only", "a Legal Entity playing a role"); 1.4 and SBJ012 ("DDA's general record") against SCO011 ("the Master record"); heading case ("5.1.1 Roles Data Model", "5.6 Lists of Values" against "1.4 A worked example", "2.2 In scope").
- What is wrong: area, domain; company, organisation, business, legal entity; general record, Master record, Master data. Each pair is explained somewhere, but a reader who has not read the explanation meets two words for one thing.
- Suggested wording: use "area" in text and show "domain" only once, in 5.2, as DDA's name; use "organisation" everywhere except the DDA concept name; use one name for the DDA general record.
- Cost: wording only.

**13. Two sentences describe how the document was produced and checked, not what the design is. (substance; process leaking in)**
- Where: front matter ("How to read this document"); Appendix A, rows SRC026, SRC045, SRC021.
- Quoted text: "This is the lite edition; the full edition adds the evidence checks on the sources and the conformance of the design to DDA's standards." SRC026: "It is a consultancy's summary of the standard, not the standard itself." SRC045: "It summarises the guidelines and is not the guidelines themselves."
- What is wrong: the first sentence tells a reader what was and was not done to the document, which is method, not design. The source notes are a quality judgement on the evidence, which sits oddly beside a statement that evidence checks are not part of this edition.
- What a reader takes away: that the sources have been graded, and that the lite document is a lesser version.
- Cost: wording only (remove or move the sentence). The source commentary is a judgement for step 3 to keep or drop.

**14. In Appendix A the single "Why it is included" reason does not fit every requirement the source supports. (clarity)**
- Where: SRC001, SRC015, SRC019.
- Quoted text: SRC001 "The external rule for when a change makes a different product rather than a new version of the same one." supports REQ033 (a certification is held for a period and can be revoked), REQ043 (pictures) and REQ011 (identifiers). SRC019 "A supplier's guide, used only to show that a supplier's statement about what it supplied is a document the organisation holds and can point to." supports REQ007 (what is inside a made ingredient must be known).
- What is wrong: a reader following REQ033 to SRC001 finds an explanation about product identity. The rationale for SRC019 is weak for the requirement it supports, and the document says so ("used only to").
- Suggested wording: give the reason per source and requirement, or state which requirements each reason applies to.
- Cost: wording only.

**15. Abbreviations and roles used but not explained. (language)**
- Where: Appendix A (BRCGS, SQF, SALSA, IFSQN, Codex); 5.6 ("E number"); section 3 owner table and 2.6 ("Commercial lead", "Technical lead", "Procurement lead", "Quality manager", "Data steward", "Regulatory lead").
- What is wrong: the front matter defines FDA, GS1, GTIN, QUID, DDA and CPG, but not these. QUID is defined and then appears only as a list code. The six owner roles are called "a role in the business and not a person" but the roles are never described.
- What a reader takes away: they cannot tell whether "Technical lead" is a role they have, so they cannot tell whether a requirement is theirs.
- Suggested wording: one line per owner role in section 3, saying what each is accountable for.
- Cost: wording only.

**16. The 5.1.2 diagram earns little of its space. (substance)**
- Where: 5.1.2.
- What is wrong: it shows one hub (Product) with fourteen leaves and one branch (Product Markets with three). The "Belongs under" column in 5.5 says the same thing. The one useful fact, that label items, claims and channels hang from the market and not the product, is easy to miss in the picture.
- Suggested wording: keep it and add a one-line caption ("Label items, claims and channels belong to a product's listing in a market, not to the product directly"), or drop it.
- Cost: wording only.

**17. Small language points. (language)**
- LKP015: "PNG | A picture file used for sharing." and JPEG "A compressed picture file used for sharing." do not tell the two apart.
- LKP018 introduction: "Only an allergen can be only possibly present" (two "only"s).
- SCA028 and ATR117: "typed in full", "typed as the market's full name" (modelling vocabulary; say "entered as the market's full name").
- LKP013: "Large department-organised stores offering wide product categories under one roof".
- Cost: wording only.

---

## 3. Design observations (questions about the model, not defects in the document)

These are not counted in the severity table and nothing here should be read as a defect.

- **D1. Market is held three ways.** Product Markets uses a country list or a region list (ATR079, ATR080). Allergen and substance entries carry the market as a prefix inside the list value (US-, EU-, GB-). Nutrition values carry it as free text, "typed as the market's full name ... and is not checked against the product's markets" (ATR117). Is that deliberate, and does the third approach undermine the statement in 1.3 that the design "holds a market as a value in its lists, so it extends to any other country or wider region without a change of structure"?
- **D2. The Logical/Local kind repeats what the structure already says.** SCA018 says the kind and the Logical Product and Variant roles "are expected to agree; the design does not enforce it". Why hold both? What happens to a stand-alone product (no kind) when its first variant is added: does it become a Local variant and get a new logical parent? The document does not say. The name "Local" reads as a place.
- **D3. Comparators are attached to the product pair, not to the claim.** See finding 8. A product with two comparison claims has no way to say which comparator belongs to which.
- **D4. SCQ006 carries a lot of weight.** If the answer to "recipes that differ between markets are different products" is yes, the product count multiplies for every market where a recipe differs (2.6 says so). Is the regulatory lead the right person to answer a question that also decides how many identifiers, formulations and logical groupings the business keeps? The design says it "assumes the answer is yes" and the sources do not support it. Should the commercial lead or data steward also answer?
- **D5. Tolerance is text.** The first test for a different product is "moves a declared nutrition value by more than the market's tolerance allows", but ATR040 (Tolerance) is held as Text. So the design cannot show the test. Is that intended, because the people decide and the design records the decision (ATR100)?
- **D6. The link from an identity change to the new product is outside the model** (finding 10). Should Product Identity Changes hold a reference to the resulting product, given that a replacement by two products cannot be recorded in the Successor field (SCA021)?
- **D7. Many integrity rules rest on people** (finding 9): composition cycles, overlapping market periods, one picture per side per period, lapsed authorisations and certifications. Which of these could be built in, and which depend on a person by necessity?
- **D8. Packaging is an Ingredient.** REQ029 says "Every ingredient must be assessed for how likely it is to be tampered with", and REQ028 covers "every ingredient and every packaging item". With packaging inside the Ingredient role, does the fraud-assessment rule apply to every packaging item? The document uses the two phrases differently from one requirement to the next.
- **D9. The name says CPG; the content is food and beverage.** "Product CPG Definition" and "Kinds of consumer goods product" are general names, but allergens, date marks, nutrition and label items are food rules. Product itself holds one attribute, Name (ATR017). Is a second consumer goods vertical expected to reuse the CPG definition, or should it carry food in its name?
- **D10. "Today only" for DRQ002 against dated composition.** DRQ002 ("Which products contain this ingredient, by any route?") is "Today only", but Product Composition keeps dates (5.4, Dates kept: Yes) and DRQ001 is "As at any date". Is the narrower need deliberate?
- **D11. Comparing a product's allergens with its ingredients' depends on both being entered for the same markets.** SBJ005 says an omitted allergen "can be found by comparing" the entries. Ingredient entries are held for "each market whose list its allergens ... come from". If an ingredient has only US entries and the product is listed in the UK, the comparison needs the universal allergen link, which the document does not say is used for that purpose.

---

## 4. What works

- The definition pattern in 5.5 ("There is one of these for each ... You can rely on it to say ... It is not ...") is clear and consistent. Leave it alone.
- The worked example in 1.4 is the strongest teaching device in the document. Keep it, and keep it near the front.
- The "limits" list in 1.3, and the Assumption/Limit/Design rule labelling in 2.5, tell the reader plainly what the design does not do. The candour about REQ058 and SCQ006 is a strength (see finding 5 for how often it is repeated, not whether it should be said).
- The counts in 1.3 agree with 5.2, 5.5 and 5.6, and the nine edges in the 5.1.1 diagram agree with the nine rows of 5.4.
- The list values in 5.6 give the exact wording a market requires for each substance. That is the most directly usable content for the person completing a label.
- The requirements table gives an owner for every requirement and links each to its data requirement and sources. The one-page structure of 4.2 (what must be kept, what must be answered, when, what goes wrong) reads well.
- The document does not mention a review, and does not carry review status, approval or gate language, apart from the two process-flavoured sentences in finding 13.

---

## Disposition (added by the author after the reading; not part of the reading)

This is the fifteenth independent reading and the last. It was made of the document at SHA-256 `7e199635c51b…`, which is the document as delivered. Fourteen earlier readings, the 15 December 2026 rounds 2 to 14, are not kept in the repository beyond the eighth (`previous-document/editorial-review-2026-12-15-reading8.md`); the factual and clarity findings of each were fixed in the package before the next.

The reading found no blocking finding. Its ten should-fix findings are recorded here as accepted or open and are not fixed, because a change to the document would make this reading no longer of the document delivered.

| Finding | Disposition |
|---|---|
| 1 Names of the five claim kinds | Accepted. The value names follow the law of each market and are glossed in 5.6; a renaming is a decision for the business. |
| 2 Worked-out facts and Required | Accepted. The meaning is stated in the opening of 5.7; ATR004 and ATR009 are partly worked out and partly stated. |
| 3 "Separate from" in role definitions | Accepted; a wording preference. |
| 4 Requirements checkable against a source | Accepted. Section 3 names REQ053 and REQ058 as the exceptions, and REQ058 says so in its own row. |
| 5 Repetition of caveats and definitions | Accepted. The repeats come from each record's own definition; a covering note could carry them once. |
| 6 Long table cells | Accepted. Layout of the rendering. |
| 7 Section 1.3 overloaded | Accepted for this edition. |
| 8 How a comparison claim finds its comparator | Open. The comparator is a relationship between a claiming product and a comparator (5.4); the sentence is to be added at the next edit. |
| 9 Rule column mostly kept by people | Accepted. Each rule is marked Built in or Kept by people. |
| 10 Where the successor of a changed product is held | Accepted. It is DDA's general record for the item (SCO011), outside this design. |

Open for the business: whether the regulatory lead confirms the market rule (SCQ006); the names of the claim kinds; the role definitions for the owners; and whether the approval and edition notes belong in a covering note.
