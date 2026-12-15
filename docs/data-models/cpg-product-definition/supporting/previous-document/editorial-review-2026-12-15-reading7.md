# Editorial review: CPG - Product Definition, Data Model Design Document (Lite)

Reviewed as a reader, from the first line to the last, in order, before any checklist. The document was not edited. Nothing here comes from outside the document.

## 1. The reading

This is a long, mostly well-made reference document with a readable front half and a reference-manual back half. Up to the end of section 2 a business reader can follow it. The "In brief" box, the six-part method table in 1.2, the list of questions the design answers in 1.3 and the in-scope and out-of-scope tables are the best parts. They say what the design is for, what it leaves out and who owns what it leaves out. The worked example in 1.4 is the right device. The accountable owners it names (regulatory lead, quality manager, procurement lead, technical lead, commercial lead, data steward) could each read their own rows in sections 3 and 5.7 and say "yes" or "no". The three people least well served are the commercial lead and the data steward, who own few requirements, and anyone asked to decide the one question the document is really about, whether this is recorded in DDA (SCQ002). That question appears last in a table in 2.6 and is never put plainly up front.

From section 4 on it becomes a reference manual. Section 5 is correct in kind but not meant to be read. The 37-row allergen list, the repeated "Applies From / Applies Until" rows in 5.7 and the sources appendix are all skimmable, and I skimmed them. The "Held in the design as" column in 4.1 is a modeller's cross-reference and I skipped it as a reader. I had to stop and re-read at four places. The first was the opening definition of Product (REQ001), which excludes the logical product it then includes. The second was "Master record" in 1.4, which is explained only in an out-of-scope row two sections later. The third was the "Health claim" and "Reduction of disease risk claim" names, which flip meaning between the EU/UK and the US. The fourth was the column "Rule the design keeps", which the introduction then says is partly not kept by the design at all. I had to look up GS1, FDA, GTIN, "part-made good", "cross-contact" and what "Local" means in "Logical or Local".

Three things I believed early were contradicted later. I believed a product is something sold or bought, until the logical product and the part-made good turned out to be neither. I believed every shelf life carries a date mark, until the document said the United States needs one only for infant formula and that ingredients also have shelf lives. I believed a recipe that differs between markets makes two products, as a settled rule, until the summary and the last row of 2.6 showed it is the design's own unconfirmed reading, with a large consequence ("It multiplies the products held for every market where the recipe differs"). That consequence is mentioned nowhere else.

At the end I still did not know the following. I did not know whose business this describes, because it reads as a generic reference model but asks named roles to confirm. I did not know whether DDA is a system, a review body or a company, or who runs it. I did not know which assumptions in 2.5 are open to challenge and which are rules. I did not know which of the "rules the design keeps" the design actually enforces. I did not know how the 14 roles map to the 21 concepts, since 5.1.1 and 5.1.2 are not joined. I did not know what happens to the model if the regulatory lead answers "no" to SCQ006. The problem is not carelessness. The same three or four ideas are restated six to ten times each in slightly different words (the Logical/Local kind, the different-product tests, REQ058), and the places where the restatements drift are the places the reader trips. The counts I happened to cross-check in 1.3 agree with the tables. That is not a structural check and should not be read as one.

## 2. Findings

Severity scale: **blocking** means issuing the document as it stands would put a wrong statement in front of an accountable owner. **should-fix** means a reader will misunderstand or be unable to act. **minor** means friction or polish. Effort uses the instruction's four levels.

---

### F01 — Every shelf life must state a date mark, but several legitimate cases carry none

- **Where:** 3 (REQ025, REQ026, REQ054); 5.5 SBJ009; 5.7 Product Shelf Lives ATR055; 5.6 Label items (Date mark); 1.4.
- **Quoted text:**
  - REQ026: "A product carries a date mark — use-by where the food could soon become unsafe, best-before where it only loses quality — and the business labelling it decides which."
  - REQ054: "...and requires a date mark only for infant formula."
  - REQ025: "A shelf life is held for ingredients and part-made goods as well as for finished products".
  - SBJ009: "There is one of these for each storage condition under which a product, ingredient or part-made good has a stated shelf life. You can rely on it for how long the item lasts under that storage, which date mark it carries..."
  - ATR055 "Date Mark Type": "Which kind of date mark the product carries: use-by or best-before." Required: **Yes**.
  - 1.4: "In the United States the date mark is not required."
- **What is wrong:** REQ026 says a product carries a date mark, full stop. REQ054, the label-items list and the worked example say the United States mostly does not require one. REQ025 and SBJ009 hold shelf lives for ingredients and part-made goods, which carry no consumer date mark. ATR055 is mandatory. So the model cannot record a US shelf life or an ingredient shelf life without inventing a date mark.
- **What a reader takes away:** The quality manager, who confirms REQ025, and the regulatory lead, who confirms REQ026 and REQ054, are each asked to agree to statements that cannot all hold. A careful reader concludes that either the US biscuit in 1.4 has a date mark it was said not to need, or the field will be filled with something untrue.
- **Suggested wording:** REQ026: "Where a market requires a date mark, the product carries one, use-by where the food could soon become unsafe and best-before where it only loses quality, and the business labelling it decides which." ATR055: Required "No"; "Left blank where the item carries no date mark, such as an ingredient or a product sold where none is required."
- **Classification:** factual
- **Severity:** blocking
- **Effort:** a requirement to restate (step 3), then one attribute flag and its definition (step 8).

### F02 — The most consequential rule is presented as settled in the model and as open in the summary

- **Where:** 1.3 (fourth paragraph); 2.5 SCA010, SCA022, SCA025; 2.6 SCQ006; 4.1 TRM009; 5.5 SBJ003; 5.7 ATR063.
- **Quoted text:**
  - 1.3: "a recipe whose ingredients or quantities differ between two markets (proposed, see SCQ006)".
  - SBJ003: "A recipe that differs from one market to another is not held as a version that applies in one market: each is a different product, with its own formulation."
  - TRM009: "...a recipe whose ingredients or quantities differ between markets... makes one."
  - SCQ006: "...It multiplies the products held for every market where the recipe differs."
- **What is wrong:** The rule is "the design's own reading" (section 3 intro). It is flagged as proposed only in a parenthesis in 1.3, in SCA025 and in the last row of 2.6. Everywhere else it is stated as fact. Its cost (a separate product, identifier and formulation for each market variant) appears only in SCQ006. Nothing in the model, such as a market on a formulation version, could carry the answer "no", and the document does not say what would change.
- **What a reader takes away:** From 4.1, 5.5 and 5.7 the reader takes it that this is how the business works. From 1.3 they take it that it is a minor open point. Only a reader who reaches 2.6 learns that it changes how many products the business holds. The regulatory lead is asked a yes/no question, but only one of the two answers is designed for.
- **Suggested wording:** Give it a sentence in 1.3: "One rule is this design's own reading and is not yet confirmed: that a recipe differing between two markets makes two products, which multiplies the products held. If the regulatory lead says no, the way formulations are held in 5.5 will need to change (SCQ006)." Where the model states it as fact, add "(proposed, SCQ006)".
- **Classification:** structure
- **Severity:** should-fix. Issuing this knowingly is a decision someone should take, not a default.
- **Effort:** wording only for the flag. A structural question (step 5–8) for what the model does on a "no".

### F03 — "Product" is defined as something sold or bought, then widened to things that are neither

- **Where:** 3 REQ001; 4.1 TRM001; 5.5 SBJ001; 1.3.
- **Quoted text:**
  - REQ001: "A product is something the organisation sells, something it buys in order to make another product, or both. A logical product only groups other products, and is neither."
  - TRM001: "Anything the organisation sells, or buys in order to make something it sells. It also covers a part-made good the organisation makes and uses itself, and a logical product that groups variants."
  - SBJ001: "one of these for each product the business sells, for each ingredient or packaging item it buys to make one, and for each logical product..."
- **What is wrong:** The opening clause of each definition is contradicted by its own tail. A logical product is by definition neither sold nor bought, and a part-made good made and used in house is neither. TRM001 is "Defined by REQ001", yet REQ001 does not mention part-made goods. SBJ001 leaves part-made goods out of its count of what a Product is.
- **What a reader takes away:** The reader cannot tell whether an in-house intermediate, such as a dough or a sauce, is a Product record. REQ025, SBJ009 and TRM001 say it is. SBJ001 and REQ001 do not.
- **Suggested wording:** "A product is anything the organisation sells, buys to make something else, or makes itself to use in something else. A logical product is a grouping of variants and is none of these."
- **Classification:** factual
- **Severity:** should-fix
- **Effort:** a requirement to restate (step 3), then the term and concept definitions (step 8).

### F04 — Authorisation is described as belonging to "a health claim", but the design holds it for more, and the US names are reversed

- **Where:** 1.3 (limits paragraph); 2.5 SCA019; 4.2 DRQ033; 5.6 Kinds of claim; 5.7 ATR099.
- **Quoted text:**
  - 1.3: "It holds the authorisation a health claim relies on and does not check it against a register."
  - DRQ033: "For a health claim, the authorisation it relies on and the statements that must accompany it".
  - Reduction of disease risk claim (5.6): "It rests on its own authorisation and must say that the disease has several risk factors. The United States calls this a health claim."
  - Health claim (5.6): "In the United States it is not authorised in advance and FDA is notified of it. The United States calls this a structure/function claim."
  - ATR099: "The authorisation the claim relies on where one is needed: its entry on the register of authorised claims, the regulation under which FDA authorises it, or the notice given to FDA."
  - REQ050: "In the United States a claim that a food may reduce the risk of a disease must be authorised by FDA."
- **What is wrong:** DRQ033, SCA019 and the summary limit authorisation to health claims. SBJ008, ATR099 and the claim-kinds list say it also applies to reduction of disease risk claims, and REQ050 says the US ones need FDA authorisation. The same words, "health claim", mean the EU/UK relationship-to-health claim in the document's list and mean the FDA-authorised claim in US usage. A US regulatory reader will read "health claim must be authorised" as the US meaning, which is the other kind in this design.
- **What a reader takes away:** The reader concludes either that risk-reduction claims need no authorisation, or that the document has the US names back to front. The reader will not trust the list.
- **Suggested wording:** DRQ033: "For a health claim or a claim of reduced disease risk, the authorisation it relies on...". Add to 5.6 a three-column key: this document's name, EU/UK name, US name.
- **Classification:** factual
- **Severity:** should-fix
- **Effort:** a requirement to restate (step 3) for DRQ033 and the summary. Wording for the key.

### F05 — The five kinds of claim have too many names

- **Where:** 1.3; 3 REQ048, REQ051; 4.1 TRM017; 5.6 Kinds of claim; 5.7 ATR048; 2.2 SCI013.
- **Quoted text:**
  - 1.3: "a nutrition claim, a comparison, a health claim, a claim of lower disease risk or a claim that a substance is absent".
  - REQ051: "A claim of reduced disease risk".
  - TRM017: "about what it contains, a comparison, a relationship to health, a lower risk of disease, or the absence of a substance".
  - SCI013: "nutrition content, comparison, health, reduction of disease risk and absence of a substance".
  - ATR048: "a content claim, a comparison, a health claim, a reduction of disease risk claim or an absence claim".
  - 5.6 list: "Nutrition content claim / Comparative claim / Health claim / Reduction of disease risk claim / Absence claim".
- **What is wrong:** One kind has up to four names ("lower disease risk", "reduced disease risk", "lower risk of disease", "reduction of disease risk claim"). Another has three ("nutrition claim", "content claim", "nutrition content claim"). The wording drifts exactly where F04's naming hazard sits.
- **What a reader takes away:** The reader cannot be sure that "a claim of lower disease risk" in 1.3 and "reduced disease risk" in REQ051 are the same list value.
- **Suggested wording:** Use the five list names, exactly, everywhere: nutrition content claim, comparative claim, health claim, reduction of disease risk claim, absence claim.
- **Classification:** language
- **Severity:** should-fix
- **Effort:** wording only, no artefact changes (the artefact wording is in several definitions, so "a definition to rewrite (step 8)" in practice).

### F06 — Gluten and tree nuts are said to be "declared by the food", but the model holds only the group

- **Where:** 3 REQ013; 5.6 Universal allergens, Allergens by market; 5.7 ATR034; 1.4.
- **Quoted text:**
  - REQ013: "An allergen is declared by the food it comes from, including when it arrives inside another ingredient."
  - GB-GLUTEN: "United Kingdom. Declared by the cereal: wheat, including spelt and khorasan, rye, barley and oats."
  - Tree nuts (universal): "Group. The nuts that grow on trees. Markets differ on which nuts count, so each market's own entry says which."
  - Universal allergens intro: "You can rely on it to say that the food in one market's allergen list is the same food as in another's."
  - 1.4: "In the United Kingdom, Cereals containing gluten (GB), which covers the oats and the wheat; in the United States, Wheat (US)."
- **What is wrong:** ATR034 takes one value from "Allergens by market". For the UK and EU that value is the whole gluten group. The text says it is "declared by the cereal", but nothing structured records which cereal. That can go only in the plain-text Explanation (ATR094). Tree nuts is called a "Group", but unlike the cereals group it has no members listed, so "the same food" can be answered only at group level. The US/EU nut lists differ (coconut, macadamia).
- **What a reader takes away:** The reader believes a UK entry says "wheat" or "oats". It says "cereals containing gluten". In the 1.4 example the US entry is food-level and the UK entry is group-level, so the same biscuit is more precisely declared in the US than the UK. That is the opposite of what a regulator would expect.
- **Suggested wording:** GB-GLUTEN: "United Kingdom. Declared as the group of cereals containing gluten; which cereal is given in the explanation." Add one sentence to the Universal allergens intro: "For the cereals and tree nuts it can say only that two entries are the same group."
- **Classification:** factual (meaning text against structure)
- **Severity:** should-fix
- **Effort:** a definition to rewrite (step 8). The group-granularity question is in D06.

### F07 — The description of Product Identity Changes promises facts its attributes do not hold

- **Where:** 5.5 SBJ012; 5.7 Product Identity Changes (ATR062, 063, 064, 100, 101); 1.4.
- **Quoted text:**
  - SBJ012: "You can rely on it to say whether the change made a different product or only a new formulation version of the same one, which of the two tests it met where the change was to a recipe, or whether the recipes differ between markets, and why."
  - "A change is recorded against the product as it was before the change."
  - Attributes: Made On; Made New Product (yes/no); Reason (long text); Altered Declared Information (yes/no); Customers Expected To Notice (yes/no).
- **What is wrong:** There is no attribute for "the recipes differ between markets", for a change of net content, size, pack count or a certification mark (REQ052), or for which product resulted. Those facts live only in the free-text Reason. "Made New Product" is a yes/no that does not point at the new product.
- **What a reader takes away:** The reader believes the design can list, for example, every change that created a new product because recipes differ by market. It cannot, except by reading free text. DRQ006 asks "did this change make a different product", which is met, but the reader will also ask "which one", and the document is silent apart from one pointer in 1.4 to an out-of-scope field (F08).
- **Suggested wording:** "...which of the two tests it met where the change was to a recipe, and the reason, in words, which also says where the difference was between markets or in net content, size, pack count or certification mark."
- **Classification:** factual
- **Severity:** should-fix
- **Effort:** a definition to rewrite (step 8). Whether to hold the resulting product is D08.

### F08 — "Master record" is used before it is explained, and is not in the model

- **Where:** 1.4 (last table row, Product); 2.3 SCO011; 2.5 SCA021.
- **Quoted text:**
  - 1.4: "the original's successor is recorded on its Master record (SCO011)."
  - SCO011: "It is held on DDA's general record for any item, the Master record, as a Successor field, which must be given when a record has been merged into another or replaced by one."
  - SCA021: "...the Successor field on the Master record takes one product."
- **What is wrong:** The worked example is the place the reader learns what happens when a product changes identity. It relies on a Master record that is described nowhere in 1.x, appears in no term in 4.1 and no concept in 5.5, and is explained only inside an out-of-scope row in 2.3. SCO011 also carries a rule ("must be given...") in a row whose heading is "Out of scope".
- **What a reader takes away:** The reader cannot tell whether the successor is part of this design (the example says it is recorded) or not (the scope table says it is owned elsewhere), and cannot find the field in 5.
- **Suggested wording:** In 1.4: "The original's successor is recorded on DDA's general record for the product, the Master record. That record is not part of this design (SCO011)." Add "Master record" to 4.1.
- **Classification:** clarity
- **Severity:** should-fix
- **Effort:** wording only, plus one term.

### F09 — The column "Rule the design keeps" does not say which rules the design keeps

- **Where:** 4.2 (introduction and last-but-one column); 2.5 SCA018; 5.5 SBJ005.
- **Quoted text:**
  - 4.2: "Some of the rules in the column headed Rule the design keeps are built into the structure... The rest, such as one picture for each side of a product in a period, are rules that the people who keep the data uphold."
  - SCA018: "...the two are expected to agree; the design does not enforce it."
  - SBJ005: "...so an allergen the product's declaration leaves off can be seen."
  - DRQ019: "A product belongs to at most one logical product."
- **What is wrong:** The column title is a promise. The introduction takes the promise back for an unspecified part of the column, and no row says whether it is built in or left to people. An allergen declaration that "can be seen" to be incomplete is not a rule kept.
- **What a reader takes away:** The owner confirming DRQ019 or DRQ023 will assume the data cannot go wrong. The data steward and the quality manager will learn only after go-live which rules were never checked.
- **Suggested wording:** Split the column in two, "Built into the design" and "Kept by the people who maintain the data", or prefix each rule with one of those two labels. Rename the column "Rule".
- **Classification:** clarity
- **Severity:** should-fix
- **Effort:** a structural question (step 5–8). The model has to say which rules are enforced.

### F10 — 2.5 mixes assumptions, rules, boundaries and a status note, with no owner for any of them

- **Where:** 2.5 (introduction, SCA004, SCA017, SCA019, SCA023–SCA026).
- **Quoted text:**
  - "Some of these are assumptions that may prove untrue and others are rules the design follows. The owner named for the most closely related requirement confirms each, in the same way as a requirement."
  - SCA004: "The owners named in section 3 are proposals until they are confirmed (see 2.6)."
  - SCA023: "Which items a market requires on the pack of a product is stated by the regulatory lead from the published rules..."
- **What is wrong:** There are 25 rows. The reader cannot tell which "may prove untrue" and which are rules, and so cannot tell what to challenge. The owner is "the most closely related requirement" owner, so each reader must work it out. SCA004 is a status note, not an assumption. Seven rows give the regulatory lead a duty of judgement, and the regulatory lead has not yet confirmed the role.
- **What a reader takes away:** An accountable owner confirming section 3 does not know that the assumptions are theirs to confirm, and the regulatory lead may not realise that SCA017, SCA019 and SCA023–SCA026 assign them the work.
- **Suggested wording:** Add two columns: "Kind" (assumption, design rule, boundary) and "Who confirms" (as in 2.6). Move SCA004 into the "In brief" box.
- **Classification:** structure
- **Severity:** should-fix
- **Effort:** a structural question (step 5–8).

### F11 — DDA is described three ways, and the decision the document asks for is not put up front

- **Where:** Opening paragraph; "In brief"; 2.6 SCQ002; 5.2 links.
- **Quoted text:**
  - Opening: "...who decide whether this design is recorded in a centralised Data Design Authority as the governed definition the organisation builds and reports on."
  - In brief: "DDA means the Data Design Authority, the central register where the company's data model is kept".
  - SCQ002: "Whether this design is recorded in DDA as the governed definition of a consumer goods product. DDA's own review decides the change, and this is the business's agreement that it should be proposed."
- **What is wrong:** DDA is "an authority" (a body), "a register" (a system) and has "its own review" (a process). Links go to maoperatingsystem.com, so a reader cannot tell whose it is: the client's, the vendor's or a shared one. "The company" and "the organisation" are never identified, and the document reads as a generic CPG reference model but asks named roles to confirm.
- **What a reader takes away:** The data steward, who answers SCQ002, cannot tell what is being agreed or who holds the register.
- **Suggested wording:** In brief: "DDA is the Data Design Authority, the register, run by [who], where agreed data models are kept; its review decides whether a proposed change is recorded. What we ask of you is agreement that this design should be proposed to it (SCQ002)." State once at the top whose business the design describes.
- **Classification:** clarity
- **Severity:** should-fix
- **Effort:** wording only.

### F12 — 5.7 does not say which attributes are new, including on an existing DDA concept

- **Where:** 5.7 "Document (SBJ016)"; 5.5 SBJ016; 2.4; 1.3 count table.
- **Quoted text:**
  - 5.7: "ATR065 Name ... ATR066 Type ... One of: Kinds of document ... ATR067 Issued On".
  - 5.5 SBJ016 "In DDA": DMC000000142. "One document. This design uses it for supplier certificates of analysis..."
  - 2.4: "This design adds to Documents a list of kinds of document, a concept for what a document declares and two relationships..."
- **What is wrong:** The Document concept already exists. 2.4 lists what the design adds to it and attributes are not on the list, yet 5.7 shows three attributes, one using a new list. Nothing says whether Name and Issued On already exist, or whether Type is new. The 1.3 count table counts concepts, lists and relationships but not attributes, so the reader cannot size the change to DDA.
- **What a reader takes away:** The reader cannot tell whether the design alters the existing Document concept.
- **Suggested wording:** Add an "In DDA" marker to each attribute row (as the other tables have), or add: "Attributes of a concept DDA already holds are shown here only where this design adds them." Add an attribute count to the 1.3 table.
- **Classification:** structure
- **Severity:** should-fix
- **Effort:** a structural question (step 5–8).

### F13 — The opening claim that "every part of the design traces back" is not what section 3 later says

- **Where:** Opening paragraph; 3 (introduction); 5.6 Label items.
- **Quoted text:**
  - Opening: "Every part of the design traces back to the requirement that made it necessary and to the source that evidences it, so that each statement can be followed in either direction."
  - Section 3: "REQ053 is the business's own decision and REQ058 is the design's own reading."
  - Batch number: "It is not one of the twelve the European Union names; it is kept because the business shows it on pack or a market's separate rules require it."
- **What is wrong:** Two requirements have no authority behind them by the document's own admission. The label-items list is described as "open".
- **What a reader takes away:** The reader reads the opening and assumes everything in the design is evidenced. They meet the exceptions only later, and the biggest (REQ058) in F02.
- **Suggested wording:** "Each part of the design traces back to a business requirement and, where one exists, to the source that evidences it. Where a requirement is the design's own reading or the business's own decision, it says so."
- **Classification:** substance
- **Severity:** should-fix
- **Effort:** wording only.

### F14 — A stated limit has no assumption behind it, and one requirement is only half served

- **Where:** 1.3 (limits paragraph); 3 REQ024, REQ025; 5.7 ATR053.
- **Quoted text:**
  - 1.3: "It holds a shelf life for each ingredient but does not use it to limit the product's, which stays a judgement for the quality manager."
  - REQ024: "...limited by whichever is shorter of its safe life and its quality life."
  - ATR053 "Days": "How many days the product, ingredient or part-made good lasts under the stated storage condition."
- **What is wrong:** Every other limit in 1.3 has a matching row in 2.5 or 2.3. This one has none, and the quality manager is not asked to accept the judgement. REQ024 distinguishes a safe life from a quality life, and the design holds one number.
- **What a reader takes away:** The quality manager is told a judgement is theirs without being asked to confirm it.
- **Suggested wording:** Add an assumption: "Whether the shelf life of a product is limited by that of its shortest-lived ingredient is judged by the quality manager. The design holds each shelf life and does not apply one to the other." Say whether "Days" is the shorter of the two lives.
- **Classification:** substance
- **Severity:** minor
- **Effort:** a requirement to restate (step 3) for one added assumption.

### F15 — "Sugars put in" is a coinage for a term the regulatory reader knows as "added sugars"

- **Where:** 3 REQ055, REQ057; 4.1 TRM016; 5.6 Nutrients (code ADDEDSUGARS).
- **Quoted text:** "Sugars put in | In the United States, the sugars put into a food during making or packaged as such, within the total sugars."
- **What is wrong:** The US label term is "added sugars". The document avoids it, but keeps the code ADDEDSUGARS, so the plain name and the code disagree.
- **What a reader takes away:** The regulatory lead confirming REQ057 looks for "added sugars", and has to work out that "sugars put in" is the same thing.
- **Suggested wording:** "Added sugars (the US label term): sugars put into the food during making, or packaged as such, within the total sugars."
- **Classification:** language
- **Severity:** minor
- **Effort:** wording only.

### F16 — Some key definitions can only be parsed by a modeller

- **Where:** 5.5 SBJ007, SBJ012; 4.2 DRQ001; 5.7 ATR118.
- **Quoted text:**
  - SBJ007: "You can rely on it for what the pack prints and the language it prints it in, kept as text apart from the facts it repeats, such as the allergens or the nutrition values, so that a pack that disagrees with those facts can be seen."
  - SBJ012: "It is not the new formulation version itself, which is kept with the formulation, and a different product that results is a product of its own."
  - DRQ001: "The amount of the product that the quantities of a formulation version are stated for".
- **What a reader takes away:** The reader skims all three and misses that SBJ007 holds the idea (text kept separately so contradictions show) the document leans on in 5.7.
- **Suggested wording:**
  - SBJ007: "It holds what the pack actually prints, as text and in its language, separately from the underlying facts, such as allergens and nutrition values, so that a pack that disagrees with them can be spotted."
  - DRQ001: "The batch size the quantities are stated for, such as 100 kg." If another phrase is preferred, "the amount the recipe makes".
- **Classification:** language
- **Severity:** minor
- **Effort:** a definition to rewrite (step 8).

### F17 — The same three ideas are restated six to ten times, with drift

- **Where:** 1.3; 2.5 SCA018, SCA022, SCA025; 4.1 TRM007, TRM008, TRM009; 5 (model description); 5.5 SBJ022; 5.6 LKP019; 5.7 ATR098.
- **Quoted text:**
  - 1.3: "Product is used by every industry, so the facts only a consumer goods product has sit in its consumer goods definition, which says whether a product is the grouping (Logical) or one of the variants that can be sold (Local)."
  - SCA018: "Product is used by every industry, so the facts only a consumer goods product has are held in its consumer goods definition."
  - 5 model description: "Product is used across industries, so what only a consumer goods product has..."
- **What is wrong:** The Logical/Local kind is explained in at least eight places and the REQ058 rule in at least ten. The wording changes ("every industry" / "across industries", "Local... a variant that can be sold" / "sold and counted on its own"). "Can be sold" quietly suggests that some variants cannot.
- **What a reader takes away:** The reader skims repeats and misses the one place they differ. Each extra restatement is a place the wording can drift.
- **Suggested wording:** State each idea once, in 1.3 or 4.1, and have the other places say "see 4.1".
- **Classification:** substance
- **Severity:** minor
- **Effort:** wording only, no artefact changes.

### F18 — The allergen-by-market list is 37 near-identical rows where a grid would show the point

- **Where:** 5.6 Allergens by market.
- **Quoted text:** "**Egg (US)**<br>US-EGG | United States. Declared as egg.<br>*Universal allergen: Egg*" (repeated, with small variations, for 37 values).
- **What is wrong:** REQ047 is about a comparison across markets. The format hides it. "Declared as egg", "Declared as fish" and similar add nothing. The differences (wheat vs the gluten group, nut lists, sulphites threshold) are buried.
- **What a reader takes away:** Nothing, because they skim it.
- **Suggested wording:** Add a grid (rows are the universal foods, columns are US, EU, GB, with the market's own name in each cell). Keep the 37 codes in a compact list.
- **Classification:** substance
- **Severity:** minor
- **Effort:** a structural question (step 5–8), a rendering choice.

### F19 — Filler and boilerplate that the document could lose

- **Where:** 1.1; 1.3 (count sentence and table); 5.1 (introduction); 5.3 ROL013; 5.5 SBJ021.
- **Quoted text:**
  - 1.1: "a data advisory practice that helps organisations turn data into measurable business outcomes."
  - 5.1: "The tables that follow give every area, role, relationship and concept in full: areas in 5.2, roles in 5.3, relationships in 5.4, concepts in 5.5, lists of values in 5.6 and attributes in 5.7."
  - ROL013: "A product is a Labelled Product while its pack names another party as answerable for it. The pack names who is answerable for it."
  - SBJ021: "...it is not a document that gives evidence, which is a document."
  - 1.3: "This design creates seventeen concepts, fourteen roles, nine relationships and fifteen lists of values in DDA..." followed by a table with the same counts.
- **What is wrong:** Each repeats something already said: the TOC, the 1.2 table, the sentence before. 1.1 is promotional and says nothing about the design.
- **Suggested wording:** Cut the second sentence of ROL013, "which is a document" from SBJ021, and the repeated route-map in 5.1. Fold the 1.3 count sentence into the table.
- **Classification:** substance
- **Severity:** minor
- **Effort:** wording only.

### F20 — Abbreviations and terms a business reader has to look up

- **Where:** 3 REQ050 (first use of FDA); 5.6 Identifier types (GS1, GTIN code); 3 REQ045 and 5.6 (cross-contact); 3 REQ025 / 4.1 TRM001 (part-made good); 5.6 Label items (QUID code); 5.5/5.6 (Local).
- **Quoted text:** "must be authorised by FDA"; "allocated to a product under GS1 rules"; "may be present through cross-contact that cannot be avoided"; "a part-made good the organisation makes and uses itself".
- **What is wrong:** The opening defines only DDA and CPG. FDA, GS1 and cross-contact are not explained anywhere; "part-made good" is used in requirements and 5.5 but is not a term in 4.1.
- **Suggested wording:** Add one line to "In brief" for FDA and GS1, and add "part-made good" and "cross-contact" to 4.1.
- **Classification:** language
- **Severity:** minor
- **Effort:** wording only, plus two terms.

### F21 — Names drift between "area/domain", "region/wider market", "nation/country", and heading style

- **Where:** 5 (introduction, "How to read this section"); 5.1.2 heading and text; 5.2; 5.6 Wider markets; 5.7 Product Markets, Product Responsible Businesses.
- **Quoted text:**
  - 5: "A *domain* is an area of the business the design keeps information about."
  - 5.2: "An area is what DDA calls a domain".
  - 5.1.2: heading "Concept Models by Domain"; text "One diagram for each area".
  - ATR080 "Nation": "The country the product is intended to be sold in".
  - ATR092 "Country".
  - ATR079 "Region"; list "Wider markets"; LKP012 "UniversalRegions"; text "wider region".
- **What is wrong:** Both directions of the domain/area definition appear. The same attribute is called Nation in one concept and Country in the other. A "region of the world" is "Wider markets" in the list. Headings are inconsistent in case ("Concept Models by Domain", "Relationships Between Roles" against "What we need you to confirm").
- **What a reader takes away:** The reader wonders whether Nation and Country, or region and wider market, are different.
- **Suggested wording:** Pick "area" (with domain as DDA's word, once), "Country", and "Wider market"; sentence-case all headings.
- **Classification:** language
- **Severity:** minor
- **Effort:** wording only.

### F22 — "Today only" sits beside rows that hold history

- **Where:** 4.2 (introduction, DRQ017, DRQ019, DRQ030).
- **Quoted text:**
  - 4.2: "*When* says whether the answer is needed for today only, or as at any date including today."
  - DRQ017: "The identifiers a product carries, who issued each, and the period each was in use | Which product is this, whatever identifier the retailer or supplier used? | Today only".
- **What is wrong:** DRQ017 asks the design to keep the period each identifier was in use, and also says "whatever identifier ... used", which implies old identifiers must still resolve. DRQ019 is "Today only", yet REL002 keeps dates. A reader takes "Today only" to mean no history.
- **Suggested wording:** Rename the column "Answer needed for" and add: "'Today only' means only the current answer is needed. History may still be held." Reconsider DRQ017.
- **Classification:** clarity
- **Severity:** minor
- **Effort:** a requirement to restate (step 3) if DRQ017 changes. Otherwise wording only.

### F23 — The note on roles says dates are kept, and two relationships keep none

- **Where:** 5.3 (introduction); 5.4 REL008, REL009.
- **Quoted text:**
  - 5.3: "Something takes on a role when the relationship behind it starts and stops playing it when the relationship ends, and what it did while it played the role remains on record."
  - REL008 and REL009: "Dates kept | No".
- **What is wrong:** For the document roles, nothing records when the role began or ended.
- **What a reader takes away:** The reader believes every role has a history. Declaring Document, Issued Document and Issuing Organisation have none.
- **Suggested wording:** "...where the relationship keeps its dates (see 5.4)."
- **Classification:** factual
- **Severity:** minor
- **Effort:** wording only.

### F24 — Appendix A overstates what some sources show and treats like sources differently

- **Where:** Appendix A (SRC019, SRC045, SRC070, SRC071, SRC059, SRC063).
- **Quoted text:**
  - SRC045 (FAO newsroom story, typed "Industry practice"): "The international rule for when an allergen is stated as possibly present."
  - SRC019 (a software vendor's blog on batch tracking): "Establishes that a supplier's statement about what it supplied is a document the organisation holds and can point to."
  - SRC070 organisation: "United States". SRC059: "Legal Information Institute, Cornell Law School (text of the regulation)".
- **What is wrong:** "Rule" and "establishes" are claimed for a news story and a vendor blog. The honest notes on SRC021 ("as discussed in a practitioner forum") and SRC026 ("not the standard itself") show the standard other rows do not meet. CFR text is attributed to the host in some rows and to "United States" in others.
- **What a reader takes away:** The reader will assume the weaker sources are regulations.
- **Suggested wording:** SRC045: "A news article on allergen labelling that mentions precautionary statements." SRC019: "A vendor's guide that shows how batch records are kept; it does not itself set a requirement."
- **Classification:** language
- **Severity:** minor
- **Effort:** wording only.

### F25 — The worked example has loose ends

- **Where:** 1.4.
- **Quoted text:**
  - "withdraws the original on 28 February 2027."
  - "a claim of reduced sugar that names sugars as its nutrient and compares the biscuit with the original, which is the product it is compared with."
  - "The requirements behind it." (REQ009, REQ052, REQ053 only.)
- **What is wrong:** The withdrawal date is never used, and the table shows only the new biscuit's records. The claim sentence repeats itself. The example sells in two markets, but REQ058 is not among the requirements behind it. The 1.4 table does not show where "which cereal" is held (F06).
- **What a reader takes away:** The reader does not see how the end of the original's sale is recorded.
- **Suggested wording:** "...compares the biscuit with the original." Either drop the 28 February date or add "Product Markets (original): sold until 28 February 2027".
- **Classification:** clarity
- **Severity:** minor
- **Effort:** wording only.

### F26 — Section 3 is hard to use for the people it exists for

- **Where:** 3 (introduction and table); REQ032.
- **Quoted text:**
  - "These are the requirements the business is subject to, and the owner named beside each is asked to confirm that it applies. Most can be checked against the source beside them; REQ053 is the business's own decision and REQ058 is the design's own reading."
  - REQ032: "...and of any loss of a site's certification. The loss of a site's certification is out of scope (SCO014)."
- **What is wrong:** A requirement that is the design's own reading is not something "the business is subject to". REQ032 states a requirement and withdraws part of it in the same cell. The table is in category order, so IDs run 011, 035, 039, 043, 052, 053, 058, 022. The regulatory lead's 29 requirements are scattered across 53 rows with no list of which they are.
- **What a reader takes away:** The owner who is asked to answer "for each requirement" has to find their own rows by hand.
- **Suggested wording:** Add an "Origin" marker (source, business decision, design's reading) to the table. Move the REQ032 carve-out to a note. Add each owner's requirement IDs to the owner summary table.
- **Classification:** structure
- **Severity:** minor
- **Effort:** a structural question (step 5–8) for the owner list. Wording otherwise.

### F27 — The two diagrams do not join up, and the second adds little

- **Where:** 5.1.1; 5.1.2.
- **Quoted text:**
  - 5.1.1: "The same product can play several roles at once, which is why its roles share a box."
  - 5.1.2: "One diagram for each area that has four or more concepts..." (only Products has one).
- **What is wrong:** Roles share a box because they are in one area, not because one product plays several. The role diagram shows no concepts and the concept diagram shows no roles, so the reader cannot go from "Ingredient" to "Product". 5.1.2 is a star with one hub and fifteen spokes whose one extra fact (Product Markets owns three concepts) is already in 5.5's "Belongs under". The 5.1.1 nine edges do match 5.4.
- **Suggested wording:** Add to 5.3 a "Held on concept" column. Keep 5.1.2 only if it earns a legend for what "belongs under" means in the Product Markets layer.
- **Classification:** substance
- **Severity:** minor
- **Effort:** a structural question (step 5–8).

---

## 3. Design observations

These are questions about the model, offered separately, and are not defects in the document.

- **D01 — Does a comparison belong to a claim or to a pair of products?** SBJ008 says "the product a claim compares with is named through the comparison relationship", and REL004 links two products. ATR009 holds one "Difference" for the pair. If a pack makes two comparative claims against the original (for example sugar and salt), where does each difference go?
- **D02 — Why does a formulation line carry three time mechanisms?** Product Composition keeps link dates ("Dates kept: Yes"), a Formulation Version text (ATR003) and, on the version, "Effective From". The version on a line is a typed copy, not a reference, so "Every line of a formulation carries the one version number it belongs to" depends on typing. What decides which date wins if they disagree?
- **D03 — Is "market" one thing?** Product Markets uses the Country codes and Wider markets lists. Nutrition values have a free-text Market (ATR117). Allergens carry market in a value prefix and sit under Product, not Product Markets, so an allergen could be declared for a market the product is not sold in, though DRQ007 says "Every pack item belongs to a market the product is sold in".
- **D04 — Why are some units lists and some text?** LKP009 is "so that kilograms are never mixed up with litres", while ATR108 Value Unit is text ("kilojoules, kilocalories, grams, milligrams or micrograms") and none of those is in the list.
- **D05 — Is it safe to hold Logical/Local twice?** The role (via REL002) and the kind (ATR098) record the same thing, and SCA018 says they are "expected to agree; the design does not enforce it".
- **D06 — Should tree nuts and cereals be broken down?** Cereals have members in the universal list but entries select only the group. Tree nuts have no members. See F06.
- **D07 — Is one number enough for a shelf life?** REQ024 distinguishes safe life and quality life, and REQ025 says a product's shelf life cannot exceed its shortest-lived ingredient's. The design holds "Days" and a date mark type (F01, F14).
- **D08 — Should the new product be pointed to?** SBJ012 records the change against the old product, and the successor is in an out-of-scope field that takes one product (SCA021). A product replaced by two is "not recorded". Is that acceptable for the very scenario the design is built around?
- **D09 — How does the design tell a certification "mark that matters to the buyer" from any other certification?** REQ052 makes its change a new product. REQ033 lets certifications lapse or be revoked on the same product. Nothing says which certifications are marks.
- **D10 — Why does Product have one attribute?** SBJ001 holds only a name. The design covers food and beverage, but nothing records which, nor a category or brand. Net Quantity and its unit are both optional, so a quantity can exist with no unit (ATR019, ATR020).
- **D11 — Is a single "Suspended On" date enough?** REQ027 says an authorisation may "lapse or be suspended"; a suspension that is lifted cannot be shown (ATR011).
- **D12 — How does a document attach to the thing it evidences?** Kinds of document include "Certification document" and "Specification sheet", but REL006 Product Certifications has a certificate number and no document link, and REL008 links documents only to ingredients, while SBJ017 speaks of "a product or ingredient".

## 4. What works

- The "In brief" box, the 1.2 table and the 1.3 list of questions give a business reader the shape, scope and purpose in about two pages. Do not move or merge them.
- The in-scope and out-of-scope tables name the owning model for each exclusion, and SCA006 and SCQ003 are candid that some of those models may not exist.
- The "It is not..." boundary sentences in 5.5 and 5.6 mostly earn their place. They say what a concept is not, which is how a business reader tells two similar concepts apart.
- The attribute descriptions in 5.7 give worked examples ("such as 100 or 55", "such as chilled or ambient"). Keep them.
- The 1.4 worked example follows one question through requirements, data requirement and stored facts. It is the strongest teaching device in the document.
- The diagrams that exist agree with the tables beside them: the nine edges in 5.1.1 match the nine relationships in 5.4, and 5.1.2 matches "Belongs under" in 5.5. No edge lacks a row.
- The US and EU claim-name differences are called out in 5.6, and SCA014 states the Northern Ireland limitation plainly rather than hiding it.
- The notes on weak sources (SRC021, SRC026) are the right register for a lite edition.

## 5. Coverage note

Every part of the document was read once, in order, before any checklist.

- **Front matter:** title block, Document details, In brief, Identifiers, Table of Contents. Findings F11, F13, F20.
- **1 Introduction:** 1.1 About M&A Operating System (F19); 1.2 About the MAOS Practical Data Modelling Approach (F17); 1.3 Summary (F02, F04, F14, F17, F19); 1.4 A worked example (F06, F08, F25).
- **2 Scope:** 2.1 The business (no finding); 2.2 In scope (F05 via SCI013); 2.3 Out of scope (F08); 2.4 Shared with other models (F12); 2.5 Assumptions and design rules (F10, F17); 2.6 What we need you to confirm (F02, F11).
- **3 Business Requirements:** F01, F03, F04, F05, F13, F26.
- **4 Data Requirements:** 4.1 Terms (F03, F15, F20); 4.2 Data requirements (F09, F22).
- **5 Data Model:** introduction and the proposed model description (F17); 5.1 Diagrams, 5.1.1 Roles Data Model, 5.1.2 Concept Models by Domain (F21, F27); 5.2 Areas (F21); 5.3 Roles (F19, F23); 5.4 Relationships Between Roles (F23); 5.5 Concepts (F03, F06, F07, F16); 5.6 Lists of Values (F01, F04, F05, F06, F15, F18); 5.7 Attributes (F01, F07, F12, F21).
- **Appendix A — Sources:** F24.

I did not check traceability, conformance or structure mechanically, and the counts I noted in the reading are not a substitute for step 9.

## 6. Count

Blocking 1; should-fix 12; minor 14. Total 27 findings.
