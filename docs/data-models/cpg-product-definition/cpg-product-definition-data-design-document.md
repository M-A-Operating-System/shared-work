# CPG - Product Definition Data Model Design Document

This **Data Model Design Document** by **M&A Operating System** sets out the design for one area of a business: what the business needs, the data it needs to keep, and the data model that holds it. Every part of the design traces back to the requirement that made it necessary and to the source that evidences it, so that each statement can be followed in either direction. It is written in plain English for the business audience accountable for the area — the people best placed to say whether what it describes is true of their business.

## Document details

|  |  |
|---|---|
| Subject | CPG - Product Definition |
| Edition | Lite |
| Document date | 15 December 2026 |
| Prepared by | M&A Operating System |

**How to read this document.** This edition is built from published sources alone. The owner named beside each requirement is the role in the business that answers for it. The questions the design answers and the counts are in section 1.3. In this document, DDA means the Data Design Authority, the central register where the company's data model is kept, and CPG means consumer packaged goods. FDA is the United States Food and Drug Administration, GS1 the international body that sets standards for identifying products, GTIN a global trade item number and QUID the quantitative declaration of an ingredient's share of a product. This is the lite edition; the full edition adds the evidence checks on the sources and the conformance of the design to DDA's standards.

**Identifiers.** REQ is a business requirement, DRQ a data requirement, SCI, SCO, SCS, SCA and SCQ an item in scope, out of scope, shared, an assumption and an open question, DOM an area (domain), ROL a role, REL a relationship, SBJ a concept (DDA's prefix, from "subject"), LKP a list of values, ATR an attribute, SRC a source and TRM a term. DMD, DMC, DMM and DLT in a link are DDA's own identifiers for a domain, a concept, a model and a list. Identifiers are never reissued, so a gap in a sequence is normal and does not mean text is missing.

## Table of Contents

- [1 Introduction](#1-introduction)
  - [1.1 About M&A Operating System](#11-about-ma-operating-system)
  - [1.2 About the MAOS Practical Data Modelling Approach](#12-about-the-maos-practical-data-modelling-approach)
  - [1.3 Summary](#13-summary)
  - [1.4 A worked example](#14-a-worked-example)
- [2 Scope](#2-scope)
  - [2.1 The business](#21-the-business)
  - [2.2 In scope](#22-in-scope)
  - [2.3 Out of scope](#23-out-of-scope)
  - [2.4 Shared with other models](#24-shared-with-other-models)
  - [2.5 Assumptions and design rules](#25-assumptions-and-design-rules)
  - [2.6 Open points](#26-open-points)
- [3 Business Requirements](#3-business-requirements)
- [4 Data Requirements](#4-data-requirements)
  - [4.1 Terms](#41-terms)
  - [4.2 Data requirements](#42-data-requirements)
- [5 Data Model](#5-data-model)
  - [5.1 Diagrams](#51-diagrams)
    - [5.1.1 Roles Data Model](#511-roles-data-model)
    - [5.1.2 Concept Models by Domain](#512-concept-models-by-domain)
  - [5.2 Areas](#52-areas)
  - [5.3 Roles](#53-roles)
  - [5.4 Relationships Between Roles](#54-relationships-between-roles)
  - [5.5 Concepts](#55-concepts)
  - [5.6 Lists of Values](#56-lists-of-values)
  - [5.7 Attributes](#57-attributes)
- [Appendix A — Sources](#appendix-a--sources)

## 1 Introduction

### 1.1 About M&A Operating System

M&A Operating System (MAOS) is a data advisory practice that helps organisations turn data into measurable business outcomes. It designs business-aligned data models and the governance around them. To learn more, visit [maoperatingsystem.com](https://www.maoperatingsystem.com) or write to [cdao-advisory@maoperatingsystem.com](mailto:cdao-advisory@maoperatingsystem.com).

### 1.2 About the MAOS Practical Data Modelling Approach

The approach turns business requirements into data requirements and then into a logical data model, in plain English, so that each part of the design can be followed back to the requirement that made it necessary and the source behind that requirement. It has six parts. The table says where each appears in this document.

| Part | What it does | Where in this document |
|---|---|---|
| Business requirements | States what the business needs. | Section 3 and Appendix A |
| Areas and roles | Groups what the business keeps facts about into areas, and names the part each plays in a relationship. | 5.2 and 5.3 |
| Data requirements | States what the design must record, answer and guard against. | Section 4 |
| Relationships | Expresses how they relate, as business verbs. | 5.4 |
| Lifecycle | Says when a role is taken on or ends, and keeps what varies over time with dates. There is no separate lifecycle model. | The note at the head of 5.3, the dates kept in 5.4 and assumption SCA005 |
| Logical data model | Sets out the concepts, the lists of values and the attributes. | 5.5, 5.6 and 5.7 |

### 1.3 Summary

This design covers what a food or beverage product is, what goes into it, where it is sold, what it must be, how long it lasts, who may supply its ingredients and what may be said about it on pack.

The formulation, also called the recipe, is the list of what goes into a product and how much, and is at the heart of the design. Because each made product records its ingredients, a change to an ingredient shows which products use it. An ingredient here also covers a packaging item that goes into a product. A claim that names a nutrient is linked to that nutrient, so a change to the nutrient shows which claims are about it. Which labels and other claims are affected remains a judgement for the regulatory lead. Where an ingredient is bought in already made, the design relies on what the supplier declares is inside it, and records who declared it and whether it was checked. The design also holds, for each product, its nutrition values and how each was arrived at, the certifications it holds and who granted them, where it comes from, the pictures that show it and the identifiers it is known by, and, for an ingredient, whether it was assessed for fraud and which ingredients may stand in for it.

Each size, format and pack count is a product in its own right, with its own identifiers, formulation, allergens and label. A logical product groups the variants that belong together and is never made, bought or sold itself. It exists only where there are variants to group, and a product with no variants is simply a product. Product is used by every industry, so the facts only a consumer goods product has sit in its consumer goods definition, which says whether a product is the grouping (Logical) or a variant that can be sold (Local). Whether a product is an ingredient is identified from the formulations it appears in and the suppliers authorised to supply it.

Over time, a change to a recipe makes a different product only where it alters the list of ingredients or an allergen statement, or moves a declared nutrition value beyond the tolerance the market allows, and the business expects its customers to notice. Any other change over time is a new formulation version of the same product. Two things always make a different product, whatever those tests say: a change of net content, size, pack count or a certification mark that matters to the buyer, and a recipe whose ingredients or quantities differ between two markets (the design's own reading, open point SCQ006).

A product is listed in markets, each named by a country or by a wider region, and the items on its pack, the claims it makes and the sales channels it uses belong to that listing. A claim is a nutrition claim, a comparison, a health claim, a claim of lower disease risk or a claim that a substance is absent, and holds the authorisation it relies on where one is needed. Allergens, and the other substances a market asks to be flagged, such as added sugars or a sweetener, are held in one place for each product and ingredient, and the wording the market requires for each substance is given with it, for the person completing the label to read. Of the five kinds of claim, the European Union and the United Kingdom call the third a health claim and the fourth a claim of lower disease risk; the United States uses other names, set out in 5.6. The design covers three markets, the United States, the European Union and the United Kingdom, which includes Northern Ireland, and no others. It holds a market as a value in its lists, so it extends to any other country or wider region without a change of structure.

The design has these limits.
- Supply: it cannot say what is inside a bought-in ingredient beyond what the supplier declares, and it finds every product that uses a recalled ingredient but not which batches.
- Shelf life: it holds a shelf life for each ingredient but does not use it to limit the product's, which stays a judgement for the quality manager (SCA027).
- Labelling: it does not judge whether a claim meets its condition or misleads, which items a market requires on a pack, or whether a substance reaches the level that needs a statement (SCA017, SCA023, SCA024 and SCA026). It holds the authorisation a health claim relies on and does not check it against a register (SCA019).
- Markets: it treats the European Union as one market and does not map its member countries, and the United Kingdom as one market with no entry of its own for Northern Ireland (SCA012 and SCA014).
- Identity: whether a recipe that differs between markets is held as two products is not yet confirmed (SCQ006); if the answer is no, the design needs the market for each formulation version. A product replaced by two products cannot be recorded with a single successor (SCA021).
- Scope: batches, factories and the places inside them down to the shop floor, supplier sites and supply chain detail belong to the CPG Manufacturing and Supply Chain model.

**What the business can answer with this design**

- If a recipe is reformulated to cut sugar by 30%, which products and claims about sugar does that reach?
- Why was a change to a product treated as a different product, or as the same one?
- A supplier changes what is inside an ingredient. Which products use it, so that their labels can be checked?
- Which allergens and other flagged substances does each ingredient of this product carry, does the declaration in each market include them, and which statements does the market require for them?
- Which suppliers may supply this ingredient today, and which could on a past date?
- Which of this ingredient's stated properties did we check, and which did we take on the supplier's word?
- Where and through which channels is this product sold, and what must its pack say there?

The design has seventeen concepts, fourteen roles, nine relationships and fifteen lists of values of its own, and sits in the CPG - Product Definition model. It uses three existing domains, four existing concepts and two existing lists of values from DDA, and extends two others with nine values, listed in 5.6. In all, four of the twenty-one concepts and four of the nineteen lists already exist in DDA.

|  | Count |
|---|---|
| Business requirements | 56 |
| Data requirements | 30 |
| Areas of the business covered (domains) | 3 (3 already in DDA) |
| Roles, meaning the part something plays in a relationship | 14 |
| Relationships between roles | 9 |
| Concepts, meaning groups of related facts | 21 (4 already in DDA) |
| Lists of allowed values | 19 (4 already in DDA) |
| Sources | 69 |

### 1.4 A worked example

The example follows one question from the business, through the requirements and data requirement behind it, to the facts the design keeps. The product and the values are an illustration, and are not data held by the design.

**The question.** Why was a change to a product treated as a different product, or as the same one? A company reduces the sugar in its oat biscuit, a 200 g pack sold in the United Kingdom and the United States, by 30% from 1 March 2027, and withdraws the original on 28 February 2027.

**The requirements behind it.** A recipe change makes a different product only when it alters something the pack must show and the business expects customers to notice ([REQ009](#req009)); a change of net content, size, pack count or a certification mark that matters to the buyer always does ([REQ052](#req052)); and the business decides whether customers were expected to notice, and says why ([REQ053](#req053)).

**The data requirement.** [DRQ006](#drq006) says the design must keep, for each change to a product, whether it altered the list of ingredients or an allergen statement, or moved a declared nutrition value beyond the market's tolerance, whether customers were expected to notice, and the reason.

**The outcome.** The cut altered the declared sugars well beyond the tolerance, and the business expected shoppers to notice, so the reduced-sugar biscuit is a different product from the original. A small change to the salt that stayed within the tolerance would instead be a new version of the same product's formulation.

**What the design then holds.**

| Kept in | What is kept |
|---|---|
| [Product](#sbj001) | The reduced-sugar biscuit as a product of its own. It is not grouped with the original under the logical product, because its recipe change made it a different product and not only a different size, format or pack count; the original's successor is recorded on DDA's general record for the item (SCO011). |
| [Product Identifiers](#sbj002) | Its own trade item number, because it is a different product. |
| [Product Formulation Versions](#sbj003) | Its own formulation: version 1, in force from 1 March 2027. |
| [Product Composition](#rel001) (relationship) | One line for each ingredient, such as wheat flour, with the quantity used and its unit, and the place of each food ingredient in the declared list. |
| [Product Nutrition Values](#sbj006) | The new declared sugars value, once for the United Kingdom stated per 100 g and once for the United States stated per 55 g serving, each with the market, how it was arrived at and how far it may vary. |
| [Product Allergens And Substances](#sbj005) | In the United Kingdom, Cereals containing gluten (GB), which covers the oats and the wheat, and Added sugars (GB); in the United States, Wheat (US) and Added sugars (US). Both added sugars entries are there because the recipe still puts sugar in. The wheat flour, as an ingredient, has its own entries, for example Wheat (US). |
| [Product Markets](#sbj019) | The United Kingdom from 1 March 2027, and the United States from the same day. The original's sales in each market end on 28 February 2027. |
| [Product Label Items](#sbj007) | The date mark in the United Kingdom, which the market requires, with what the pack prints. In the United States the date mark is not required. |
| [Product Claims](#sbj008) | In the United Kingdom, a claim of reduced sugar that names sugars as its nutrient and compares the biscuit with the original, which is the product it is compared with. |
| [Product Identity Changes](#sbj012) | The sugar reduction, recorded against the original product: it moved a declared nutrition value beyond the tolerance and customers were expected to notice, so it made a different product, and the reason is recorded. |

## 2 Scope

### 2.1 The business

Consumer packaged goods are products that a company makes and sells in packs to consumers through shops and online, and this design covers food and beverage products. The design records what each product is: the logical product, its variants (the sizes, formats and pack counts that are sold) and the ingredients that go into it. Around that it records what a product must be, who may supply its ingredients, what may be said about it on pack, and where it is sold and how it is pictured. It does not cover how a product is made: factories, production lines, machines, batches and the steps of manufacture belong to the companion CPG Manufacturing and Supply Chain model.

### 2.2 In scope

| ID | In scope |
|---|---|
| SCI001 | What a product is — how it is identified, how its variants (sizes, formats and pack counts) relate to each other, and how they are grouped under one logical product that is not itself sold |
| SCI002 | What a product is made from — its ingredients and packaging, and how much of each. This is the formulation, not the steps of making the product |
| SCI003 | What a product and its ingredients must be — specifications and their limits |
| SCI004 | What must be declared on pack — ingredients, allergens, nutrition, origin, date marks and claims |
| SCI005 | Which suppliers may supply each ingredient, and on what evidence |
| SCI006 | What a supplier states about what it supplies, and whether it was checked |
| SCI007 | How long a product lasts, and under what storage conditions |
| SCI009 | Where each product is sold — the markets, the sales channels and the dates |
| SCI010 | The pictures that show each product |
| SCI011 | The markets covered: the United States, the European Union and the United Kingdom, and for each the allergens a product must name, the language of its pack and who is named on it as responsible |
| SCI012 | The products and ingredients that make up each product, to any depth. Other models, including CPG Manufacturing and Supply Chain, refer to them and do not hold their own |
| SCI013 | The kinds of claim a pack can make (nutrition content, comparison, health, reduction of disease risk and absence of a substance) and the authorisation a health claim relies on |
| SCI014 | The certifications a product holds, who granted each and for how long |
| SCI015 | Which ingredients may stand in for which, under what conditions, and what a swap does to the label |
| SCI016 | Each change that makes a product a different product, or only a new version of its formulation, with the reason for the decision |
| SCI017 | Whether an ingredient was assessed for fraud, and when |
| SCI018 | What a pack must say because of what is in the food, such as a sweetener, aspartame, caffeine or added sugars, and the allergens and other substances that bring each statement |

### 2.3 Out of scope

What this design leaves out, and the model that is intended to own it. CPG Manufacturing and Supply Chain is the companion to this model, and Master data and the universal core data model are DDA's own. Whether the commercial and digital marketing models exist is not known (SCQ003).

| ID | Out of scope | Owned by another model |
|---|---|---|
| SCO001 | How a product is made — steps, settings and the instructions issued for a batch | CPG Manufacturing and Supply Chain model |
| SCO002 | Factories, the places inside them down to the shop floor, production lines and the machines in them, and which factory makes a product and which recipe version it uses there. | CPG Manufacturing and Supply Chain model |
| SCO003 | Batches made, what they used, yields and stoppages. A batch number printed on a pack is in scope as a label item | CPG Manufacturing and Supply Chain model |
| SCO004 | Supply chain detail: the sites suppliers make and ship from, movements, storage, stock and despatch. A supplier is held here as a company only. | CPG Manufacturing and Supply Chain model |
| SCO005 | Batch-level traceability and recall scoping | CPG Manufacturing and Supply Chain model |
| SCO006 | Testing each delivery of an ingredient. Whether the organisation checked a supplier's document is in scope; testing each delivery is not. | CPG Manufacturing and Supply Chain model |
| SCO007 | Trade spending, pricing and retail execution. Where and through which channel a product is sold is in scope; what it sells for is not. | Commercial model |
| SCO008 | Marketing and campaigns. The pictures that show a product are in scope; how a campaign uses them is not. | Digital marketing model |
| SCO010 | Packing, and the levels a product is packed in for handling, such as case and pallet. | CPG Manufacturing and Supply Chain model |
| SCO011 | A named successor: which product takes over from another when it is discontinued. This is a general capability for any record and not product information. It is held on DDA's general record for any item, the Master record, as a Successor field, which must be given when a record has been merged into another or replaced by one. | Master data (general) |
| SCO012 | Placing each country in a region of the world, and each region on a continent. | Universal core data model |
| SCO013 | Every market other than the United States, the European Union and the United Kingdom, and the labelling rules of those markets. The design holds a country or a wider region as a value in its lists, so it extends to another market without a change of structure, but none is included in this design. | Not owned by another model. Left for a later extension |
| SCO014 | Certification held by a supplier's site, and notice that it has been lost. This design holds the certifications of products only. | CPG Manufacturing and Supply Chain model |

### 2.4 Shared with other models

Legal Entities and Documents are held in DDA already and are used by this design. The design extends Documents with a list of kinds of document, a concept for what a document declares and two relationships, one to the organisation that issues a document and one to the products it declares properties of. Products is held in DDA as an area, and the design supplies its concepts.

| ID | Shared area | In DDA |
|---|---|---|
| SCS001 | Legal Entities | [DMD000000012](https://datadesign.maoperatingsystem.com/models/domains/DMD000000012) |
| SCS002 | Documents | [DMD000000016](https://datadesign.maoperatingsystem.com/models/domains/DMD000000016) |
| SCS003 | Products | [DMD000000032](https://datadesign.maoperatingsystem.com/models/domains/DMD000000032) |

### 2.5 Assumptions and design rules

Each entry is an assumption that may prove untrue, a design rule the design follows, or a limit on what the design does.

| ID | Kind | Assumption, rule or limit |
|---|---|---|
| SCA001 | Limit | Stock held at a supplier is not recorded here. This design is about definitions and declarations. |
| SCA002 | Assumption | Something bought as an ingredient may be another company's finished product, and what is inside it may not be known here. |
| SCA003 | Limit | Where a declaration is worked out from what goes in, the design keeps the inputs and the declared value. It does not keep the calculation. |
| SCA005 | Design rule | What changes over time is kept with dates: formulations, specifications, supplier authorisations, certifications, shelf lives, identifiers, allergen and substance entries, nutrition values, markets, channels, origins and pictures. Fraud assessments and supplier documents carry the date they were made and not a period of validity. The items on a pack and the claims it makes are dated through the market period they belong to: where either changes within a market, the market is held as a new period from the day the change applies, and each period holds its own label items, claims and channels. A channel keeps its own dates for opening and closing within its period. The design does not follow a product from launch to discontinuation as a single lifecycle. |
| SCA006 | Assumption | The CPG Manufacturing and Supply Chain model is the companion of this one and owns the manufacturing detail this design leaves out. The commercial and digital marketing models named in section 2.3 are the intended owners of the rest; whether they exist is not known (SCQ003). |
| SCA007 | Design rule | A manufacturing bill of materials is read as the formulation held here: what goes into a product, including packaging, and how much. How, where and in what order the product is made is not held. |
| SCA008 | Limit | The markets covered are the United States, the European Union and the United Kingdom, which includes Northern Ireland, and no others. A market is a country, or a wider region of the world, in which a product is intended to be sold. Requirements, allergen lists and label rules are provided for these three markets only. |
| SCA009 | Design rule | A sales channel is the kind of trade a product is sold through in a market, such as grocery, food service or online. It is not a named customer. |
| SCA010 | Design rule | Each variant of a product is a product in its own right. The logical product above them only groups them and is never made, bought or sold. A product whose recipe differs in a way that makes it a different product (requirements REQ009 and REQ058) is not one of the variants of the original. |
| SCA012 | Limit | The European Union is treated as one market. A product sold in the Union is listed once for the Union and not once for each member country, and the member countries are not mapped to it. The design records a language for each label item, but does not say which pack, in which language, is for which member country. |
| SCA013 | Design rule | A supplier is held as a company, a Legal Entity playing a role. The places a supplier works from, the places inside a factory down to the shop floor and batches are held in the CPG Manufacturing and Supply Chain model. |
| SCA014 | Assumption | The United Kingdom is one market and includes Northern Ireland. It keeps one allergen list of fourteen foods, under the country code GB, which applies in Northern Ireland as in Great Britain. The law differs: Northern Ireland applies Regulation (EU) No 1169/2011 and Great Britain its own rules. The design holds no separate entry for Northern Ireland, so a pack rule that differs for Northern Ireland alone is not held. |
| SCA015 | Design rule | Nutrition values belong to the product itself, whether it is playing the part of an ingredient, a variant or a finished product. Each value names how it was arrived at from a governed list, so any number of ways can be supported by adding values to the list. |
| SCA016 | Design rule | All allergen information about a product is held in one concept. A universal list holds each food once, and each market's list says which food, or which group of foods, each of its allergens is. How an allergen came to be associated with a product is held as plain text. |
| SCA017 | Limit | Whether a claim still meets its condition is judged by the regulatory lead, who owns the labelling and claims rules, from the nutrition values the claim names. The condition is held as wording, and the design does not evaluate it. The same holds for a claim that a food is free of a substance, which is judged against the allergens and ingredients of the product. |
| SCA018 | Design rule | Product is used by every industry, so the facts only a consumer goods product has are held in its consumer goods definition. The kind recorded there, Logical or Local, says what the product is in the business. The roles Logical Product and Variant come from how products are arranged with one another, and the two are expected to agree; the design does not enforce it. A logical product exists only where a product has variants, and a product with no variants is simply a product with no kind recorded. That a product is an Ingredient is a role found from the formulations it appears in and the suppliers authorised to supply it, and is not recorded as a kind. |
| SCA019 | Limit | Whether a health claim has the authorisation it needs is judged by the regulatory lead. The design holds a reference to the authorisation and does not check it against a register. It does not identify the register that authorises a claim in Northern Ireland (SCQ004), and the reference is held whichever register it is. |
| SCA020 | Design rule | The design treats the claim the United States calls a structure/function claim as a health claim, and the claim it calls a health claim as a reduction of disease risk claim, because each says what its counterpart in the European Union and the United Kingdom says. |
| SCA021 | Limit | A product that is replaced by two products cannot be recorded with a single successor, because the Successor field on the Master record takes one product. |
| SCA022 | Design rule | The quantities of what goes into a product are held here and only here. A batch made by the manufacturing model refers to a product, and the formulation it was made to is the version of that product's formulation in force on the date the batch was made. What a batch actually used is held by the manufacturing model, not here. Where a recipe differs by market, each recipe belongs to its own product (requirement REQ058), so the product a batch refers to settles which recipe it was made to. |
| SCA023 | Limit | Which items a market requires on the pack of a product is stated by the regulatory lead from the published rules, and the design records that answer for each product and market. It does not evaluate the rules or judge whether what a pack prints is correct. |
| SCA024 | Limit | Whether the sugars an ingredient brings count as added sugars, for a given finished product, is judged by the regulatory lead from the United States rule. The same holds for whether a substance reaches the level that needs a statement, such as polyols above a tenth or caffeine above 150 mg/l. The design holds each judgement as an entry for the substance on the product or ingredient. It holds an amount only for added sugars, as a nutrition value, and does not work out any of the judgements. |
| SCA025 | Assumption | That a recipe which differs between two markets makes two products (requirement REQ058) is this design's own reading of the identity rules, which distinguish products whose declared information differs. The regulatory lead is asked to confirm it (SCQ006). |
| SCA026 | Limit | Whether the wording on a pack misleads is judged by the regulatory lead. The design holds the wording and the claims and does not judge them. |
| SCA027 | Limit | The shelf life of a finished product is stated by the quality manager. The design holds the shelf life of each ingredient and does not work out the product's from them. |
| SCA028 | Design rule | What depends on a market's rules hangs from the product's listing in that market: the items on the pack, the claims and the sales channels. Allergen and substance entries, and nutrition values, carry the market as a value of their own, because an ingredient, which is not itself listed in markets, has them too. The market on a nutrition value is typed in full, as the attribute states, and is not checked against the markets in the lists. The design does not check that a product has entries only for markets it is listed in. |

### 2.6 Open points

Each point below is open and changes what the design holds or leaves out. The owner named beside it is the one who can answer.

| ID | Open point | Who can answer |
|---|---|---|
| SCQ003 | Whether the commercial and digital marketing models named in section 2.3 exist, and whether they own what this design leaves out (assumption SCA006). | Data steward |
| SCQ004 | Which register authorises a health claim in Northern Ireland. The reference is held whichever register it is (limit SCA019). | Regulatory lead |
| SCQ005 | Whether a pack rule that differs for Northern Ireland alone needs an entry of its own (assumption SCA014). | Regulatory lead |
| SCQ006 | Whether a recipe whose ingredients or quantities differ between two markets makes two products, each with its own identifier and formulation (requirement REQ058 and assumption SCA025). It multiplies the products held for every market where the recipe differs. If the answer is no, the recipe for each market would be held as a formulation version of one product, and the design would need the market each version applies to, which it does not hold. The design as drawn assumes the answer is yes. | Regulatory lead |

## 3 Business Requirements

These are the requirements the business is subject to, and the owner named beside each is the role that answers for it. Most of these are obligations the business is subject to and can be checked against the source beside them. Two are not: REQ053 records a decision the business makes, and REQ058 is the design's own reading, open until SCQ006 is answered. Requirements are grouped by category, so the numbers are not in order. Each owner is a role in the business and not a person, and the table below shows the kinds of requirement each answers for. Which rules apply to a product depends on the market it is sold in (requirement REQ020).

| Owner | Requirements | Of which |
|---|---|---|
| Commercial lead | 4 | Identity 4 |
| Data steward | 1 | Identity 1 |
| Procurement lead | 3 | Sourcing 3 |
| Quality manager | 9 | Specification 2, Declaration 1, Shelf life 2, Sourcing 4 |
| Regulatory lead | 32 | Product 2, Identity 4, Declaration 24, Shelf life 2 |
| Technical lead | 7 | Product 5, Identity 1, Declaration 1 |

The requirements are grouped by category. The last column but one shows the data requirements in section 4 built to meet each.

| ID | Category | Business requirement | Owner | Data requirements | Sources |
|---|---|---|---|---|---|
| <a id="req001"></a>REQ001 | Product | A product is something the organisation sells, something it buys in order to make another product, or both. A part-made good the organisation makes and uses itself is also a product. The exception is a logical product, which only groups other products and is neither. | Technical lead | [DRQ001](#drq001) | [SRC002](https://www.gs1nz.org/assets/Resources/Services/GS1NZ_Fact-sheet-gtin-allocation-rules.-V2.pdf), [SRC015](https://www.bsigroup.com/globalassets/localfiles/vi-vn/news/CE%20Marking/bsi_supplier_management_food_assessment_a4_brochure_en_in_092019_web.pdf) |
| <a id="req002"></a>REQ002 | Product | A product is made from a defined set of ingredients and packaging items in defined quantities, and that definition changes over time. | Technical lead | [DRQ001](#drq001) | [SRC002](https://www.gs1nz.org/assets/Resources/Services/GS1NZ_Fact-sheet-gtin-allocation-rules.-V2.pdf), [SRC004](https://library.regask.com/docs/4-labeling-requirements-78) |
| <a id="req003"></a>REQ003 | Product | An ingredient may itself be made from other ingredients. The parts of such an ingredient must still be declared on the pack of the product that uses it. | Regulatory lead | [DRQ001](#drq001) | [SRC003](https://www.bromley.gov.uk/leaflet/323910/3/733/d) |
| <a id="req004"></a>REQ004 | Product | Ingredients are declared heaviest first, by the weight used. Ingredients under 2%, and spice mixes where no single spice stands out, may go last. | Regulatory lead | [DRQ003](#drq003) | [SRC056](https://www.legislation.gov.uk/eur/2011/1169/annex/VII), [SRC003](https://www.bromley.gov.uk/leaflet/323910/3/733/d), [SRC004](https://library.regask.com/docs/4-labeling-requirements-78), [SRC010](https://foodlabelmaker.com/gb/regulatory-hub/fda/food-labeling-packaging/) |
| <a id="req005"></a>REQ005 | Product | The same ingredient goes into many products, and a product may be sold as it is and also used inside another. | Technical lead | [DRQ001](#drq001) · [DRQ002](#drq002) | [SRC002](https://www.gs1nz.org/assets/Resources/Services/GS1NZ_Fact-sheet-gtin-allocation-rules.-V2.pdf), [SRC003](https://www.bromley.gov.uk/leaflet/323910/3/733/d) |
| <a id="req006"></a>REQ006 | Product | When an alternative ingredient is used in place of a specified one, the change must carry through the specification, the recipe, the product information and the label. | Technical lead | [DRQ004](#drq004) | [SRC042](https://www.legislation.gov.uk/eur/2011/1169/article/8/data.htm), [SRC020](https://humanfocus.co.uk/blog/supplier-change-control-failures-during-food-substitutions/) |
| <a id="req007"></a>REQ007 | Product | Where an ingredient is itself a made product, what is inside it must still be known well enough to declare it, and where the organisation did not make it, that knowledge comes from the supplier. | Technical lead | [DRQ005](#drq005) | [SRC003](https://www.bromley.gov.uk/leaflet/323910/3/733/d), [SRC019](https://www.cleverence.com/amp/articles/business-blogs/guide-batch-tracking-5829/) |
| <a id="req008"></a>REQ008 | Identity | Variants of one product are sold in several sizes and pack formats, related to each other but identified and counted separately. | Commercial lead | [DRQ006](#drq006) · [DRQ019](#drq019) · [DRQ032](#drq032) | [SRC001](https://www.gs1uk.org/sites/default/files/The_GTIN_management_handbook.pdf), [SRC002](https://www.gs1nz.org/assets/Resources/Services/GS1NZ_Fact-sheet-gtin-allocation-rules.-V2.pdf), [SRC030](https://schema.org/ProductGroup) |
| <a id="req009"></a>REQ009 | Identity | A change to the recipe of a product makes a different product only when both tests are met. First test: the change alters the list of ingredients or an allergen statement, or moves a declared nutrition value by more than the market's tolerance allows. Second test: the business expects its customers or shoppers to tell the difference. A small change that fails the first test, such as a little less salt that stays within the tolerance, is the same product. These two tests decide changes made over time to the recipe of one product; a recipe whose ingredients or quantities differ between markets is covered by REQ058. | Regulatory lead | [DRQ006](#drq006) | [SRC065](https://gs1.org/1/gtinrules/en/rule/263/declared-formulation-or-functionality), [SRC066](https://ref.gs1.org/standards/gtin-management), [SRC001](https://www.gs1uk.org/sites/default/files/The_GTIN_management_handbook.pdf), [SRC002](https://www.gs1nz.org/assets/Resources/Services/GS1NZ_Fact-sheet-gtin-allocation-rules.-V2.pdf), [SRC011](https://www.eurofir.org/wp-admin/wp-content/uploads/2015/12/EUROFIR-RECIPE-GUIDELINE_FINAL.pdf) |
| <a id="req010"></a>REQ010 | Identity | A change to the recipe that does not make a different product is a new version of what goes into the same product, applying from a stated date. The product keeps its identity and its history. | Technical lead | [DRQ006](#drq006) | [SRC001](https://www.gs1uk.org/sites/default/files/The_GTIN_management_handbook.pdf), [SRC066](https://ref.gs1.org/standards/gtin-management), [SRC068](https://www.gs1.org/1/gtinrules/en/rule/144/specifications-vary-within-parameters) |
| <a id="req011"></a>REQ011 | Identity | An identifier issued by an outside authority, such as a trade item number, is the strongest evidence of which product something is. | Data steward | [DRQ017](#drq017) | [SRC001](https://www.gs1uk.org/sites/default/files/The_GTIN_management_handbook.pdf), [SRC002](https://www.gs1nz.org/assets/Resources/Services/GS1NZ_Fact-sheet-gtin-allocation-rules.-V2.pdf) |
| <a id="req035"></a>REQ035 | Identity | Variants of one product, which differ only in size, format or pack count, are grouped under a single logical product that is never sold itself. Each variant is identified, formulated and labelled in its own right. A product whose recipe differs in a way that makes it a different product (REQ009 and REQ058) is not grouped with the original as a variant. | Commercial lead | [DRQ006](#drq006) · [DRQ019](#drq019) · [DRQ032](#drq032) | [SRC030](https://schema.org/ProductGroup), [SRC001](https://www.gs1uk.org/sites/default/files/The_GTIN_management_handbook.pdf), [SRC002](https://www.gs1nz.org/assets/Resources/Services/GS1NZ_Fact-sheet-gtin-allocation-rules.-V2.pdf) |
| <a id="req039"></a>REQ039 | Identity | A product is intended for sale in stated markets, each a country or a wider region, from and until stated dates, and through stated trade channels such as grocery, food service or online. | Commercial lead | [DRQ023](#drq023) | [SRC035](https://gs1.eu/wp-content/uploads/2024/11/GS1inEU_Trade_Item_Implementation_Guideline_v1.5.pdf), [SRC036](https://gs1.se/en/guides/documentation/code-lists/t4452-trade-item-trade-channel-code/), [SRC037](https://gdsn.gs1-germany.de/BMSattribute?id=65) |
| <a id="req043"></a>REQ043 | Identity | A product is shown by pictures that are tied to it by its trade item number, each taken from one stated side. | Commercial lead | [DRQ027](#drq027) | [SRC038](https://ref.gs1.org/standards/product-image-specification/), [SRC001](https://www.gs1uk.org/sites/default/files/The_GTIN_management_handbook.pdf) |
| <a id="req052"></a>REQ052 | Identity | A change to the declared net content, the size, the number of units in the pack or a certification mark that matters to the buyer, put on the pack or taken off it, makes a different product, whatever the recipe. | Regulatory lead | [DRQ006](#drq006) | [SRC060](https://gs1.org/1/gtinrules/en/rule/266/declared-net-content), [SRC067](https://www.gs1.org/1/gtinrules/en/rule/139/trade-item-supplied-in-new-size), [SRC001](https://www.gs1uk.org/sites/default/files/The_GTIN_management_handbook.pdf), [SRC002](https://www.gs1nz.org/assets/Resources/Services/GS1NZ_Fact-sheet-gtin-allocation-rules.-V2.pdf) |
| <a id="req053"></a>REQ053 | Identity | Whether customers are expected to notice a change is the business's own decision, so each decision on whether a change made a different product is recorded with its reason. | Regulatory lead | [DRQ006](#drq006) | [SRC065](https://gs1.org/1/gtinrules/en/rule/263/declared-formulation-or-functionality), [SRC068](https://www.gs1.org/1/gtinrules/en/rule/144/specifications-vary-within-parameters) |
| <a id="req058"></a>REQ058 | Identity | Design reading, open until SCQ006 is answered: where the ingredients or the quantities of a product's recipe differ between two markets, the products sold in those markets are different products whether or not the two tests in REQ009 are met, because what each pack must declare about the ingredients, their order or their quantities then differs. A difference only in how the same recipe is declared, such as allergen names, nutrition units or label language, does not make a different product. The sources give the identity rules and do not state this market rule. | Regulatory lead | [DRQ006](#drq006) | [SRC065](https://gs1.org/1/gtinrules/en/rule/263/declared-formulation-or-functionality), [SRC066](https://ref.gs1.org/standards/gtin-management) |
| <a id="req022"></a>REQ022 | Specification | An ingredient or product must meet a stated specification, and what it must be changes over time. | Quality manager | [DRQ011](#drq011) | [SRC026](https://ascfoodsafety.com/?p=39508), [SRC015](https://www.bsigroup.com/globalassets/localfiles/vi-vn/news/CE%20Marking/bsi_supplier_management_food_assessment_a4_brochure_en_in_092019_web.pdf) |
| <a id="req023"></a>REQ023 | Specification | What a supplier says an ingredient is must be comparable with what the organisation specified, including whether it is what it claims to be. | Quality manager | [DRQ012](#drq012) | [SRC026](https://ascfoodsafety.com/?p=39508), [SRC016](https://www.nsf.org/za/en/training/series/brcgs-vulnerability-assessment-for-food-fraud) |
| <a id="req012"></a>REQ012 | Declaration | In the European Union every pre-packed product must carry a defined set of information: its name, its ingredients, the allergens among them, the quantity of certain ingredients, the net quantity, a date mark, storage and use conditions, the responsible business and its address and, where the market requires it, the country of origin. Other markets set lists of their own (REQ054). | Regulatory lead | [DRQ007](#drq007) | [SRC006](https://teagasc.ie/wp-content/uploads/media/website/rural-economy/rural-development/diversification/5-Pre-Packaged-Food-Labels.pdf), [SRC007](https://gimb.public.lu/en/gesond-iessen/bien-manger/etiquettage-nutritionnel.html) |
| <a id="req013"></a>REQ013 | Declaration | An allergen is declared by the food it comes from, including when it arrives inside another ingredient. | Quality manager | [DRQ008](#drq008) | [SRC008](https://www.hoganlovells.com/en/publications/fda-releases-draft-compliance-policy-guide-for-major-food-allergen-labeling-and-cross-contact), [SRC009](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cpg-sec-555250-statement-policy-labeling-and-preventing-cross-contact-common-food-allergens), [SRC027](https://www.legislation.gov.uk/eur/2011/1169/annex/II), [SRC028](https://www.fda.gov/food/food-allergensgluten-free-guidance-documents-regulatory-information/frequently-asked-questions-food-allergen-labeling-guidance-industry), [SRC029](https://www.canr.msu.edu/news/the-faster-act-sesame-as-major-food-allergen) |
| <a id="req014"></a>REQ014 | Declaration | Nutrition must be declared, and the values may come from analysis of the product, from calculation from the ingredients used, or from accepted published data. | Regulatory lead | [DRQ009](#drq009) | [SRC005](https://library.regask.com/docs/4-labeling-requirements-49), [SRC011](https://www.eurofir.org/wp-admin/wp-content/uploads/2015/12/EUROFIR-RECIPE-GUIDELINE_FINAL.pdf) |
| <a id="req015"></a>REQ015 | Declaration | Working nutrition out from the ingredients has to allow for the edible part of each, for weight change in preparation and for nutrients lost or gained. | Technical lead | [DRQ009](#drq009) | [SRC011](https://www.eurofir.org/wp-admin/wp-content/uploads/2015/12/EUROFIR-RECIPE-GUIDELINE_FINAL.pdf) |
| <a id="req016"></a>REQ016 | Declaration | Declared values are averages and are allowed to vary within stated tolerances. | Regulatory lead | [DRQ009](#drq009) | [SRC011](https://www.eurofir.org/wp-admin/wp-content/uploads/2015/12/EUROFIR-RECIPE-GUIDELINE_FINAL.pdf) |
| <a id="req017"></a>REQ017 | Declaration | A claim about a product may only be made where stated conditions are met, and making it obliges the label to carry the figure behind it. | Regulatory lead | [DRQ010](#drq010) | [SRC057](https://www.legislation.gov.uk/eur/2006/1924/chapter/III), [SRC058](https://legislation.gov.uk/eur/2006/1924/article/7/data.xht), [SRC059](https://www.law.cornell.edu/cfr/text/21/101.13) |
| <a id="req018"></a>REQ018 | Declaration | A claim that compares a product with others states the difference, and the comparison is made with foods of the same category, taking account of a range of foods of that category. The comparison may be with one named product or with a range of foods. | Regulatory lead | [DRQ010](#drq010) | [SRC057](https://www.legislation.gov.uk/eur/2006/1924/chapter/III), [SRC059](https://www.law.cornell.edu/cfr/text/21/101.13) |
| <a id="req019"></a>REQ019 | Declaration | A product must not carry information that misleads the buyer or suggests it has medicinal properties. | Regulatory lead | [DRQ010](#drq010) | [SRC007](https://gimb.public.lu/en/gesond-iessen/bien-manger/etiquettage-nutritionnel.html) |
| <a id="req020"></a>REQ020 | Declaration | Which rules a product must follow depends on the market it is sold in. | Regulatory lead | [DRQ007](#drq007) | [SRC007](https://gimb.public.lu/en/gesond-iessen/bien-manger/etiquettage-nutritionnel.html), [SRC010](https://foodlabelmaker.com/gb/regulatory-hub/fda/food-labeling-packaging/), [SRC027](https://www.legislation.gov.uk/eur/2011/1169/annex/II), [SRC028](https://www.fda.gov/food/food-allergensgluten-free-guidance-documents-regulatory-information/frequently-asked-questions-food-allergen-labeling-guidance-industry), [SRC039](https://www.gov.uk/government/publications/allergen-labelling-for-food-manufacturers/allergen-labelling-for-food-manufacturers) |
| <a id="req021"></a>REQ021 | Declaration | Where a country of origin is declared on pack, the organisation must be able to show where the ingredient or product comes from. | Regulatory lead | [DRQ018](#drq018) | [SRC006](https://teagasc.ie/wp-content/uploads/media/website/rural-economy/rural-development/diversification/5-Pre-Packaged-Food-Labels.pdf) |
| <a id="req040"></a>REQ040 | Declaration | In the United Kingdom pre-packed food must declare the same fourteen allergens as the European Union. Great Britain applies rules of its own and Northern Ireland applies the European Union regulation. A product sold in several markets declares the allergens of each. | Regulatory lead | [DRQ024](#drq024) | [SRC039](https://www.gov.uk/government/publications/allergen-labelling-for-food-manufacturers/allergen-labelling-for-food-manufacturers), [SRC027](https://www.legislation.gov.uk/eur/2011/1169/annex/II), [SRC028](https://www.fda.gov/food/food-allergensgluten-free-guidance-documents-regulatory-information/frequently-asked-questions-food-allergen-labeling-guidance-industry), [SRC049](https://www.gov.uk/government/publications/food-allergen-labelling-and-information-requirements-technical-guidance/food-allergen-labelling-and-information-requirements-technical-guidance) |
| <a id="req041"></a>REQ041 | Declaration | The language of the mandatory label information is decided by the country in which the food is sold. | Regulatory lead | [DRQ007](#drq007) · [DRQ025](#drq025) | [SRC041](https://food.ec.europa.eu/food-safety/labelling-and-nutrition/food-information-consumers-legislation/language-and-presentation-food-information_en) |
| <a id="req042"></a>REQ042 | Declaration | The business named on a pack as responsible is the one the food is marketed under or, where that business is not established in the market, the importer, so it can differ from one market to another. | Regulatory lead | [DRQ007](#drq007) · [DRQ026](#drq026) | [SRC042](https://www.legislation.gov.uk/eur/2011/1169/article/8/data.htm) |
| <a id="req045"></a>REQ045 | Declaration | An allergen may be declared in two ways: as an allergen the food contains, or as an allergen that may be present through cross-contact that cannot be avoided. A statement that an allergen may be present is voluntary, is used only where the risk cannot be controlled, and is not used for an allergen that is also declared as contained or claimed as absent. | Regulatory lead | [DRQ029](#drq029) | [SRC028](https://www.fda.gov/food/food-allergensgluten-free-guidance-documents-regulatory-information/frequently-asked-questions-food-allergen-labeling-guidance-industry), [SRC043](https://www.fda.gov/food/food-labeling-nutrition/food-allergies), [SRC044](https://www.gov.uk/government/publications/precautionary-allergen-labelling/precautionary-allergen-labelling), [SRC045](https://www.fao.org/newsroom/story/no-more-going-nuts-on-food-allergen-labelling/en) |
| <a id="req047"></a>REQ047 | Declaration | The lists of allergens differ from market to market and group foods differently: the European Union names cereals containing gluten where the United States names wheat, and names celery, mustard, lupin, molluscs and sulphites that the United States list does not. A food named in two markets must still be recognisable as the same food. | Regulatory lead | [DRQ031](#drq031) | [SRC027](https://www.legislation.gov.uk/eur/2011/1169/annex/II), [SRC028](https://www.fda.gov/food/food-allergensgluten-free-guidance-documents-regulatory-information/frequently-asked-questions-food-allergen-labeling-guidance-industry), [SRC039](https://www.gov.uk/government/publications/allergen-labelling-for-food-manufacturers/allergen-labelling-for-food-manufacturers) |
| <a id="req048"></a>REQ048 | Declaration | In law a claim is one of three kinds: about the nutrition of the food, about a relationship between the food and health, or about reducing the risk of a disease. Two more kinds are kept apart because each has conditions of its own: a comparison with another food, which must state the difference, and a statement that the food is free of a substance, which must meet a stated limit. The kind decides what the claim must meet. | Regulatory lead | [DRQ033](#drq033) | [SRC050](https://legislation.gov.uk/eur/2006/1924/article/2/data.htm), [SRC053](https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/label-claims-food-dietary-supplements), [SRC073](https://www.legislation.gov.uk/eur/2014/828/data.html), [SRC074](https://www.fda.gov/food/allergens/questions-and-answers-gluten-free-food-labeling-final-rule) |
| <a id="req049"></a>REQ049 | Declaration | In the European Union and the United Kingdom a health claim may only be made where it is authorised and on the register of authorised claims, and under the conditions of that authorisation. | Regulatory lead | [DRQ033](#drq033) | [SRC051](https://www.legislation.gov.uk/eur/2006/1924/chapter/IV), [SRC052](https://www.gov.uk/government/publications/nutrition-and-health-claims-from-1-january-2021) |
| <a id="req050"></a>REQ050 | Declaration | In the United States a claim that a food may reduce the risk of a disease must be authorised by the United States Food and Drug Administration (FDA). A claim about how a nutrient affects the structure or function of the body is not authorised in advance and cannot be a claim about a disease. | Regulatory lead | [DRQ033](#drq033) | [SRC054](https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/structurefunction-claims), [SRC055](https://www.fda.gov/food/food-labeling-nutrition/authorized-health-claims-meet-significant-scientific-agreement-ssa-standard) |
| <a id="req051"></a>REQ051 | Declaration | A health claim must be accompanied by statements: the value of a varied diet and healthy lifestyle, the amount and pattern of consumption needed, a note to those who should avoid the food, and a warning where excess could be a risk. A claim of reduced disease risk must also say that the disease has several risk factors. | Regulatory lead | [DRQ033](#drq033) | [SRC051](https://www.legislation.gov.uk/eur/2006/1924/chapter/IV) |
| <a id="req054"></a>REQ054 | Declaration | The items a pre-packed food must show on its pack are set for each market and are not the same in each. The European Union names twelve: the name of the food, the list of ingredients, the allergens, the quantity of certain ingredients, the net quantity, a date mark, storage conditions or conditions of use, the name and address of the business, the country of origin where required, instructions for use where the food is hard to use without them, the alcoholic strength of drinks above 1.2%, and a nutrition declaration. Great Britain keeps the substance of the same regulation in its own retained law, and Northern Ireland applies it directly. The United States names, among others, the identity of the food, its ingredients, the business, the net quantity and the nutrition facts, and requires a date mark only for infant formula. | Regulatory lead | [DRQ007](#drq007) | [SRC046](https://www.legislation.gov.uk/eur/2011/1169/chapter/IV/adopted), [SRC071](https://www.law.cornell.edu/cfr/text/21/part-101/subpart-A), [SRC072](https://www.fda.gov/news-events/fda-voices-perspectives-fda-leadership-and-experts/working-food-industry-reduce-confusion-over-date-labels/) |
| <a id="req055"></a>REQ055 | Declaration | The nutrients a nutrition declaration must show, and the quantity they are stated for, differ by market. The European Union and the United Kingdom require energy, fat, saturates, carbohydrate, sugars, protein and salt, per 100 g or 100 ml, and allow others. The United States requires calories, total and saturated fat, trans fat, cholesterol, sodium, total carbohydrate, fibre, total sugars and added sugars, protein, vitamin D, calcium, iron and potassium, per serving. | Regulatory lead | [DRQ009](#drq009) | [SRC069](https://www.legislation.gov.uk/eur/2011/1169/chapter/IV/section/3/data.html), [SRC070](https://www.law.cornell.edu/cfr/text/21/101.9), [SRC005](https://library.regask.com/docs/4-labeling-requirements-49) |
| <a id="req056"></a>REQ056 | Declaration | A claim that a food is free of a substance may be made only where the food meets the limit the market sets. For gluten the limit is no more than 20 mg/kg of gluten in the European Union, the United Kingdom and the United States. | Regulatory lead | [DRQ010](#drq010) · [DRQ033](#drq033) | [SRC073](https://www.legislation.gov.uk/eur/2014/828/data.html), [SRC074](https://www.fda.gov/food/allergens/questions-and-answers-gluten-free-food-labeling-final-rule) |
| <a id="req057"></a>REQ057 | Declaration | In the United States the added sugars a food declares are the sugars put in during processing or packaged as such, such as sugar, syrups, honey and juice concentrated beyond its own sugar. Sugars that are naturally in the food, such as milk sugar, are counted in the total sugars only. Some juice concentrate is not counted as added sugars, according to how the finished product uses it. Where a food holds both natural and put-in sugars, the manufacturer keeps records to verify the amount declared. | Regulatory lead | [DRQ009](#drq009) · [DRQ034](#drq034) | [SRC070](https://www.law.cornell.edu/cfr/text/21/101.9) |
| <a id="req059"></a>REQ059 | Declaration | A food may be described as having no added sugars only where no sugar has been put into it during making or packing and none of its ingredients brings sugar in, such as jam, jelly or concentrated fruit juice. In the United States the food it resembles must normally contain added sugars. In the European Union and the United Kingdom the test is that it contains no sweetening sugars and no other food used for its sweetening properties. | Regulatory lead | [DRQ034](#drq034) | [SRC075](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-101/subpart-D/section-101.60), [SRC076](https://www.legislation.gov.uk/eur/2006/1924/annex), [SRC070](https://www.law.cornell.edu/cfr/text/21/101.9) |
| <a id="req060"></a>REQ060 | Declaration | In the European Union and the United Kingdom a food carries a statement because of what is in it:<br>• 'with sweetener(s)' beside its name where it holds a sweetener, and 'with sugar(s) and sweetener(s)' where sugars are put in as well;<br>• a statement that it is a source of phenylalanine where it holds aspartame;<br>• a warning of laxative effects where more than a tenth of it is polyols;<br>• 'contains liquorice', with a stronger warning at higher levels;<br>• a caffeine warning for drinks above 150 mg/l and for other food with caffeine put in for a physiological purpose;<br>• a statement, an amount and warnings where plant sterols or stanols are put in;<br>• and 'packaged in a protective atmosphere' where a packaging gas is used. | Regulatory lead | [DRQ034](#drq034) | [SRC077](https://www.legislation.gov.uk/eur/2011/1169/annex/III) |
| <a id="req061"></a>REQ061 | Declaration | In the United States a food that holds aspartame must carry the statement 'Phenylketonurics: contains phenylalanine', in bold type on a contrasting background, on the front of the pack or its information panel. | Regulatory lead | [DRQ034](#drq034) | [SRC078](https://www.law.cornell.edu/cfr/text/21/172.804) |
| <a id="req024"></a>REQ024 | Shelf life | How long a product lasts depends on how it is stored, and is limited by whichever is shorter of its safe life and its quality life. | Quality manager | [DRQ013](#drq013) | [SRC023](https://efsa.europa.eu/en/efsajournal/pub/6306), [SRC025](https://cdnmedia.eurofins.com/european-west/media/jtgbfkxv/eurofins-determining-shelf-life-ftuki102.pdf) |
| <a id="req025"></a>REQ025 | Shelf life | A shelf life is held for ingredients and part-made goods as well as for finished products, because the shelf life of a finished product cannot exceed that of its shortest-lived ingredient unless processing extends it. | Quality manager | [DRQ013](#drq013) | [SRC061](https://www.foodstandards.gov.scot/downloads/Shelf-life_guidance_2025.pdf), [SRC024](https://www.fdfscotland.org.uk/globalassets/resources/publications/guidance/shelf-life-guidance.pdf) |
| <a id="req026"></a>REQ026 | Shelf life | Where a market requires a date mark, the product carries one: use-by where the food could soon become unsafe, best-before where it only loses quality, and the business labelling it decides which. An ingredient, or a product sold where no date mark is required, may have a shelf life and carry none. | Regulatory lead | [DRQ013](#drq013) | [SRC022](https://www.fsai.ie/Business-Advice/Running-a-Food-Business/Food-Safety-and-Hygiene/Shelf-life/Shelf-life-Best-before-and-Use-by-Dates), [SRC006](https://teagasc.ie/wp-content/uploads/media/website/rural-economy/rural-development/diversification/5-Pre-Packaged-Food-Labels.pdf) |
| <a id="req046"></a>REQ046 | Shelf life | Where a food needs special storage conditions, such as being kept refrigerated or within a stated range of temperature, the pack states them. | Regulatory lead | [DRQ030](#drq030) | [SRC046](https://www.legislation.gov.uk/eur/2011/1169/chapter/IV/adopted), [SRC047](https://www.fsai.ie/getmedia/21d61e0e-f402-4ce5-a683-0d42b8044529/Information-regulation-Commission-qanda.pdf), [SRC048](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-labeling-foods-need-refrigeration-consumers) |
| <a id="req027"></a>REQ027 | Sourcing | An ingredient may be bought from several authorised suppliers, and an authorisation may lapse or be suspended. | Procurement lead | [DRQ014](#drq014) | [SRC015](https://www.bsigroup.com/globalassets/localfiles/vi-vn/news/CE%20Marking/bsi_supplier_management_food_assessment_a4_brochure_en_in_092019_web.pdf), [SRC018](https://www.salsafood.co.uk/news/add0d885-6016-4280-9ce9-820cc152bc39-354) |
| <a id="req028"></a>REQ028 | Sourcing | A documented programme of authorising suppliers must cover every ingredient and every packaging item that goes into a finished product. | Procurement lead | [DRQ014](#drq014) | [SRC015](https://www.bsigroup.com/globalassets/localfiles/vi-vn/news/CE%20Marking/bsi_supplier_management_food_assessment_a4_brochure_en_in_092019_web.pdf) |
| <a id="req029"></a>REQ029 | Sourcing | Every ingredient must be assessed for how likely it is to be tampered with or swapped for something cheaper. | Quality manager | [DRQ015](#drq015) | [SRC016](https://www.nsf.org/za/en/training/series/brcgs-vulnerability-assessment-for-food-fraud), [SRC017](https://www.highspeedtraining.co.uk/hub/food-vulnerability-assessment-checklist/) |
| <a id="req030"></a>REQ030 | Sourcing | Where an ingredient is found to be at particular risk, extra checks must be put in place for it. | Quality manager | [DRQ015](#drq015) | [SRC017](https://www.highspeedtraining.co.uk/hub/food-vulnerability-assessment-checklist/), [SRC016](https://www.nsf.org/za/en/training/series/brcgs-vulnerability-assessment-for-food-fraud) |
| <a id="req031"></a>REQ031 | Sourcing | A supplier states properties of what it has supplied, and the organisation may or may not check each statement. | Quality manager | [DRQ012](#drq012) | [SRC042](https://www.legislation.gov.uk/eur/2011/1169/article/8/data.htm), [SRC063](https://www.law.cornell.edu/cfr/text/21/117.415), [SRC026](https://ascfoodsafety.com/?p=39508), [SRC019](https://www.cleverence.com/amp/articles/business-blogs/guide-batch-tracking-5829/) |
| <a id="req032"></a>REQ032 | Sourcing | A supplier must tell the organisation of changes in an ingredient's composition that could affect its safety, packaging, design or processing. The organisation also needs to learn of any change to the ingredient's declared contents, allergens, shelf life or nutrition. | Procurement lead | [DRQ012](#drq012) | [SRC064](https://www.sqfi.com/the-sqf-code/choose-your-code/library-of-codes/food-manufacturing), [SRC021](https://www.ifsqn.com/forum/index.php/topic/50089-sqf-2324-supplier-notification-of-product-composition-changes/), [SRC020](https://humanfocus.co.uk/blog/supplier-change-control-failures-during-food-substitutions/) |
| <a id="req033"></a>REQ033 | Sourcing | A product's certification comes from a named body, is valid for a set period, and can be revoked. | Quality manager | [DRQ016](#drq016) | [SRC001](https://www.gs1uk.org/sites/default/files/The_GTIN_management_handbook.pdf), [SRC015](https://www.bsigroup.com/globalassets/localfiles/vi-vn/news/CE%20Marking/bsi_supplier_management_food_assessment_a4_brochure_en_in_092019_web.pdf) |

## 4 Data Requirements

### 4.1 Terms

The requirements use these terms. Each is given its meaning once here, with the requirements and data requirements that rest on it and how the design holds it: as an area, a role, a relationship, a concept, an attribute or a value in a list.

| ID | Term | What it means | Defined by | Data requirements | Held in the design as |
|---|---|---|---|---|---|
| TRM001 | **Product** | Anything the organisation sells, or buys in order to make something it sells. It also covers a part-made good the organisation makes and uses itself, and a logical product that groups variants. A product can be a finished good, an ingredient or a packaging item. | [REQ001](#req001) | [DRQ001](#drq001) | area: [Products](#dom001)<br>concept: [Product](#sbj001) |
| TRM002 | **Formulation, also called the recipe** | The list of what goes into a product and how much of each. It is not the steps of making the product. | [REQ002](#req002) | [DRQ001](#drq001) · [DRQ003](#drq003) | relationship: [Product Composition](#rel001)<br>concept: [Product Formulation Versions](#sbj003) |
| TRM003 | **Formulation version** | One version of a product's formulation, with the date it applies from. A change to a recipe that does not make a different product is a new version. | [REQ009](#req009) | [DRQ001](#drq001) · [DRQ006](#drq006) | concept: [Product Formulation Versions](#sbj003)<br>attribute: [Product Composition Formulation Version](#atr003) |
| TRM004 | **Ingredient** | A product while it goes into another product, or may go into one. A packaging item that goes into a product counts as an ingredient. | [REQ001](#req001) · [REQ005](#req005) | [DRQ001](#drq001) · [DRQ002](#drq002) | role: [Ingredient](#rol002)<br>relationship: [Product Composition](#rel001) |
| TRM005 | **Made product** | A product while the organisation makes it from other products. | [REQ001](#req001) | [DRQ001](#drq001) | role: [Made Product](#rol001)<br>relationship: [Product Composition](#rel001) |
| TRM006 | **Variant** | A product that is one size, format or pack count of a logical product. A variant is sold and counted on its own. | [REQ035](#req035) | [DRQ006](#drq006) · [DRQ019](#drq019) | role: [Variant](#rol003)<br>relationship: [Product Variants](#rel002) |
| TRM007 | **Logical product** | A product that stands for a group of variants. It holds only its name, its identifiers and its kind, is never made, bought or sold itself, and exists only where there are variants to group. | [REQ035](#req035) | [DRQ006](#drq006) · [DRQ019](#drq019) | role: [Logical Product](#rol004)<br>relationship: [Product Variants](#rel002) |
| TRM008 | **Logical and Local kind** | The kind recorded for a product that groups variants or is one: Logical for the grouping, Local for a variant that can be sold. A product with no variants has no kind. | [REQ035](#req035) | [DRQ032](#drq032) | concept: [Product CPG Definition](#sbj022)<br>attribute: [Product CPG Definition CPG Product Type](#atr098)<br>list of values: [Kinds of consumer goods product](#lkp019) |
| TRM009 | **A different product** | A product whose identity differs from another's, so that it needs its own identifier and formulation. A change of net content, size, pack count or a certification mark that matters to the buyer, a recipe whose ingredients or quantities differ between markets (the design's reading, open: SCQ006), or a recipe change that passes both tests, makes one. | [REQ009](#req009) · [REQ052](#req052) · [REQ053](#req053) · [REQ058](#req058) | [DRQ006](#drq006) | concept: [Product Identity Changes](#sbj012)<br>attribute: [Product Identity Changes Made New Product](#atr063)<br>attribute: [Product Identity Changes Altered Declared Information](#atr100)<br>attribute: [Product Identity Changes Customers Expected To Notice](#atr101)<br>concept: [Product Identifiers](#sbj002) |
| TRM010 | **Tolerance** | How far a declared value is allowed to differ from the true value and still be correct. | [REQ016](#req016) | [DRQ009](#drq009) | attribute: [Product Nutrition Values Tolerance](#atr040) |
| TRM011 | **Market** | A country, or a wider region of the world, in which a product is intended to be sold, with the dates it is sold there. | [REQ039](#req039) | [DRQ023](#drq023) | concept: [Product Markets](#sbj019)<br>list of values: [Country codes](#lkp010)<br>list of values: [Wider markets](#lkp012) |
| TRM012 | **Sales channel** | The kind of trade a product is sold through in a market, such as grocery, food service or online. It is not a named customer. | [REQ039](#req039) | [DRQ023](#drq023) | concept: [Product Channels](#sbj020)<br>list of values: [Sales channels](#lkp013) |
| TRM013 | **Label item** | Something a pack prints or must print in a market, such as the name of the food or the date mark, with whether the market requires it. | [REQ054](#req054) | [DRQ007](#drq007) · [DRQ025](#drq025) | concept: [Product Label Items](#sbj007)<br>list of values: [Label items](#lkp004)<br>attribute: [Product Label Items Required](#atr105) |
| TRM014 | **Allergen** | A food that causes allergies, as each market's list names it. A product contains it or only may have it present. | [REQ040](#req040) · [REQ045](#req045) · [REQ047](#req047) | [DRQ008](#drq008) · [DRQ029](#drq029) · [DRQ031](#drq031) | concept: [Product Allergens And Substances](#sbj005)<br>list of values: [Allergens and other substances by market](#lkp001)<br>list of values: [Universal allergens](#lkp017)<br>list of values: [Whether an allergen or substance is contained or may be present](#lkp018) |
| TRM015 | **Nutrition value** | The amount of a nutrient or of energy that a pack declares, for a stated amount of food, with how the value was arrived at. | [REQ014](#req014) · [REQ055](#req055) | [DRQ009](#drq009) | concept: [Product Nutrition Values](#sbj006)<br>list of values: [Nutrients](#lkp003)<br>list of values: [How a nutrition value was arrived at](#lkp002) |
| TRM016 | **Added sugars** | The sugars put into a food during making or packaged as such, within the total sugars. Sugars naturally in the food are not part of them. The United States defines them for its nutrition label; the European Union and the United Kingdom use them to decide the wording that names sugars and sweeteners and whether a pack may claim to have none. Whether a product or ingredient has any is held as a substance, like an allergen, and how much is a nutrition value. | [REQ057](#req057) · [REQ059](#req059) | [DRQ009](#drq009) · [DRQ034](#drq034) | concept: [Product Allergens And Substances](#sbj005)<br>list of values: [Allergens and other substances by market](#lkp001)<br>list of values: [Nutrients](#lkp003)<br>concept: [Product Nutrition Values](#sbj006) |
| TRM017 | **Claim and its kind** | A statement on a pack about the food, of one of five kinds: about what it contains, a comparison, a relationship to health, a lower risk of disease, or the absence of a substance. | [REQ017](#req017) · [REQ018](#req018) · [REQ048](#req048) · [REQ056](#req056) | [DRQ010](#drq010) · [DRQ033](#drq033) | concept: [Product Claims](#sbj008)<br>list of values: [Kinds of claim](#lkp006) |
| TRM018 | **Claiming product and comparator** | The product whose pack makes a comparison claim, and the product the claim is measured against. | [REQ018](#req018) | [DRQ010](#drq010) | role: [Claiming Product](#rol007)<br>role: [Comparator](#rol008)<br>relationship: [Product Claim Comparators](#rel004) |
| TRM019 | **Authorised supplier** | An organisation cleared to supply a particular ingredient or packaging item, for a stated period. | [REQ027](#req027) · [REQ028](#req028) | [DRQ014](#drq014) | role: [Authorised Supplier](#rol010)<br>relationship: [Product Authorised Sources](#rel005) |
| TRM020 | **Certification** | A statement by another party, held by a product for a stated period, that the product meets a scheme's standard. It can be revoked. | [REQ033](#req033) | [DRQ016](#drq016) | role: [Certification Holder](#rol011)<br>role: [Certifying Body](#rol012)<br>relationship: [Product Certifications](#rel006) |
| TRM021 | **Responsible business** | The business a pack names as answerable for the product in a market: the business it is marketed under or, where that is not established in the market, the importer. | [REQ042](#req042) | [DRQ026](#drq026) | role: [Labelled Product](#rol013)<br>role: [Responsible Business](#rol014)<br>relationship: [Product Responsible Businesses](#rel007) |
| TRM022 | **Declared properties** | What a supplier's document states about what it supplied, with who issued it and whether the organisation checked each statement. | [REQ023](#req023) · [REQ031](#req031) | [DRQ012](#drq012) | role: [Declaring Document](#rol016)<br>role: [Issued Document](#rol017)<br>role: [Issuing Organisation](#rol018)<br>concept: [Document Declarations](#sbj017)<br>relationship: [Document Product Declarations](#rel008)<br>relationship: [Document Issuers](#rel009) |
| TRM023 | **Shelf life and date mark** | How long a product lasts under a storage condition, and the kind of date the pack shows for it, a use-by or a best-before date. | [REQ024](#req024) · [REQ026](#req026) | [DRQ013](#drq013) | concept: [Product Shelf Lives](#sbj009)<br>list of values: [Date marks](#lkp005) |
| TRM024 | **Net quantity** | How much food is in the pack, as the pack states it. | [REQ052](#req052) | [DRQ007](#drq007) | attribute: [Product CPG Definition Net Quantity](#atr019) |
| TRM025 | **Flagged substance** | Something in a food, other than an allergen, whose presence a market asks the pack to flag, such as added sugars, a sweetener, aspartame, polyols, liquorice, caffeine, plant sterols or a protective gas. A product contains it, and only an allergen can be recorded as merely possibly present. The wording the pack carries is given in the meaning of its list value. | [REQ059](#req059) · [REQ060](#req060) · [REQ061](#req061) | [DRQ034](#drq034) | concept: [Product Allergens And Substances](#sbj005)<br>list of values: [Allergens and other substances by market](#lkp001)<br>list of values: [Whether an allergen or substance is contained or may be present](#lkp018) |

### 4.2 Data requirements

What the business must keep, the questions it must be able to answer, and the mistakes the design guards against. *When* says whether the answer is needed for today only, or as at any date including today. Each rule in the column headed Rule the design keeps is marked Built in, where the structure itself prevents the breach (a fact that must be given, or how many of a concept may sit under another, 5.5), or Kept by people, where the people who keep the data uphold it, such as one picture for each side of a product in a period. Where an answer is needed for a past date, the facts behind it are held with the date they apply from and, where there is one, the date they apply to. Each row links back to the requirements it serves.

| ID | The business must keep | It must be able to answer | When | Mistakes it guards against | Rule the design keeps | Requirements |
|---|---|---|---|---|---|---|
| <a id="drq001"></a>DRQ001 | Every line of a product's formulation: the product, the ingredient or packaging item, and how much of it is used<br>Which version of the formulation each line belongs to<br>The amount of the product that the quantities of a formulation version are stated for | What goes into this product, and what is inside each of those ingredients? | As at any date, including today | A product that ends up containing itself, however many steps away<br>A formulation put together from lines that belong to two different versions | Kept by people: A product cannot be listed as an ingredient of itself, directly or through other products: the arrangement between a product and what it is made from is not allowed to loop back on itself.<br>Built in: Every line of a formulation carries the one version number it belongs to. | [REQ001](#req001) · [REQ002](#req002) · [REQ003](#req003) · [REQ005](#req005) |
| <a id="drq002"></a>DRQ002 | The same information, read starting from an ingredient | Which products contain this ingredient, by any route? | Today only | — | — | [REQ005](#req005) |
| <a id="drq003"></a>DRQ003 | How much of each ingredient is used, and whether it may go at the end of the list | In what order must this product's ingredients be declared, and which may go at the end? | As at any date, including today | — | — | [REQ004](#req004) |
| <a id="drq004"></a>DRQ004 | Which alternatives may stand in for an ingredient, the conditions for using each, and what using it changes on the label | Which alternatives are permitted for this ingredient, and what does using one change on the label? | As at any date, including today | An alternative recorded without saying what it changes on the label | Built in: Every permitted alternative must state what using it changes on the label. | [REQ006](#req006) |
| <a id="drq005"></a>DRQ005 | Where an ingredient is bought in already made, who supplies it and what the supplier says is inside it | Which of our products rest on an ingredient whose contents only the supplier can declare? | Today only | — | — | [REQ007](#req007) |
| <a id="drq006"></a>DRQ006 | Each size, format and pack count as its own product, linked to its logical product, with what makes it differ<br>Each change to a product, whether it made a different product or a new version of the same one<br>For each change, whether it altered the list of ingredients or an allergen statement, or moved a declared nutrition value beyond the market's tolerance, whether customers were expected to notice, and the reason | Which packs of this product exist, and did this change make a different product?<br>Why was a change to a product treated as a different product, or as the same one? | As at any date, including today | — | — | [REQ008](#req008) · [REQ009](#req009) · [REQ010](#req010) · [REQ035](#req035) · [REQ052](#req052) · [REQ053](#req053) · [REQ058](#req058) |
| <a id="drq007"></a>DRQ007 | Every item that a market requires, or a product carries, on the pack for a product in that market, whether the market requires it, the provision it comes from, and what the pack says<br>The business named on the pack as answerable for the product | What does each market require this pack to show, is everything it requires present, and what does each item say? | As at any date, including today | A label item recorded for a market the product is not sold in | Built in: Every label item belongs to a market the product is sold in. | [REQ012](#req012) · [REQ020](#req020) · [REQ041](#req041) · [REQ042](#req042) · [REQ054](#req054) |
| <a id="drq008"></a>DRQ008 | Each allergen an ingredient carries, named by the food it comes from and by the market whose list it belongs to<br>Each allergen a product declares in a market, and whether it is contained or only may be present | Which allergens does each ingredient of this product carry, and does the product's declaration in each market include them? | As at any date, including today | A product declared free of an allergen one of its ingredients carries | Kept by people: The allergens a product declares are entered for each market. The design lists the allergens each of its ingredients carries, so an allergen that the declaration leaves off can be seen. | [REQ013](#req013) |
| <a id="drq009"></a>DRQ009 | Each nutrition value shown on pack, the amount and unit it is stated for, the unit the value itself is stated in, how it was arrived at, and how far it may vary<br>For a calculated value, the allowance made for the edible part, for weight change in preparation and for nutrient loss<br>For a United States declaration, how much of the sugars are added sugars, for each product and ingredient<br>The market a declaration is made for, where a value is stated for a market | What are this product's nutrition values, how was each arrived at, and how far may each vary?<br>Which nutrients has this product declared for each market?<br>How much of this product's sugars are added sugars? | As at any date, including today | A nutrition value shown without saying how it was arrived at | Built in: Every nutrition value must say how it was arrived at. | [REQ014](#req014) · [REQ015](#req015) · [REQ016](#req016) · [REQ055](#req055) · [REQ057](#req057) |
| <a id="drq010"></a>DRQ010 | Each claim made, the market it is made in, the nutrient and condition it rests on, and what it is compared with where it compares: a named product, or a range of foods | Which claims does this pack make, and what does each rest on? | As at any date, including today | A claim made without the condition it rests on being stated | Built in: Every claim must state the condition it rests on. | [REQ017](#req017) · [REQ018](#req018) · [REQ019](#req019) · [REQ056](#req056) |
| <a id="drq011"></a>DRQ011 | Each version of what a product or ingredient must be, with its limits | What must this ingredient be, and what did it have to be on a past date? | As at any date, including today | — | — | [REQ022](#req022) |
| <a id="drq012"></a>DRQ012 | What a supplier's document says about what it supplied, who issued it and when, and for each statement whether the organisation checked it | Which of this ingredient's stated properties did we check, and which did we take on the supplier's word?<br>Which supplier documents about an ingredient are newer than the formulation of a product that uses it? | As at any date, including today | A supplier's statement shown as though the organisation had checked it | Built in: Every statement a supplier makes must say whether the organisation checked it. | [REQ023](#req023) · [REQ031](#req031) · [REQ032](#req032) |
| <a id="drq013"></a>DRQ013 | How long a product, ingredient or part-made good lasts under each storage condition, and which date mark it carries | How long does this last under each storage condition, and which date mark does it carry? | As at any date, including today | — | — | [REQ024](#req024) · [REQ025](#req025) · [REQ026](#req026) |
| <a id="drq014"></a>DRQ014 | Each supplier authorised for each ingredient or packaging item, under which programme, and for what period | Which suppliers may supply this ingredient today, and which could on a past date?<br>Which ingredients and packaging items have no authorised supplier? | As at any date, including today | An authorisation treated as current after it has lapsed | Kept by people: the end date of a supplier authorisation is entered when it lapses, so a lapsed authorisation is never treated as current. | [REQ027](#req027) · [REQ028](#req028) |
| <a id="drq015"></a>DRQ015 | Each ingredient's fraud-risk assessment, what it found, and the extra checks it calls for | Which ingredients are most at risk of fraud, and what is in place for them? | As at any date, including today | — | — | [REQ029](#req029) · [REQ030](#req030) |
| <a id="drq016"></a>DRQ016 | Each certification a product holds, who granted it, and the period it is valid for | Which certifications does this product hold, from whom, and are they still valid? | As at any date, including today | A certification shown as current after it has lapsed | Kept by people: the end date of a certification, or the date it was revoked, is entered when it happens, so a lapsed or revoked certification is never shown as current. | [REQ033](#req033) |
| <a id="drq017"></a>DRQ017 | The identifiers a product carries, who issued each | Which product is this, whatever identifier the retailer or supplier used? | Today only | — | — | [REQ011](#req011) |
| <a id="drq018"></a>DRQ018 | Where a country of origin is declared, which country and what it rests on | Where does this ingredient or product come from, as declared? | As at any date, including today | — | — | [REQ021](#req021) |
| <a id="drq019"></a>DRQ019 | Which products are the sizes, formats and pack counts of one logical product<br>Which products are only groupings, never made, bought or sold | Which products are sold as variants of this logical product, and how does each differ? | Today only | A product that belongs to two logical products | Built in: A product belongs to at most one logical product. | [REQ035](#req035) · [REQ008](#req008) |
| <a id="drq023"></a>DRQ023 | Each market a product is intended for, named by country or by a wider region, and the dates it is sold there<br>The sales channels a product is sold through in each market, and the dates | Where, and through which channels, is this product sold today? | As at any date, including today | A market named by neither a country nor a region, or by both<br>The same product listed twice in the same market for overlapping dates | Kept by people: Each market entry gives a country or a region, exactly one of the two (the rule is stated with the two facts in 5.7).<br>Kept by people: A product has one entry for each market and period. | [REQ039](#req039) |
| <a id="drq024"></a>DRQ024 | Which of the fourteen allergens listed for the United Kingdom a product declares | Which of the fourteen United Kingdom allergens does this pack declare? | As at any date, including today | — | — | [REQ040](#req040) |
| <a id="drq025"></a>DRQ025 | The language each label item is printed in | In which language is each mandatory item printed for each market? | As at any date, including today | A label item with no language stated | Built in: Every label item states its language. | [REQ041](#req041) |
| <a id="drq026"></a>DRQ026 | Which business a pack names as responsible in each market, and from when | Which business does this pack name as responsible in this market? | As at any date, including today | Two businesses named as responsible for the same product in the same market at the same time | Kept by people: The arrangement between a product and its responsible business carries its dates and its country or region, so two businesses named for the same place at the same time can be seen as a conflict. | [REQ042](#req042) |
| <a id="drq027"></a>DRQ027 | Each picture of a product: which side it shows, where the file is held, its file type and the date from which it is current | Which pictures show this product, and which is the current front view? | As at any date, including today | Two current pictures of the same side of one product | Kept by people: A product has one picture of each side for each period. | [REQ043](#req043) |
| <a id="drq029"></a>DRQ029 | For each allergen or substance a product declares in a market, whether the product contains it or it may be present<br>How the allergen or substance came to be associated with the product, in plain words | Which allergens and substances does this product contain, and which may it contain, in this market?<br>Why does this product carry this allergen or substance? | As at any date, including today | The same allergen or substance shown as both contained and possibly present for one product in one market | Kept by people: A product has at most one entry for each allergen or substance in a market at any one time, and each entry has one status. | [REQ045](#req045) |
| <a id="drq030"></a>DRQ030 | The lowest and highest temperature a product may be kept at under each storage condition | At what temperature must this product be kept? | Today only | — | — | [REQ046](#req046) |
| <a id="drq031"></a>DRQ031 | Each food that causes allergies, held once for all markets<br>For each allergen in a market's list, the food it is, or the group of foods it names | Is the celery declared in one market the same food as the celery declared in another?<br>Which allergens in the markets' lists are this food? | Today only | A market allergen that is two foods at once | Built in: Each market allergen names one food, and where a market groups several foods it names the group. | [REQ047](#req047) |
| <a id="drq032"></a>DRQ032 | For each product that groups variants, or is one, whether it is the grouping or the variant that can be sold | Which of the products that have variants are the groupings, and which are the variants? | Today only | — | — | [REQ035](#req035) · [REQ008](#req008) |
| <a id="drq033"></a>DRQ033 | The kind of each claim: nutrition content, comparison, health, reduction of disease risk or absence of a substance<br>For a health claim, the authorisation it relies on and the statements that must accompany it | Which health claims does this pack make, and what authorisation does each rely on? | As at any date, including today | — | — | [REQ048](#req048) · [REQ049](#req049) · [REQ050](#req050) · [REQ051](#req051) · [REQ056](#req056) |
| <a id="drq034"></a>DRQ034 | Each substance other than an allergen that a market asks to be flagged, such as added sugars, a sweetener, aspartame, liquorice, caffeine or plant sterols, for each product and ingredient in each market. Only an allergen can be recorded as possibly present; any other substance is recorded as contained<br>For each such substance in a market, the wording the market requires because of it, given in the meaning of its list value | Which statements must this pack carry because of what is in it?<br>Does this product contain added sugars, and which of its ingredients bring them?<br>May this pack claim that it has no added sugars? | As at any date, including today | A claim of no added sugars on a product that has an ingredient with added sugars<br>A required statement that differs from one product to another for the same substance in the same market | Kept by people: Each product and ingredient has an entry for each substance it contains, so the ingredients that bring sugars in can be listed against a claim that there are none.<br>Built in: The wording is given once in the meaning of the value in the list of substances, not typed for each product.<br>Kept by people: Only an allergen is recorded as possibly present; any other substance is recorded as contained. | [REQ057](#req057) · [REQ059](#req059) · [REQ060](#req060) · [REQ061](#req061) |

## 5 Data Model

**How to read this section.** A *domain* is an area of the business the design keeps information about. A *concept* is a group of related facts kept about something in a domain. A *role* is the part something plays, such as an organisation while it supplies goods. A *relationship* links two roles with a verb that reads naturally in both directions. A *list of values* is a controlled set of allowed answers, and a value is put on a list through DDA's change process. An *ingredient* also covers a packaging item that goes into a product. Names follow DDA's naming rules, so a concept called ProductAllergensAndSubstances is the group of facts about a product's allergens and other flagged substances.

**The model.** The design sits in the model **CPG - Product Definition** (DMM000000005), which gathers the nine relationships in 5.4; the fourteen roles in 5.3 are reached through them. The model is described as:

> The CPG - Product Definition model holds what a food and beverage manufacturer needs to define a product, what goes into it, who may supply it and who stands behind it. A Made Product is made from Ingredients, and each Ingredient is itself a product. Product is used across industries, so what only a consumer goods product has, including whether a product that has variants is a Logical or a Local product, is held in its consumer goods definition. A Logical Product groups the Variants that are its sizes and packs, and is never made, bought or sold itself. An Ingredient may be replaced by another Ingredient, and a Claiming Product is compared with a Comparator when its pack makes a claim against another product. An Ingredient may be sourced from an Authorised Supplier, which is held only as a company. A Certification Holder holds its certification from a Certifying Body. A Labelled Product names a Responsible Business on its pack. A Declaring Document states properties of an Ingredient, and an Issuing Organisation issues the Issued Document. Which products use a given ingredient, which claims are about a given nutrient, and which suppliers may supply an ingredient on a given date are worked out from these arrangements and not kept as facts of their own. The allergens a product declares are kept for each market, and the ingredient that brings each one is worked out from the formulation. Factories and the places inside them down to the shop floor, supplier sites, batches and supply chain detail belong to the separate companion CPG Manufacturing and Supply Chain model.

### 5.1 Diagrams

The diagrams come first, as a map of the model. The tables that follow give every area, role, relationship and concept in full: areas in 5.2, roles in 5.3, relationships in 5.4, concepts in 5.5, lists of values in 5.6 and attributes in 5.7.

#### 5.1.1 Roles Data Model

One diagram of every role. Each box is an area of the business, and holds the roles that area plays. An arrow joins the two roles of a relationship, labelled with its verb. Some arrows stay inside one box and some run between boxes. The same product can play several roles at once, which is why its roles share a box.

```mermaid
flowchart LR
  subgraph SGDOM001["Products"]
    ROL001("Made Product")
    ROL002("Ingredient")
    ROL003("Variant")
    ROL004("Logical Product")
    ROL007("Claiming Product")
    ROL008("Comparator")
    ROL011("Certification Holder")
    ROL013("Labelled Product")
  end
  subgraph SGDOM003["Documents"]
    ROL016("Declaring Document")
    ROL017("Issued Document")
  end
  subgraph SGDOM002["Legal Entities"]
    ROL010("Authorised Supplier")
    ROL012("Certifying Body")
    ROL014("Responsible Business")
    ROL018("Issuing Organisation")
  end
  ROL001 -->|is made from| ROL002
  ROL003 -->|belongs to| ROL004
  ROL002 -->|may be replaced by| ROL002
  ROL007 -->|is compared with| ROL008
  ROL002 -->|may be sourced from| ROL010
  ROL011 -->|holds a certification from| ROL012
  ROL013 -->|names| ROL014
  ROL016 -->|declares properties of| ROL002
  ROL017 -->|is issued by| ROL018
```

#### 5.1.2 Concept Models by Domain

One diagram for each area that has four or more concepts: its main concept and the concepts beneath it. An arrow means the upper concept may have many of the lower one, or none, unless the arrow says otherwise. Areas with fewer concepts are described in 5.5.

**Products**

```mermaid
flowchart LR
  SBJ001("Product")
  SBJ002("Product Identifiers")
  SBJ003("Product Formulation Versions")
  SBJ004("Product Specifications")
  SBJ005("Product Allergens And Substances")
  SBJ006("Product Nutrition Values")
  SBJ007("Product Label Items")
  SBJ008("Product Claims")
  SBJ009("Product Shelf Lives")
  SBJ010("Product Origins")
  SBJ011("Product Fraud Assessments")
  SBJ012("Product Identity Changes")
  SBJ019("Product Markets")
  SBJ020("Product Channels")
  SBJ021("Product Images")
  SBJ022("Product CPG Definition")
  SBJ001 --> SBJ002
  SBJ001 --> SBJ003
  SBJ001 --> SBJ004
  SBJ001 --> SBJ005
  SBJ001 --> SBJ006
  SBJ019 --> SBJ007
  SBJ019 --> SBJ008
  SBJ001 --> SBJ009
  SBJ001 --> SBJ010
  SBJ001 --> SBJ011
  SBJ001 --> SBJ012
  SBJ001 --> SBJ019
  SBJ019 --> SBJ020
  SBJ001 --> SBJ021
  SBJ001 -->|"may have one, or none"| SBJ022
```

### 5.2 Areas

An area is what DDA calls a domain: a group of things the business keeps facts about.

| Area | DDA record | Main concept | What it covers | Roles | Concepts |
|---|---|---|---|---|---|
| <a id="dom001"></a>DOM001<br>**Products** | [DMD000000032](https://datadesign.maoperatingsystem.com/models/domains/DMD000000032) | Product | Everything an organisation makes, buys or sells, including ingredients, packaging, sizes and packs. This design uses it for what each product is, what it is made from, what it must be, how long it lasts and what its pack says. | [8](#53-roles) | [16](#55-concepts) |
| <a id="dom003"></a>DOM003<br>**Documents** | [DMD000000016](https://datadesign.maoperatingsystem.com/models/domains/DMD000000016) | Document | Documents that give evidence for business processes. This design uses it for supplier certificates of analysis, change notices, certification documents and specification sheets. | [2](#53-roles) | [2](#55-concepts) |
| <a id="dom002"></a>DOM002<br>**Legal Entities** | [DMD000000012](https://datadesign.maoperatingsystem.com/models/domains/DMD000000012) | Legal Entity | Organisations of every kind. This design uses it for suppliers, certifying bodies, the business named on a pack and the organisations that issue supplier documents. | [4](#53-roles) | [3](#55-concepts) |

### 5.3 Roles

A role describes what something is while it is in a relationship. The same product can play several roles at once, such as a Made Product that is also an Ingredient. Where a definition says a role is separate from another, the two are different parts, and the same thing does not always play both. Something takes on a role when the relationship behind it starts and stops playing it when the relationship ends, and where the relationship keeps dates (5.4) what it did while it played the role remains on record.

| Area | Role | What it means | Requirements |
|---|---|---|---|
| Products | <a id="rol001"></a>ROL001<br>**Made Product** | A product is a Made Product while the organisation makes it. This is how the parts of a finished product are found. It is separate from an Ingredient, which is defined by where a product goes and not by what goes into it. | [REQ002](#req002) · [REQ003](#req003) |
| Products | <a id="rol002"></a>ROL002<br>**Ingredient** | A product is an Ingredient while it goes into another product, or may go into one. This is how every product an ingredient ends up in is found, which ingredients may be replaced by which, which outside organisations may supply them, and which documents declare their properties. Packaging that goes into a product counts as an Ingredient here, though it has no place in the declared list of ingredients. It is separate from a Made Product, which is defined by what goes into it. | [REQ002](#req002) · [REQ005](#req005) · [REQ006](#req006) · [REQ007](#req007) · [REQ027](#req027) · [REQ028](#req028) · [REQ031](#req031) · [REQ023](#req023) |
| Products | <a id="rol003"></a>ROL003<br>**Variant** | A product is a Variant while it belongs to a Logical Product that groups related sizes and packs, such as the 200g pack of a biscuit. It is sold and counted on its own. It is separate from a Logical Product, which groups variants and is never sold itself. | [REQ008](#req008) |
| Products | <a id="rol004"></a>ROL004<br>**Logical Product** | A product is a Logical Product while it stands for a group of related sizes, formats and pack counts, each of which is a product in its own right. It holds only its name, its identifiers and its kind, and is never itself made, bought or sold. It is separate from a Variant, which is one of the products a logical product groups and is sold on its own. | [REQ008](#req008) · [REQ035](#req035) |
| Products | <a id="rol007"></a>ROL007<br>**Claiming Product** | A product is a Claiming Product while it is compared with another product in a claim on its pack, such as lower in sugar than another. It is separate from a Comparator, which is the product the claim is measured against. | [REQ018](#req018) |
| Products | <a id="rol008"></a>ROL008<br>**Comparator** | A product is a Comparator while it is named as the reference in a comparison on another product's pack. It is the product the claim is measured against. Where the claim is measured against a range of foods, such as an average of leading brands, no product is the Comparator and the claim holds the range as its basis. It is separate from a Claiming Product, which is the product whose pack makes the claim. | [REQ018](#req018) |
| Legal Entities | <a id="rol010"></a>ROL010<br>**Authorised Supplier** | An organisation is an Authorised Supplier while it may supply a product, for a stated period. It is cleared to supply a particular ingredient or packaging item. | [REQ027](#req027) · [REQ028](#req028) |
| Products | <a id="rol011"></a>ROL011<br>**Certification Holder** | A product is a Certification Holder while it holds a certification from another party. The certification can be revoked. It is separate from a Certifying Body, which grants a certification and does not hold it. | [REQ033](#req033) |
| Legal Entities | <a id="rol012"></a>ROL012<br>**Certifying Body** | An organisation is a Certifying Body while it grants a certification to another party, for a stated period. It stands behind that certification. It is separate from a Certification Holder, which holds the certification a Certifying Body grants. | [REQ033](#req033) |
| Products | <a id="rol013"></a>ROL013<br>**Labelled Product** | A product is a Labelled Product while its pack names another party as answerable for it. It is separate from a Responsible Business, which is the organisation the pack names and not the product. | [REQ012](#req012) |
| Legal Entities | <a id="rol014"></a>ROL014<br>**Responsible Business** | An organisation is a Responsible Business while the pack names it as answerable for the product: the business the product is marketed under or, where that business is not established in the market, the importer. It is separate from a Labelled Product, which is the product whose pack names the business. | [REQ012](#req012) |
| Documents | <a id="rol016"></a>ROL016<br>**Declaring Document** | A document is a Declaring Document while it declares properties of something else. It is the evidence for what a supplier says it supplied. | [REQ031](#req031) · [REQ023](#req023) |
| Documents | <a id="rol017"></a>ROL017<br>**Issued Document** | A document is an Issued Document while it is issued by another party. It lets a statement be traced to whoever made it. | [REQ031](#req031) |
| Legal Entities | <a id="rol018"></a>ROL018<br>**Issuing Organisation** | An organisation is an Issuing Organisation while it issues something to another party. It stands behind the statements in what it issues. | [REQ031](#req031) |

### 5.4 Relationships Between Roles

Each relationship reads as two sentences, one in each direction. *How many* says how many on one side can link to the other. *Dates kept* says whether each link records when it starts and stops; those dates belong to the link and are not listed among its attributes in 5.7. The name under each ID is the link's own name, used in 5.6 and 5.7 where a link holds a list or facts.

| ID | How it reads | How many | Dates kept | Serves | DDA record |
|---|---|---|---|---|---|
| <a id="rel001"></a>REL001<br>**Product Composition** | A [made product](#rol001) is made from [ingredients](#rol002).<br>An [ingredient](#rol002) is used in [made products](#rol001). | Many to many | Yes | [DRQ001](#drq001) · [DRQ002](#drq002) · [DRQ003](#drq003) · [DRQ008](#drq008) · [DRQ009](#drq009) · [DRQ005](#drq005) | Defined here |
| <a id="rel002"></a>REL002<br>**Product Variants** | A [variant](#rol003) belongs to a [logical product](#rol004).<br>A [logical product](#rol004) groups [variants](#rol003). | Many to one | Yes | [DRQ006](#drq006) · [DRQ019](#drq019) | Defined here |
| <a id="rel003"></a>REL003<br>**Product Alternatives** | An [ingredient](#rol002) may be replaced by [ingredients](#rol002).<br>An [ingredient](#rol002) may stand in for [ingredients](#rol002). | Many to many | Yes | [DRQ004](#drq004) | Defined here |
| <a id="rel004"></a>REL004<br>**Product Claim Comparators** | A [claiming product](#rol007) is compared with [comparators](#rol008).<br>A [comparator](#rol008) is used to compare [claiming products](#rol007). | Many to many | Yes | [DRQ010](#drq010) | Defined here |
| <a id="rel005"></a>REL005<br>**Product Authorised Sources** | An [ingredient](#rol002) may be sourced from [authorised suppliers](#rol010).<br>An [authorised supplier](#rol010) may supply [ingredients](#rol002). | Many to many | Yes | [DRQ014](#drq014) · [DRQ005](#drq005) | Defined here |
| <a id="rel006"></a>REL006<br>**Product Certifications** | A [certification holder](#rol011) holds a certification from [certifying bodies](#rol012).<br>A [certifying body](#rol012) grants a certification to [certification holders](#rol011). | Many to many | Yes | [DRQ016](#drq016) | Defined here |
| <a id="rel007"></a>REL007<br>**Product Responsible Businesses** | A [labelled product](#rol013) names [responsible businesses](#rol014).<br>A [responsible business](#rol014) is responsible for [labelled products](#rol013). | Many to many | Yes | [DRQ007](#drq007) · [DRQ026](#drq026) | Defined here |
| <a id="rel008"></a>REL008<br>**Document Product Declarations** | A [declaring document](#rol016) declares properties of [ingredients](#rol002).<br>An [ingredient](#rol002) is declared by [declaring documents](#rol016). | Many to many | No | [DRQ012](#drq012) | Defined here |
| <a id="rel009"></a>REL009<br>**Document Issuers** | An [issued document](#rol017) is issued by an [issuing organisation](#rol018).<br>An [issuing organisation](#rol018) issues [issued documents](#rol017). | Many to one | No | [DRQ012](#drq012) | Defined here |

### 5.5 Concepts

Every concept the design uses, whether DDA already has it or the design adds it. The code beneath each name is its DDA name. Some facts are kept on the link between two products or organisations and not on a concept: these are the nine relationships in 5.4, of which seven carry facts of their own, and those facts are in 5.7. The attributes of Legal Entity, its identifiers and its address are held in DDA and are not repeated here.

| Area | Concept | DDA record | What it is | Belongs under | How many | Serves |
|---|---|---|---|---|---|---|
| Products | <a id="sbj001"></a>SBJ001<br>**Product**<br>Product | Defined here | There is one of these for each product the business sells, for each ingredient or packaging item it buys to make one, for each part-made good it makes and uses itself, and for each logical product that only groups related sizes and packs. Everything else about a product refers back to it: what it is made from, what it must be, how long it lasts and what its pack says are each kept in their own concept. It is not a batch, which is one production run of a product, and it is not the facts that only a consumer goods product has, which the product's consumer goods definition holds. | — | — | [DRQ001](#drq001) · [DRQ002](#drq002) · [DRQ005](#drq005) · [DRQ019](#drq019) |
| Products | <a id="sbj002"></a>SBJ002<br>**Product Identifiers**<br>ProductIdentifiers | Defined here | There is one of these for each identifier a product is known by, in each scheme, such as a trade item number or the organisation's own material number. You can rely on it to say which identifiers belong to which product, and who issued each where the issuer is recorded. It is not the name of the product, which belongs to the product itself, and it is not an identifier of an organisation, which belongs to the legal entity identifiers. | Product | Each product may have many, or none | [DRQ017](#drq017) |
| Products | <a id="sbj003"></a>SBJ003<br>**Product Formulation Versions**<br>ProductFormulationVersions | Defined here | There is one of these for each version of a product's formulation, with the date it applies from. You can rely on it to say which version of what goes into a product is in force, so that every ingredient line belongs to exactly one version. A recipe that differs from one market to another is not held as a version that applies in one market: each is a different product, with its own formulation (the design's reading, open: SCQ006). It is not the ingredient lines themselves, which are the relationship between a product and what it is made from. The quantities on every line of a version are stated for the amount of the product that the version records. | Product | Each product may have many, or none | [DRQ001](#drq001) · [DRQ006](#drq006) |
| Products | <a id="sbj004"></a>SBJ004<br>**Product Specifications**<br>ProductSpecifications | Defined here | There is one of these for each limit on one characteristic of a product or ingredient, in each version of its specification. You can rely on it for what a product or ingredient must be on any past date. It is not what a supplier says it delivered, which comes from the supplier's documents, and it is not the testing of a delivery, which belongs to the manufacturing model. | Product | Each product may have many, or none | [DRQ011](#drq011) · [DRQ012](#drq012) |
| Products | <a id="sbj005"></a>SBJ005<br>**Product Allergens And Substances**<br>ProductAllergensAndSubstances | Defined here | There is one of these for each allergen, or other substance a market asks to be flagged, that a product or ingredient has in a market, either because it contains it or, for an allergen only, because it may be present. The allergen or substance is a value from the list for that market, so a product sold in two markets has an entry for each, and an ingredient has an entry for each market whose list its allergens or substances come from. You can rely on it to say which allergens and substances a product has, whether each is contained or only may be present, whether it comes from an ingredient, and whether it is known only from a supplier's word. People enter the entries, with a reason where they have one. Whether an entry comes from an ingredient is worked out from what the ingredients carry and is never typed in. Because each ingredient's entries are kept, an allergen that the product's own entries leave out can be found by comparing them. The wording a market requires because of a substance is given in the meaning of its list value, and is read from there by the person completing the label. It is not the production line or the factory that cross-contact arises in, which belong to the manufacturing model. | Product | Each product may have many, or none | [DRQ008](#drq008) · [DRQ029](#drq029) · [DRQ034](#drq034) |
| Products | <a id="sbj006"></a>SBJ006<br>**Product Nutrition Values**<br>ProductNutritionValues | Defined here | There is one of these for each declared or calculated nutrient value of a product or ingredient, for each market, way of arriving at it, reference amount and period. It belongs to the product itself, whether the product is playing the part of an ingredient, a variant or a finished product. You can rely on it for the value, how it was arrived at and how far it may vary. It is not the ingredient lines a calculated value rests on, which are the product's formulation, and it is not the claims made from a value, which are kept as claims. Where a value is declared for a market, it names the market and the amount it is stated for, so the same nutrient can be held once per market. | Product | Each product may have many, or none | [DRQ009](#drq009) |
| Products | <a id="sbj007"></a>SBJ007<br>**Product Label Items**<br>ProductLabelItems | Defined here | There is one of these for each item a pack prints, or must print, in a market, with whether the market requires it, such as the name of the food or the storage instructions. You can rely on it for what the pack prints and the language it prints it in, kept as text apart from the facts it repeats, such as the allergens or the nutrition values, so that a pack that disagrees with those facts can be seen. It is not the allergen or nutrition facts themselves, which are kept in their own concepts. | Product Markets | Each product market may have many, or none | [DRQ007](#drq007) · [DRQ025](#drq025) |
| Products | <a id="sbj008"></a>SBJ008<br>**Product Claims**<br>ProductClaims | Defined here | There is one of these for each claim a pack makes in a market. You can rely on it for the kind of claim, the wording, the nutrient it is about where it is about one, the condition it rests on, what a comparison is made against, and the authorisation it relies on where one is needed. It is not the nutrition values a condition rests on, which are kept as nutrition values, and the product a claim compares with is named through the comparison relationship. | Product Markets | Each product market may have many, or none | [DRQ010](#drq010) · [DRQ033](#drq033) |
| Products | <a id="sbj009"></a>SBJ009<br>**Product Shelf Lives**<br>ProductShelfLives | Defined here | There is one of these for each storage condition under which a product, ingredient or part-made good has a stated shelf life. You can rely on it for how long the item lasts under that storage, which date mark it carries, and the lowest and highest temperature it may be kept at. It is not the date on a particular batch, which is a manufacturing matter. | Product | Each product may have many, or none | [DRQ013](#drq013) · [DRQ030](#drq030) |
| Products | <a id="sbj010"></a>SBJ010<br>**Product Origins**<br>ProductOrigins | Defined here | There is one of these for each country of origin declared for a product or ingredient. You can rely on it for which country is declared and what the statement rests on. It is not the wording printed on the pack, which is a label item, and it is not who supplies the ingredient, which comes from its authorised suppliers. | Product | Each product may have many, or none | [DRQ018](#drq018) |
| Products | <a id="sbj011"></a>SBJ011<br>**Product Fraud Assessments**<br>ProductFraudAssessments | Defined here | There is one of these for each assessment of an ingredient's exposure to tampering or substitution. You can rely on it for how likely the ingredient is judged to be swapped for something cheaper, what that rested on, and what extra checks it calls for. It is not the checks made on a delivery, which are a manufacturing matter. | Product | Each product may have many, or none | [DRQ015](#drq015) |
| Products | <a id="sbj012"></a>SBJ012<br>**Product Identity Changes**<br>ProductIdentityChanges | Defined here | There is one of these for each change made to a product that affects what it is. You can rely on it to say whether the change made a different product or only a new formulation version of the same one, which of the two tests it met where the change was to a recipe, and why, including where the cause was a recipe that differs between markets (the design's reading, open: SCQ006). It is not the new formulation version itself, which is kept with the formulation, and a different product that results is a product of its own, named through the Successor field on DDA's general record for the item (SCO011) and not here. A change is recorded against the product as it was before the change. | Product | Each product may have many, or none | [DRQ006](#drq006) |
| Products | <a id="sbj019"></a>SBJ019<br>**Product Markets**<br>ProductMarkets | Defined here | There is one of these for each market, a country or a wider region, in which a product is intended to be sold during a stated period. You can rely on it for where the product is sold and from when to when, and the label items and claims it carries in that market belong to it. It is not the way the product is sold there, which is the sales channel, and it is not the rules of the market, which are applied through the label items and claims. | Product | Each product may have many, or none | [DRQ023](#drq023) |
| Products | <a id="sbj020"></a>SBJ020<br>**Product Channels**<br>ProductChannels | Defined here | There is one of these for each sales channel, such as grocery, food service or online, through which a product is sold in a market during a stated period. You can rely on it for how the product reaches buyers in that market. | Product Markets | Each product market may have many, or none | [DRQ023](#drq023) |
| Products | <a id="sbj021"></a>SBJ021<br>**Product Images**<br>ProductImages | Defined here | There is one of these for each picture of a product taken from one side, for each period in which it is the current picture. A picture is tied to a product, and so to its trade item number. You can rely on it for which side it shows and where the file is held. It is not the wording printed on the pack, which is kept as label items. | Product | Each product may have many, or none | [DRQ027](#drq027) |
| Products | <a id="sbj022"></a>SBJ022<br>**Product CPG Definition**<br>ProductCPGDefinition | Defined here | There is one of these for each product that has a consumer goods fact to record, such as the name the law requires on its pack and how much its pack contains. A product of another industry has none. You can rely on it for those facts and for whether the product is a Logical or a Local product, which is recorded only for a product that groups variants or is one. It is not the product's own name and identity, which every industry shares, and it is not what the product is made from, its allergens or its labels, which are kept separately. | Product | Each product may have one, or none | [DRQ032](#drq032) · [DRQ019](#drq019) · [DRQ007](#drq007) |
| Documents | <a id="sbj016"></a>SBJ016<br>**Document**<br>Document | [DMC000000142](https://datadesign.maoperatingsystem.com/models/concepts/DMC000000142) | One document. This design uses it for supplier certificates of analysis, change notices, certification documents and specification sheets. | — | — | [DRQ012](#drq012) |
| Documents | <a id="sbj017"></a>SBJ017<br>**Document Declarations**<br>DocumentDeclarations | Defined here | There is one of these for each property a document states about a product or ingredient. You can rely on it for what the document says, one property at a time, and for whether the organisation checked that statement or took it on the supplier's word. It is not who issued the document or which product it is about, which come from the document's relationships. | Document | Each document may have many, or none | [DRQ012](#drq012) |
| Legal Entities | <a id="sbj013"></a>SBJ013<br>**Legal Entity**<br>LegalEntity | [DMC000000106](https://datadesign.maoperatingsystem.com/models/concepts/DMC000000106) | One organisation of any kind. This design uses it for suppliers, certifying bodies, the business named on a pack and the organisations that issue supplier documents. | — | — | [DRQ014](#drq014) · [DRQ017](#drq017) · [DRQ007](#drq007) |
| Legal Entities | <a id="sbj014"></a>SBJ014<br>**Legal Entity Identifiers**<br>LegalEntityIdentifiers | [DMC000000023](https://datadesign.maoperatingsystem.com/models/concepts/DMC000000023) | The identifiers an organisation is known by. This design uses it to identify suppliers and other organisations. | Legal Entity | Each legal entity may have many, or none | [DRQ017](#drq017) |
| Legal Entities | <a id="sbj015"></a>SBJ015<br>**Legal Entity Address**<br>LegalEntityAddress | [DMC000000108](https://datadesign.maoperatingsystem.com/models/concepts/DMC000000108) | An organisation's address. This design uses it for the address of the responsible business, which the pack must show. | Legal Entity | Each legal entity may have one, or none | [DRQ007](#drq007) |

### 5.6 Lists of Values

Each list is a controlled set of allowed answers, so the same thing is always described the same way. Where a list is used by a relationship rather than a concept, the name beside it is the name of that relationship in 5.4, such as Product Composition for the lines of a formulation.

#### Kinds of document

The kinds of document that state facts about a product or an ingredient: a certificate of analysis, a change notice, a certification document or a specification sheet.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp008"></a>LKP008 DocumentTypes | Defined here | Document |

| Value | Meaning |
|---|---|
| **Certificate of analysis**<br>COA | A supplier's statement of what a delivery contains and how it was tested. |
| **Change notice**<br>CHANGENOTICE | A supplier's notice of a change that could affect an ingredient. |
| **Certification document**<br>CERTIFICATION | A certificate showing that a body has granted a certification. |
| **Specification sheet**<br>SPECSHEET | A statement of what an ingredient or product must be. |

#### Kinds of claim

The five kinds of claim a pack can make, which decide the conditions it must meet: a claim about what the food contains, a claim that compares it with other foods, a claim of a relationship to health, a claim of a lower risk of disease, and a claim that the food is free of a substance. The names differ between markets: the European Union and the United Kingdom call the third and fourth kinds a health claim and a reduction of disease risk claim, and the United States calls them a structure/function claim and a health claim. You can rely on it to say which kind a claim is. It is not the nutrient a claim is about or the authorisation it relies on, which the claim holds separately.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp006"></a>LKP006 ProductClaimsTypes | Defined here | Product Claims |

| Value | Meaning |
|---|---|
| **Nutrition content claim**<br>CONTENT | Rests on a declared value meeting a fixed condition, such as a source of a vitamin. |
| **Comparative claim**<br>COMPARATIVE | Rests on a stated difference against one named product or a range of foods of the same category. |
| **Health claim**<br>HEALTH | Says a food, or something in it, has a relationship to health, such as that calcium helps maintain normal bones. In the European Union and the United Kingdom it must be authorised in advance, and the authorisation and its conditions of use apply. In the United States it is not authorised in advance and FDA is notified of it. The United States calls this a structure/function claim. |
| **Reduction of disease risk claim**<br>RISK_REDUCTION | Says a food, or something in it, reduces the risk of a disease. It rests on its own authorisation and must say that the disease has several risk factors. The United States calls this a health claim. |
| **Absence claim**<br>ABSENCE | Says the food is free of a substance, or has less than a stated limit of it, such as gluten free. It rests on the limit the market sets, which is 20 mg/kg of gluten for a gluten-free claim. |

#### Universal allergens

The foods that cause allergies, held once for all markets, with a group above the foods that some markets name together. You can rely on it to say that the food in one market's allergen list is the same food as in another's. It is not a list of what a market requires to be declared, which is each market's own list.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp017"></a>LKP017 UniversalAllergens | Defined here | allergens and other substances by market (each allergen in it names one of these, and the substances name none) |

| Value | Meaning |
|---|---|
| **Milk**<br>MILK | Milk, and foods made from it such as whey and casein. |
| **Egg**<br>EGG | Egg, and foods made from it. |
| **Fish**<br>FISH | Fish, and foods made from it. |
| **Crustaceans**<br>CRUSTACEAN | Crustaceans such as prawns, crab and lobster, and foods made from them. |
| **Molluscs**<br>MOLLUSC | Molluscs such as mussels, oysters and squid, and foods made from them. |
| **Peanuts**<br>PEANUT | Peanuts, and foods made from them. A peanut is a legume and is not a tree nut. |
| **Soybeans**<br>SOY | Soybeans, and foods made from them. |
| **Sesame**<br>SESAME | Sesame seeds, and foods made from them. |
| **Celery**<br>CELERY | Celery, including celeriac, and foods made from them. |
| **Mustard**<br>MUSTARD | Mustard, and foods made from it. |
| **Lupin**<br>LUPIN | Lupin, and foods made from it. |
| **Sulphur dioxide and sulphites**<br>SULPHITES | Sulphur dioxide and sulphites, used to preserve food. |
| **Tree nuts**<br>TREENUTS | Group. The nuts that grow on trees. Markets differ on which nuts count, so each market's own entry says which. |
| **Cereals containing gluten**<br>GLUTENCEREALS | Group. Wheat, rye, barley and oats, which contain gluten. A market may name the whole group or a single cereal. |
| **Wheat**<br>WHEAT | Wheat, including spelt and khorasan wheat, and foods made from it.<br>*Part of: Cereals containing gluten* |
| **Rye**<br>RYE | Rye, and foods made from it.<br>*Part of: Cereals containing gluten* |
| **Barley**<br>BARLEY | Barley, and foods made from it.<br>*Part of: Cereals containing gluten* |
| **Oats**<br>OATS | Oats, and foods made from them.<br>*Part of: Cereals containing gluten* |

#### Allergens and other substances by market

The allergens a product must declare, and the other substances whose presence a market asks the pack to flag, listed for each market that requires them. Every value carries its market as a prefix, US for the United States, EU for the European Union and GB for the United Kingdom, Northern Ireland included, so the same one appears once for each market. Each allergen is one of the foods in the universal list of allergens, or the group of foods the market names together, so the same food is recognised in every market. The meaning of each other substance gives the wording the market requires because it is present. Added sugars carry none of their own: they decide the wording of other substances and whether a pack may claim to have none. The United States list has nine allergens and two substances, the European Union list fourteen allergens and eight substances, and the United Kingdom list fourteen allergens and the same eight substances as the European Union's.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp001"></a>LKP001 ProductFoodBevAllergensAndSubstances | Defined here | Product Allergens And Substances |

| Value | Meaning |
|---|---|
| **Milk (US)**<br>US-MILK | United States. Declared as milk, including where it arrives as whey or casein.<br>*Universal allergen: Milk* |
| **Egg (US)**<br>US-EGG | United States. Declared as egg.<br>*Universal allergen: Egg* |
| **Fish (US)**<br>US-FISH | United States. Declared as fish.<br>*Universal allergen: Fish* |
| **Crustacean shellfish (US)**<br>US-CRUSTACEAN | United States. Declared as crustacean shellfish.<br>*Universal allergen: Crustaceans* |
| **Tree nuts (US)**<br>US-TREENUT | United States. Declared by the nut. FDA's list of tree nuts does not include coconut.<br>*Universal allergen: Tree nuts* |
| **Peanuts (US)**<br>US-PEANUT | United States. Declared as peanuts.<br>*Universal allergen: Peanuts* |
| **Wheat (US)**<br>US-WHEAT | United States. Declared as wheat.<br>*Universal allergen: Wheat* |
| **Soybeans (US)**<br>US-SOY | United States. Declared as soy.<br>*Universal allergen: Soybeans* |
| **Sesame (US)**<br>US-SESAME | United States. Declared as sesame. Required since 1 January 2023.<br>*Universal allergen: Sesame* |
| **Cereals containing gluten (EU)**<br>EU-GLUTEN | European Union. Wheat, including spelt and khorasan, rye, barley and oats, and their hybrids.<br>*Universal allergen: Cereals containing gluten* |
| **Crustaceans (EU)**<br>EU-CRUSTACEAN | European Union. Declared as crustaceans.<br>*Universal allergen: Crustaceans* |
| **Egg (EU)**<br>EU-EGG | European Union. Declared as egg.<br>*Universal allergen: Egg* |
| **Fish (EU)**<br>EU-FISH | European Union. Declared as fish.<br>*Universal allergen: Fish* |
| **Peanuts (EU)**<br>EU-PEANUT | European Union. Declared as peanuts.<br>*Universal allergen: Peanuts* |
| **Soybeans (EU)**<br>EU-SOY | European Union. Declared as soybeans.<br>*Universal allergen: Soybeans* |
| **Milk (EU)**<br>EU-MILK | European Union. Declared as milk, including lactose.<br>*Universal allergen: Milk* |
| **Tree nuts (EU)**<br>EU-TREENUT | European Union. Almond, hazelnut, walnut, cashew, pecan, Brazil nut, pistachio and macadamia (Queensland nut).<br>*Universal allergen: Tree nuts* |
| **Celery (EU)**<br>EU-CELERY | European Union. Declared as celery.<br>*Universal allergen: Celery* |
| **Mustard (EU)**<br>EU-MUSTARD | European Union. Declared as mustard.<br>*Universal allergen: Mustard* |
| **Sesame seeds (EU)**<br>EU-SESAME | European Union. Declared as sesame seeds.<br>*Universal allergen: Sesame* |
| **Sulphur dioxide and sulphites (EU)**<br>EU-SULPHITES | European Union. Declared when present at more than 10 mg/kg or 10 mg/L.<br>*Universal allergen: Sulphur dioxide and sulphites* |
| **Lupin (EU)**<br>EU-LUPIN | European Union. Declared as lupin.<br>*Universal allergen: Lupin* |
| **Molluscs (EU)**<br>EU-MOLLUSC | European Union. Declared as molluscs.<br>*Universal allergen: Molluscs* |
| **Celery (GB)**<br>GB-CELERY | United Kingdom. Declared as celery.<br>*Universal allergen: Celery* |
| **Cereals containing gluten (GB)**<br>GB-GLUTEN | United Kingdom. Declared by the cereal: wheat, including spelt and khorasan, rye, barley and oats.<br>*Universal allergen: Cereals containing gluten* |
| **Crustaceans (GB)**<br>GB-CRUSTACEAN | United Kingdom. Declared as crustaceans.<br>*Universal allergen: Crustaceans* |
| **Egg (GB)**<br>GB-EGG | United Kingdom. Declared as egg.<br>*Universal allergen: Egg* |
| **Fish (GB)**<br>GB-FISH | United Kingdom. Declared as fish.<br>*Universal allergen: Fish* |
| **Lupin (GB)**<br>GB-LUPIN | United Kingdom. Declared as lupin.<br>*Universal allergen: Lupin* |
| **Milk (GB)**<br>GB-MILK | United Kingdom. Declared as milk.<br>*Universal allergen: Milk* |
| **Molluscs (GB)**<br>GB-MOLLUSC | United Kingdom. Declared as molluscs.<br>*Universal allergen: Molluscs* |
| **Mustard (GB)**<br>GB-MUSTARD | United Kingdom. Declared as mustard.<br>*Universal allergen: Mustard* |
| **Tree nuts (GB)**<br>GB-TREENUT | United Kingdom. Declared by the nut: almonds, hazelnuts, walnuts, Brazil nuts, cashews, pecans, pistachios and macadamia nuts.<br>*Universal allergen: Tree nuts* |
| **Peanuts (GB)**<br>GB-PEANUT | United Kingdom. Declared as peanuts.<br>*Universal allergen: Peanuts* |
| **Sesame seeds (GB)**<br>GB-SESAME | United Kingdom. Declared as sesame.<br>*Universal allergen: Sesame* |
| **Soybeans (GB)**<br>GB-SOY | United Kingdom. Declared as soybeans.<br>*Universal allergen: Soybeans* |
| **Sulphur dioxide and sulphites (GB)**<br>GB-SULPHITES | United Kingdom. Declared when present at more than 10 mg/kg or 10 mg/L.<br>*Universal allergen: Sulphur dioxide and sulphites* |
| **Sweetener (EU)**<br>EU-SWEETENER | European Union. Food that holds a sweetener carries 'with sweetener(s)' next to its name, and 'with sugar(s) and sweetener(s)' where sugars are put in as well. |
| **Aspartame (EU)**<br>EU-ASPARTAME | European Union. Food that holds aspartame or an aspartame-acesulfame salt says 'contains aspartame (a source of phenylalanine)' where it is named only by its E number, or 'contains a source of phenylalanine' where it is named. |
| **Polyols over a tenth (EU)**<br>EU-POLYOLS | European Union. Food with more than 10% polyols put in says 'excessive consumption may produce laxative effects'. |
| **Liquorice (EU)**<br>EU-LIQUORICE | European Union. Confectionery or drinks holding glycyrrhizinic acid or its ammonium salt at 100 mg/kg or 10 mg/l or more say 'contains liquorice', and at higher levels add a warning for people with high blood pressure. |
| **Caffeine (EU)**<br>EU-CAFFEINE | European Union. Drinks above 150 mg/l say 'high caffeine content' and that they are not recommended for children or pregnant or breast-feeding women, with the caffeine in mg per 100 ml. Other food with caffeine put in for a physiological purpose says 'contains caffeine' with a similar warning and the amount. |
| **Plant sterols or stanols (EU)**<br>EU-PLANTSTEROL | European Union. Food with plant sterols, sterol esters, stanols or stanol esters put in says so next to its name, gives the amount in its list of ingredients, and carries warnings for people who do not need to control cholesterol, people on cholesterol-lowering medicine, pregnant or breast-feeding women and children under five, and a limit of 3 g a day. |
| **Protective gas (EU)**<br>EU-PROTECTIVEGAS | European Union. Food packaged in certain gases says 'packaged in a protective atmosphere'. |
| **Added sugars (EU)**<br>EU-ADDEDSUGARS | European Union. No statement of its own. It decides the 'with sugar(s) and sweetener(s)' statement and whether a pack may claim to have no added sugars. |
| **Sweetener (GB)**<br>GB-SWEETENER | United Kingdom. Food that holds a sweetener carries 'with sweetener(s)' next to its name, and 'with sugar(s) and sweetener(s)' where sugars are put in as well. |
| **Aspartame (GB)**<br>GB-ASPARTAME | United Kingdom. Food that holds aspartame or an aspartame-acesulfame salt says 'contains aspartame (a source of phenylalanine)' where it is named only by its E number, or 'contains a source of phenylalanine' where it is named. |
| **Polyols over a tenth (GB)**<br>GB-POLYOLS | United Kingdom. Food with more than 10% polyols put in says 'excessive consumption may produce laxative effects'. |
| **Liquorice (GB)**<br>GB-LIQUORICE | United Kingdom. Confectionery or drinks holding glycyrrhizinic acid or its ammonium salt at 100 mg/kg or 10 mg/l or more say 'contains liquorice', and at higher levels add a warning for people with high blood pressure. |
| **Caffeine (GB)**<br>GB-CAFFEINE | United Kingdom. Drinks above 150 mg/l say 'high caffeine content' and that they are not recommended for children or pregnant or breast-feeding women, with the caffeine in mg per 100 ml. Other food with caffeine put in for a physiological purpose says 'contains caffeine' with a similar warning and the amount. |
| **Plant sterols or stanols (GB)**<br>GB-PLANTSTEROL | United Kingdom. Food with plant sterols, sterol esters, stanols or stanol esters put in says so next to its name, gives the amount in its list of ingredients, and carries warnings for people who do not need to control cholesterol, people on cholesterol-lowering medicine, pregnant or breast-feeding women and children under five, and a limit of 3 g a day. |
| **Protective gas (GB)**<br>GB-PROTECTIVEGAS | United Kingdom. Food packaged in certain gases says 'packaged in a protective atmosphere'. |
| **Added sugars (GB)**<br>GB-ADDEDSUGARS | United Kingdom. No statement of its own. It decides the 'with sugar(s) and sweetener(s)' statement and whether a pack may claim to have no added sugars. |
| **Added sugars (US)**<br>US-ADDEDSUGARS | United States. Sugars put into the food during making or packaged as such, shown on their own line of the nutrition label. It also decides whether a pack may claim to have none. |
| **Aspartame (US)**<br>US-ASPARTAME | United States. Food that holds aspartame says 'Phenylketonurics: contains phenylalanine', in bold type on a contrasting background, on the principal display panel or the information panel. |

#### Whether an allergen or substance is contained or may be present

Whether a product contains an allergen or substance, because it is in what the product is made from, or only may be present through cross-contact. You can rely on it to separate one the food is made with from one that could be present without being an ingredient. Only an allergen can be only possibly present. Only a contained entry brings the wording a market requires for a substance; an allergen that may be present brings only the voluntary precautionary statement. It is not the reason, which is the explanation held with the entry.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp018"></a>LKP018 ProductAllergensAndSubstancesPresenceTypes | Defined here | Product Allergens And Substances |

| Value | Meaning |
|---|---|
| **Contains**<br>CONTAINS | The allergen or substance is in the product by design, as an ingredient or in an ingredient, and is declared by what it is. |
| **May contain**<br>MAY-CONTAIN | The allergen or substance is not an ingredient but could be present through cross-contact that cannot be avoided. The explanation held with it says how. |

#### Label items

The items that a pre-packed food label must show, taken from the twelve the European Union names, from the items the United States names, and the batch number. The list is open: an item is put on it when a market requires it or the business shows it on pack.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp004"></a>LKP004 ProductLabelItemsTypes | Defined here | Product Label Items |

| Value | Meaning |
|---|---|
| **Name of the food**<br>NAME | The name the food is sold under. |
| **Ingredient list**<br>INGREDIENTS | Every ingredient, heaviest first. |
| **Allergen information**<br>ALLERGENS | Allergens, named by the food they come from. |
| **Quantity of certain ingredients**<br>QUID | The amount of an ingredient that the name or pack stresses. |
| **Net quantity**<br>NETQUANTITY | How much food is in the pack. |
| **Date mark**<br>DATEMARK | The use-by or best-before date. The European Union and the United Kingdom require it, and the United States requires it only for infant formula. |
| **Storage and use conditions**<br>STORAGE | How to store and use the food, which the European Union requires where the food needs special conditions. |
| **Responsible business**<br>OPERATOR | The business answerable for the food, and its address. |
| **Country of origin**<br>ORIGIN | Where the food, or its main ingredient, comes from, where the market requires it. |
| **Nutrition declaration**<br>NUTRITION | Energy and the main nutrients, in the form each market sets. |
| **Batch number**<br>BATCH | The batch or lot the food was made in. It is not one of the twelve the European Union names; it is kept because the business shows it on pack or a market's separate rules require it. |
| **Instructions for use**<br>INSTRUCTIONS | How to use the food, which the European Union requires where it would be hard to use properly without them. |
| **Alcoholic strength**<br>ALCOHOL | The alcohol content of a drink above 1.2% alcohol by volume, which the European Union requires. |

#### How a nutrition value was arrived at

How a declared nutrition value was arrived at: by testing the finished food, by calculating from its ingredients, or from accepted published data. Every value must say which way it used.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp002"></a>LKP002 ProductNutritionValuesBasisTypes | Defined here | Product Nutrition Values |

| Value | Meaning |
|---|---|
| **Analysis of the food**<br>ANALYSIS | Measured in the finished product. |
| **Calculation from ingredients**<br>CALCULATION | Worked out from the known values of the ingredients used, allowing for edible portion, yield and nutrient loss. |
| **Accepted published data**<br>PUBLISHED | Taken from generally established and accepted data. |

#### Nutrients

The nutrients and energy that the nutrition declaration of the three markets must show. For the European Union and the United Kingdom: energy, fat, saturates, carbohydrate, sugars, protein and salt. For the United States: calories, total and saturated fat, trans fat, cholesterol, sodium, total carbohydrate, fibre, total sugars and added sugars, protein, vitamin D, calcium, iron and potassium. A nutrient outside these becomes a value of this list when a market requires it or the business chooses to show it.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp003"></a>LKP003 ProductNutritionValuesNutrientTypes | Defined here | Product Nutrition Values, Product Claims |

| Value | Meaning |
|---|---|
| **Energy**<br>ENERGY | The energy value of the food, shown as calories in the United States. |
| **Fat**<br>FAT | Total fat. |
| **Saturates**<br>SATURATES | Saturated fat. |
| **Carbohydrate**<br>CARBOHYDRATE | Total carbohydrate. |
| **Sugars**<br>SUGARS | Sugars within the carbohydrate, shown as total sugars in the United States. |
| **Protein**<br>PROTEIN | Total protein. |
| **Salt**<br>SALT | Salt, which the European Union and the United Kingdom declare in place of sodium. |
| **Trans fat**<br>TRANSFAT | Trans fatty acids within the fat, which the United States requires. |
| **Cholesterol**<br>CHOLESTEROL | Cholesterol, which the United States requires. |
| **Sodium**<br>SODIUM | Sodium, which the United States declares in place of salt. |
| **Fibre**<br>FIBRE | Dietary fibre within the carbohydrate, which the United States requires and the European Union allows. |
| **Added sugars**<br>ADDEDSUGARS | The sugars put into the food during making, or packaged as such, within the total sugars, which the United States requires. Sugars naturally in the food, such as milk sugar, are not part of it. |
| **Vitamin D**<br>VITAMIND | Vitamin D, which the United States requires. |
| **Calcium**<br>CALCIUM | Calcium, which the United States requires. |
| **Iron**<br>IRON | Iron, which the United States requires. |
| **Potassium**<br>POTASSIUM | Potassium, which the United States requires. |

#### Date marks

The two kinds of date mark a food can carry: use-by for foods that could soon become unsafe, and best-before for foods that only lose quality.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp005"></a>LKP005 ProductShelfLivesDateMarkTypes | Defined here | Product Shelf Lives |

| Value | Meaning |
|---|---|
| **Use by**<br>USEBY | For foods that could soon become unsafe. |
| **Best before**<br>BESTBEFORE | For foods that only lose quality. Past the date the food may still be safe. |

#### Ways variants differ

What can differ between the variants of one logical product: their size, the kind of pack, or how many units the pack holds.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp007"></a>LKP007 ProductVariantsDifferenceTypes | Defined here | Product Variants |

| Value | Meaning |
|---|---|
| **Size**<br>SIZE | Differs in how much food the pack holds. |
| **Format**<br>FORMAT | Differs in the shape or kind of pack. |
| **Pack count**<br>PACKCOUNT | Differs in how many units are in the pack. |

#### Kinds of consumer goods product

The two kinds of consumer goods product that set a product apart by what it is: a grouping of related sizes and packs, and a variant that can be sold. You can rely on it to say whether a product is the grouping or a variant. It is not whether the product is an ingredient, which is identified from the formulations it appears in and the suppliers authorised to supply it, nor the link from a variant to its grouping, which is kept separately between products.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp019"></a>LKP019 ProductCPGDefinitionCPGProductTypes | Defined here | Product CPG Definition |

| Value | Meaning |
|---|---|
| **Logical**<br>LOGICAL | A product that stands for a group of related sizes, formats and pack counts, each of which is a product in its own right. It holds only its name, its identifiers and its kind, and is never made, bought or sold. |
| **Local**<br>LOCAL | A variant of a logical product that can be sold, such as one size, format or pack count of it. It is sold and counted on its own. |

#### Identifier types

The existing list of identifier types covers identifiers of legal entities. The design adds three types for products: the trade item number, the organisation's own material number and a supplier's part number.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp011"></a>LKP011 MasterCrossRefTypes | [DLT000000064](https://datadesign.maoperatingsystem.com/models/lookup-types/DLT000000064) | Product Identifiers |

Values of this design in the existing list:

| Value | Meaning |
|---|---|
| **Trade item number**<br>GTIN | The global trade item number allocated to a product under GS1 rules. |
| **Internal material number**<br>MATERIALNUMBER | The organisation's own number for a product. |
| **Supplier part number**<br>SUPPLIERPART | The supplier's own number for what it sells. |

#### Country codes

The country a market names and the country a business is responsible in, as well as a declared country of origin.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp010"></a>LKP010 UniversalCountryCodes | [DLT000000071](https://datadesign.maoperatingsystem.com/models/lookup-types/DLT000000071) | Product Origins, Product Markets, Product Responsible Businesses |

The values are kept in DDA and are not repeated here.

#### Wider markets

The wider areas of the world that food rules treat as one market. In this design it holds the European Union. You can rely on it to name a market that is wider than one country. It does not place countries in regions, which the universal core data model does, and it holds no country.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp012"></a>LKP012 UniversalRegions | Defined here | Product Markets, Product Responsible Businesses |

| Value | Meaning |
|---|---|
| **European Union**<br>EU | A group of countries that sets food rules as one market. Held as one market and not as the list of its member countries. |

#### Languages

The language a label item is printed in.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp016"></a>LKP016 UniversalLanguageCodes | [DLT000000082](https://datadesign.maoperatingsystem.com/models/lookup-types/DLT000000082) | Product Label Items |

The values are kept in DDA and are not repeated here.

#### Sales channels

The kinds of trade a food product is sold through, taken from the published trade channel list and limited to those a food business sells through. Each sales channel names one of these.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp013"></a>LKP013 ProductChannelsTypes | Defined here | Product Channels |

| Value | Meaning |
|---|---|
| **Grocery**<br>GROCERY | Retailers of a broad range of food products. |
| **Convenience**<br>CONVENIENCE | Small-format stores, often at or next to fuel stations. |
| **Food service**<br>FOODSERVICE | Sales of prepared food to restaurants, hotels and clubs. |
| **Cash and carry**<br>CASHANDCARRY | Self-service wholesale warehouse trade, sometimes called club. |
| **Mass merchandising**<br>MASSMERCHANDISING | Large department-organised stores offering wide product categories under one roof. |
| **Specialty retail**<br>SPECIALTYRETAIL | Retailers focused on one merchandise line with a deep range for a selective customer base. |
| **Online**<br>ONLINE | Items sold online and shipped to consumers or pickup locations. |
| **Vending**<br>VENDING | Sales through vending machines. |
| **Duty free**<br>DUTYFREE | Tax-exempt retail outlets for travellers leaving the country. |
| **Institutional**<br>INSTITUTIONAL | Sales to schools, universities and research centres. |

#### Sides of a product picture

The side of a product that a picture shows, such as the front or the back, taken from the published picture standard. You can rely on it for which side a picture is of. It is not the kind of file the picture is held as. Every product picture must name one.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp014"></a>LKP014 ProductImagesSides | Defined here | Product Images |

| Value | Meaning |
|---|---|
| **Front**<br>FRONT | The front of the product as set by GS1. |
| **Back**<br>BACK | The back of the product. |
| **Left**<br>LEFT | The left side of the product. |
| **Right**<br>RIGHT | The right side of the product. |
| **Top**<br>TOP | The top of the product. |
| **Bottom**<br>BOTTOM | The bottom of the product. |

#### Picture file types

The kinds of file a product picture is held as. Every product picture must name one.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp015"></a>LKP015 ProductImagesFileTypes | Defined here | Product Images |

| Value | Meaning |
|---|---|
| **JPEG**<br>JPEG | A compressed picture file used for sharing. |
| **PNG**<br>PNG | A picture file used for sharing. |
| **TIFF**<br>TIFF | A picture file used for keeping the master copy. |

#### Units of measure

The unit a quantity is stated in, used wherever a quantity of food, an ingredient, packaging or product is recorded, so that kilograms are never mixed up with litres. The design's six values in it are listed below.

| List | DDA record | Used for |
|---|---|---|
| <a id="lkp009"></a>LKP009 UniversalUnitOfMeasureCodes | [DLT000000156](https://datadesign.maoperatingsystem.com/models/lookup-types/DLT000000156) | Product CPG Definition, Product Nutrition Values, Product Formulation Versions, Product Composition |

Values of this design in the existing list:

| Value | Meaning |
|---|---|
| **Kilogram**<br>KG | Mass in kilograms. |
| **Gram**<br>G | Mass in grams. |
| **Litre**<br>L | Volume in litres. |
| **Millilitre**<br>ML | Volume in millilitres. |
| **Each**<br>EA | A count of items. |
| **Per cent**<br>PCT | A share of the whole, in per cent. |

### 5.7 Attributes

Every fact the design keeps about each concept, and about the links between records where a link carries facts of its own. A fact is kept once as a fact. What the pack prints is kept separately as label text, so that a pack that disagrees with the fact can be seen. *Required* says whether the fact must always be given. A fact that is worked out is not typed in; where it cannot be worked out for an entry, it is left blank. A fact with a list of values takes one of that list's values, shown in 5.6.

#### Product (SBJ001)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr017"></a>ATR017<br>**Name**<br>ProductName | The name the product is known by inside the organisation. | Text | Yes | [DRQ001](#drq001) |

#### Product Identifiers (SBJ002)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr021"></a>ATR021<br>**Type**<br>ProductIdentifiersType | The kind of identifier: a trade item number, an internal material number or a supplier's part number. | One of: Identifier types | Yes | [DRQ017](#drq017) |
| <a id="atr022"></a>ATR022<br>**Value**<br>ProductIdentifiersValue | The identifier itself, exactly as issued. | Text | Yes | [DRQ017](#drq017) |
| <a id="atr023"></a>ATR023<br>**Start Date**<br>ProductIdentifiersStartDate | The first date from which the identifier identifies the product, as the issuer allocated it. | Date | Yes | [DRQ017](#drq017) |
| <a id="atr024"></a>ATR024<br>**Expiry Date**<br>ProductIdentifiersExpiryDate | The last date on which the identifier identifies the product; left blank while it is still in use. | Date | No | [DRQ017](#drq017) |
| <a id="atr025"></a>ATR025<br>**Scope**<br>ProductIdentifiersScope | Who issued the identifier and where it applies, such as GS1 or the organisation's own systems. | Text | No | [DRQ017](#drq017) |
| <a id="atr026"></a>ATR026<br>**Comment**<br>ProductIdentifiersComment | Any note about the identifier that its other details do not carry. | Long text | No | [DRQ017](#drq017) |

#### Product Formulation Versions (SBJ003)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr027"></a>ATR027<br>**Version**<br>ProductFormulationVersionsVersion | Which version of the formulation this is, as the organisation numbers its versions. | Text | Yes | [DRQ001](#drq001) · [DRQ006](#drq006) |
| <a id="atr028"></a>ATR028<br>**Effective From**<br>ProductFormulationVersionsEffectiveFrom | The date from which this version of the formulation applies. | Date | Yes | [DRQ001](#drq001) · [DRQ006](#drq006) |
| <a id="atr118"></a>ATR118<br>**Basis Amount**<br>ProductFormulationVersionsBasisAmount | The amount of the product that the quantities of this version are stated for, such as 100 or 1. | Number | Yes | [DRQ001](#drq001) |
| <a id="atr119"></a>ATR119<br>**Basis Unit**<br>ProductFormulationVersionsBasisUnit | The unit the basis amount is measured in, such as kilograms or each. | One of: Units of measure | Yes | [DRQ001](#drq001) |

#### Product Specifications (SBJ004)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr030"></a>ATR030<br>**Version**<br>ProductSpecificationsVersion | Which version of the specification this is. | Text | Yes | [DRQ011](#drq011) |
| <a id="atr031"></a>ATR031<br>**Characteristic**<br>ProductSpecificationsCharacteristic | The property being specified, such as moisture, fat content or origin. | Text | Yes | [DRQ011](#drq011) |
| <a id="atr032"></a>ATR032<br>**Limit**<br>ProductSpecificationsLimit | The limit the characteristic must fall within, stated with its unit. | Text | Yes | [DRQ011](#drq011) |
| <a id="atr033"></a>ATR033<br>**Effective From**<br>ProductSpecificationsEffectiveFrom | The date from which this version of the specification applies. | Date | Yes | [DRQ011](#drq011) |

#### Product Allergens And Substances (SBJ005)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr034"></a>ATR034<br>**Type**<br>ProductAllergensAndSubstancesType | The allergen or other substance the product declares for a market, named by the food or substance it is. The value says which market's list it belongs to. | One of: Allergens and other substances by market | Yes | [DRQ008](#drq008) · [DRQ034](#drq034) |
| <a id="atr035"></a>ATR035<br>**Is From Ingredient**<br>ProductAllergensAndSubstancesIsFromIngredient | Whether the allergen or substance is carried into the product by one of its ingredients, worked out from what its ingredients carry. For example, a biscuit declares wheat as contained and milk as possibly present because of a shared production line. Its flour carries wheat, so wheat is from an ingredient; no ingredient carries milk, so milk is not. Added sugars work the same way: a jam in the recipe brings them. It is worked out and never typed in. | Yes or no | Yes | [DRQ008](#drq008) · [DRQ034](#drq034) |
| <a id="atr036"></a>ATR036<br>**Is Supplier Declared**<br>ProductAllergensAndSubstancesIsSupplierDeclared | Whether the allergen or substance is known only because a supplier declared it, rather than worked out from what the organisation holds. | Yes or no | Yes | [DRQ008](#drq008) · [DRQ005](#drq005) |
| <a id="atr093"></a>ATR093<br>**Presence**<br>ProductAllergensAndSubstancesPresence | Whether the product contains the allergen or substance, or it may be present through cross-contact that cannot be avoided. Only an allergen can be only possibly present; every other substance is contained. | One of: Whether an allergen or substance is contained or may be present | Yes | [DRQ029](#drq029) · [DRQ034](#drq034) |
| <a id="atr094"></a>ATR094<br>**Explanation**<br>ProductAllergensAndSubstancesExplanation | How the allergen or substance came to be associated with the product, in plain words: for example, that it comes from the lecithin in the coating, or that a production line is shared with a nut product. | Text | No | [DRQ029](#drq029) |
| <a id="atr109"></a>ATR109<br>**Applies From**<br>ProductAllergensAndSubstancesAppliesFrom | The first day this entry applies, so that the entry in force on a past date can be read. | Date | Yes | [DRQ008](#drq008) · [DRQ024](#drq024) |
| <a id="atr110"></a>ATR110<br>**Applies Until**<br>ProductAllergensAndSubstancesAppliesUntil | The last day this entry applies. It is empty while the entry is still in force. | Date | No | [DRQ008](#drq008) · [DRQ024](#drq024) |

#### Product Nutrition Values (SBJ006)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr037"></a>ATR037<br>**Nutrient Type**<br>ProductNutritionValuesNutrientType | The nutrient or energy value being declared. | One of: Nutrients | Yes | [DRQ009](#drq009) |
| <a id="atr038"></a>ATR038<br>**Value**<br>ProductNutritionValuesValue | The declared value, for the amount and unit stated beside it, in the unit for that nutrient. | Number | Yes | [DRQ009](#drq009) · [DRQ010](#drq010) |
| <a id="atr039"></a>ATR039<br>**Basis Type**<br>ProductNutritionValuesBasisType | How the value was arrived at: analysis, calculation from ingredients, or accepted published data. | One of: How a nutrition value was arrived at | Yes | [DRQ009](#drq009) |
| <a id="atr040"></a>ATR040<br>**Tolerance**<br>ProductNutritionValuesTolerance | How far the value may vary and still be correct, as the rules of the market allow. | Text | Yes | [DRQ009](#drq009) |
| <a id="atr041"></a>ATR041<br>**Edible Portion Factor**<br>ProductNutritionValuesEdiblePortionFactor | For a calculated value, the share of each ingredient that is eaten, as a fraction. | Number | No | [DRQ009](#drq009) |
| <a id="atr042"></a>ATR042<br>**Yield Factor**<br>ProductNutritionValuesYieldFactor | For a calculated value, the change in weight during preparation, as a ratio of weight after to weight before. | Number | No | [DRQ009](#drq009) |
| <a id="atr043"></a>ATR043<br>**Retention Factor**<br>ProductNutritionValuesRetentionFactor | For a calculated value, the share of the nutrient that remains after preparation, as a fraction. | Number | No | [DRQ009](#drq009) |
| <a id="atr044"></a>ATR044<br>**Is As Prepared**<br>ProductNutritionValuesIsAsPrepared | Whether the value is for the food as prepared according to its instructions, rather than as sold. | Yes or no | Yes | [DRQ009](#drq009) |
| <a id="atr103"></a>ATR103<br>**Reference Amount**<br>ProductNutritionValuesReferenceAmount | The amount of food the value is stated for, such as 100 or 55. | Number | Yes | [DRQ009](#drq009) |
| <a id="atr104"></a>ATR104<br>**Reference Unit**<br>ProductNutritionValuesReferenceUnit | The unit the reference amount is measured in, such as grams or millilitres. | One of: Units of measure | Yes | [DRQ009](#drq009) |
| <a id="atr108"></a>ATR108<br>**Value Unit**<br>ProductNutritionValuesValueUnit | The unit the declared value itself is stated in, such as kilojoules, kilocalories, grams, milligrams or micrograms, according to the nutrient and the market. It is stated in its own unit and not from the list of units of measure. | Text | Yes | [DRQ009](#drq009) |
| <a id="atr111"></a>ATR111<br>**Applies From**<br>ProductNutritionValuesAppliesFrom | The first day this nutrition value applies, so that the nutrition value in force on a past date can be read. | Date | Yes | [DRQ009](#drq009) |
| <a id="atr112"></a>ATR112<br>**Applies Until**<br>ProductNutritionValuesAppliesUntil | The last day this nutrition value applies. It is empty while the nutrition value is still in force. | Date | No | [DRQ009](#drq009) |
| <a id="atr117"></a>ATR117<br>**Market**<br>ProductNutritionValuesMarket | The market the value is declared for, where it is for a declaration. It is typed as the market's full name, such as United States, United Kingdom or European Union, and is not checked against the product's markets. It is empty for a value used only in working out another. | Text | No | [DRQ009](#drq009) |

#### Product Label Items (SBJ007)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr045"></a>ATR045<br>**Type**<br>ProductLabelItemsType | Which label item this is. | One of: Label items | Yes | [DRQ007](#drq007) |
| <a id="atr047"></a>ATR047<br>**Text**<br>ProductLabelItemsText | What the pack prints for this item, exactly as printed. It is empty where the market requires the item and the pack does not yet print it. | Long text | No | [DRQ007](#drq007) |
| <a id="atr090"></a>ATR090<br>**Language**<br>ProductLabelItemsLanguage | The language the item is printed in. | One of: Languages | Yes | [DRQ025](#drq025) |
| <a id="atr105"></a>ATR105<br>**Required**<br>ProductLabelItemsRequired | Whether the market requires this item on the pack of this product, as the regulatory lead reads the market's published rules. | Yes or no | Yes | [DRQ007](#drq007) |
| <a id="atr106"></a>ATR106<br>**Provision**<br>ProductLabelItemsProvision | The article or section of the market's law that requires the item, where it is required. | Text | No | [DRQ007](#drq007) |

#### Product Claims (SBJ008)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr048"></a>ATR048<br>**Type**<br>ProductClaimsType | What kind of claim this is: a content claim, a comparison, a health claim, a reduction of disease risk claim or an absence claim. | One of: Kinds of claim | Yes | [DRQ010](#drq010) · [DRQ033](#drq033) |
| <a id="atr050"></a>ATR050<br>**Wording**<br>ProductClaimsWording | The claim as it appears on the pack, word for word. | Text | Yes | [DRQ010](#drq010) |
| <a id="atr051"></a>ATR051<br>**Condition**<br>ProductClaimsCondition | The condition the claim rests on and the figure it requires, such as at least a set share of the daily intake in a serving, or, for a health claim, its conditions of use and the statements that must accompany it. | Long text | Yes | [DRQ010](#drq010) · [DRQ033](#drq033) |
| <a id="atr097"></a>ATR097<br>**Nutrient Type**<br>ProductClaimsNutrientType | The nutrient the claim is about, where it is about one, such as sugars for a claim of reduced sugar. It lets the claims that a change to a nutrient reaches be found. | One of: Nutrients | No | [DRQ010](#drq010) · [DRQ009](#drq009) |
| <a id="atr099"></a>ATR099<br>**Authorisation**<br>ProductClaimsAuthorisation | The authorisation the claim relies on where one is needed: its entry on the register of authorised claims, the regulation under which FDA authorises it, or the notice given to FDA. | Text | No | [DRQ033](#drq033) |
| <a id="atr107"></a>ATR107<br>**Comparison Basis**<br>ProductClaimsComparisonBasis | What a comparison claim is measured against: the named product, or the range of foods taken into account, such as the average of leading brands, and the category of foods the comparison is made within. | Text | No | [DRQ010](#drq010) |

#### Product Shelf Lives (SBJ009)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr053"></a>ATR053<br>**Days**<br>ProductShelfLivesDays | How many days the product, ingredient or part-made good lasts under the stated storage condition. The figure held is the shorter of the safe life and the quality life, which are not held separately. | Whole number | Yes | [DRQ013](#drq013) |
| <a id="atr054"></a>ATR054<br>**Storage Condition**<br>ProductShelfLivesStorageCondition | The storage the figure assumes, such as chilled or ambient, and whether the pack is open. | Text | Yes | [DRQ013](#drq013) |
| <a id="atr055"></a>ATR055<br>**Date Mark Type**<br>ProductShelfLivesDateMarkType | Which kind of date mark the product carries: use-by or best-before. It is left empty where the item carries no date mark, such as an ingredient or a product sold where none is required. | One of: Date marks | No | [DRQ013](#drq013) |
| <a id="atr095"></a>ATR095<br>**Minimum Temperature**<br>ProductShelfLivesMinimumTemperature | The temperature, in degrees Celsius, below which the product must not be kept under this storage condition, for example because it spoils or freezes when colder. Left blank where no lower limit is stated. | Number | No | [DRQ030](#drq030) |
| <a id="atr096"></a>ATR096<br>**Maximum Temperature**<br>ProductShelfLivesMaximumTemperature | The temperature, in degrees Celsius, above which the product must not be kept under this storage condition, for example because it loses quality or becomes unsafe when warmer. Left blank where no upper limit is stated. | Number | No | [DRQ030](#drq030) |
| <a id="atr113"></a>ATR113<br>**Applies From**<br>ProductShelfLivesAppliesFrom | The first day this shelf life applies, so that the shelf life in force on a past date can be read. | Date | Yes | [DRQ013](#drq013) |
| <a id="atr114"></a>ATR114<br>**Applies Until**<br>ProductShelfLivesAppliesUntil | The last day this shelf life applies. It is empty while the shelf life is still in force. | Date | No | [DRQ013](#drq013) |

#### Product Origins (SBJ010)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr056"></a>ATR056<br>**Country**<br>ProductOriginsCountry | The country the product or ingredient is declared to come from. | One of: Country codes | Yes | [DRQ018](#drq018) |
| <a id="atr057"></a>ATR057<br>**Basis**<br>ProductOriginsBasis | What the origin statement rests on, such as a supplier's declaration or an audit. | Text | No | [DRQ018](#drq018) |
| <a id="atr115"></a>ATR115<br>**Applies From**<br>ProductOriginsAppliesFrom | The first day this origin applies, so that the origin in force on a past date can be read. | Date | Yes | [DRQ018](#drq018) |
| <a id="atr116"></a>ATR116<br>**Applies Until**<br>ProductOriginsAppliesUntil | The last day this origin applies. It is empty while the origin is still in force. | Date | No | [DRQ018](#drq018) |

#### Product Fraud Assessments (SBJ011)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr058"></a>ATR058<br>**Assessed On**<br>ProductFraudAssessmentsAssessedOn | The date the ingredient was assessed for fraud risk. | Date | Yes | [DRQ015](#drq015) |
| <a id="atr059"></a>ATR059<br>**Outcome**<br>ProductFraudAssessmentsOutcome | What the assessment found: how likely the ingredient is to be tampered with or swapped. | Long text | Yes | [DRQ015](#drq015) |
| <a id="atr060"></a>ATR060<br>**Factors**<br>ProductFraudAssessmentsFactors | What the judgement rested on, such as the length of the supply chain, the value of the ingredient and any history of substitution. | Long text | No | [DRQ015](#drq015) |
| <a id="atr061"></a>ATR061<br>**Control**<br>ProductFraudAssessmentsControl | The extra checks or testing the assessment calls for. | Long text | No | [DRQ015](#drq015) |

#### Product Identity Changes (SBJ012)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr062"></a>ATR062<br>**Made On**<br>ProductIdentityChangesMadeOn | The date the change was made to the product. | Date | Yes | [DRQ006](#drq006) |
| <a id="atr063"></a>ATR063<br>**Made New Product**<br>ProductIdentityChangesMadeNewProduct | Whether the change made a different product, rather than a new version of what goes into the same one. A recipe change makes a different product only when it altered the list of ingredients or an allergen statement, or moved a declared nutrition value beyond the market's tolerance, and customers were expected to notice; a change of net content, size, pack count or a certification mark that matters to the buyer always does, and so does a recipe whose ingredients or quantities differ between markets (the design's reading, open: SCQ006). | Yes or no | Yes | [DRQ006](#drq006) |
| <a id="atr064"></a>ATR064<br>**Reason**<br>ProductIdentityChangesReason | What the change was and which rule decided that it made a different product or did not. | Long text | Yes | [DRQ006](#drq006) |
| <a id="atr100"></a>ATR100<br>**Altered Declared Information**<br>ProductIdentityChangesAlteredDeclaredInformation | For a change to a recipe, whether the change altered something the pack must show: the list of ingredients or an allergen statement, or a declared nutrition value by more than the market's tolerance allows. It is the first of the two tests for a recipe change and is not the decision itself, which is recorded separately. | Yes or no | No | [DRQ006](#drq006) |
| <a id="atr101"></a>ATR101<br>**Customers Expected To Notice**<br>ProductIdentityChangesCustomersExpectedToNotice | For a change to a recipe, whether the business expected its customers or shoppers to tell the difference after the change. It is the second of the two tests for a recipe change, and the business decides it. | Yes or no | No | [DRQ006](#drq006) |

#### Document (SBJ016)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr065"></a>ATR065<br>**Name**<br>DocumentName | The name or reference the document is known by. | Text | Yes | [DRQ012](#drq012) |
| <a id="atr066"></a>ATR066<br>**Type**<br>DocumentType | What kind of document it is: a certificate of analysis, a change notice, a certification document or a specification sheet. | One of: Kinds of document | Yes | [DRQ012](#drq012) |
| <a id="atr067"></a>ATR067<br>**Issued On**<br>DocumentIssuedOn | The date the issuer issued the document. | Date | Yes | [DRQ012](#drq012) |

#### Document Declarations (SBJ017)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr068"></a>ATR068<br>**Property**<br>DocumentDeclarationsProperty | The property the document states, such as an allergen content or a moisture level. | Text | Yes | [DRQ012](#drq012) |
| <a id="atr069"></a>ATR069<br>**Value**<br>DocumentDeclarationsValue | The value the document states for that property, exactly as stated, with its unit. | Text | Yes | [DRQ012](#drq012) |
| <a id="atr102"></a>ATR102<br>**Verified**<br>DocumentDeclarationsVerified | Whether the organisation checked this statement, or took it on the supplier's word. | Yes or no | Yes | [DRQ012](#drq012) |

#### Product Markets (SBJ019)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr079"></a>ATR079<br>**Region**<br>ProductMarketsRegion | The region of the world the product is intended to be sold in, when the market is a region and not a single country. Exactly one of the region and the country is given. | One of: Wider markets | No | [DRQ023](#drq023) |
| <a id="atr080"></a>ATR080<br>**Country**<br>ProductMarketsCountry | The country the product is intended to be sold in, when the market is a single country. Exactly one of the country and the region is given. | One of: Country codes | No | [DRQ023](#drq023) |
| <a id="atr081"></a>ATR081<br>**Sold From**<br>ProductMarketsSoldFrom | The first day of the period: the day the product goes on sale in the market, or the day a change to its label items or claims applies. From this day the label items and claims held for the period apply. | Date | Yes | [DRQ023](#drq023) |
| <a id="atr082"></a>ATR082<br>**Sold Until**<br>ProductMarketsSoldUntil | The last day this period applies. If the product is still on sale, the next period starts the day after; if it is not, nothing is sold there afterwards. | Date | No | [DRQ023](#drq023) |

#### Product Channels (SBJ020)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr083"></a>ATR083<br>**Type**<br>ProductChannelsType | The kind of trade the product is sold through: grocery, food service, online and so on. | One of: Sales channels | Yes | [DRQ023](#drq023) |
| <a id="atr084"></a>ATR084<br>**Sold From**<br>ProductChannelsSoldFrom | The day the channel opens for the product in the market, so that buying through it can begin. | Date | Yes | [DRQ023](#drq023) |
| <a id="atr085"></a>ATR085<br>**Sold Until**<br>ProductChannelsSoldUntil | The day the channel closes for the product in the market, after which buyers cannot use it. | Date | No | [DRQ023](#drq023) |

#### Product Images (SBJ021)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr086"></a>ATR086<br>**Side**<br>ProductImagesSide | The side of the product the picture shows. | One of: Sides of a product picture | Yes | [DRQ027](#drq027) |
| <a id="atr087"></a>ATR087<br>**File Reference**<br>ProductImagesFileReference | Where the picture file is held. | Text | Yes | [DRQ027](#drq027) |
| <a id="atr088"></a>ATR088<br>**File Type**<br>ProductImagesFileType | The kind of file the picture is held as. | One of: Picture file types | Yes | [DRQ027](#drq027) |
| <a id="atr089"></a>ATR089<br>**Current From**<br>ProductImagesCurrentFrom | The date from which the picture is the current one for that side. | Date | Yes | [DRQ027](#drq027) |

#### Product CPG Definition (SBJ022)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr018"></a>ATR018<br>**Legal Name**<br>ProductCPGDefinitionLegalName | The name the food must be given by law on the pack, where it differs from the name it is sold under. | Text | No | [DRQ007](#drq007) |
| <a id="atr019"></a>ATR019<br>**Net Quantity**<br>ProductCPGDefinitionNetQuantity | How much food the pack contains, as declared on the pack, in the unit stated with it. | Number | No | [DRQ006](#drq006) · [DRQ007](#drq007) |
| <a id="atr020"></a>ATR020<br>**Unit Of Measure**<br>ProductCPGDefinitionUnitOfMeasure | The unit the declared net quantity is measured in. | One of: Units of measure | No | [DRQ006](#drq006) · [DRQ007](#drq007) |
| <a id="atr098"></a>ATR098<br>**CPG Product Type**<br>ProductCPGDefinitionCPGProductType | Whether the product is a Logical product, a grouping of related sizes and packs that is never sold, or a Local product, a variant of a logical product that can be sold, chosen from a list. It is recorded only for a product that groups variants or is one; a product with no variants is simply a product and has no kind. | One of: Kinds of consumer goods product | No | [DRQ032](#drq032) · [DRQ019](#drq019) |

#### Product Composition (relationship) (REL001)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr001"></a>ATR001<br>**Quantity Used**<br>ProductCompositionQuantityUsed | How much of the ingredient or packaging item is used to make the amount of the product that the formulation version states, in the unit given beside it. | Number | Yes | [DRQ001](#drq001) · [DRQ003](#drq003) · [DRQ009](#drq009) |
| <a id="atr002"></a>ATR002<br>**Unit Of Measure**<br>ProductCompositionUnitOfMeasure | The unit the quantity used is measured in. | One of: Units of measure | Yes | [DRQ001](#drq001) |
| <a id="atr003"></a>ATR003<br>**Formulation Version**<br>ProductCompositionFormulationVersion | The version of the formulation this line belongs to, as kept on the product's formulation versions. | Text | Yes | [DRQ001](#drq001) |
| <a id="atr004"></a>ATR004<br>**Declaration Order**<br>ProductCompositionDeclarationOrder | Where a food ingredient falls in the declared list for the product, heaviest first. A packaging item has no place in the list. It is worked out from the quantities used where they are weights, and stated by the organisation where they are not. | Whole number | No | [DRQ003](#drq003) |
| <a id="atr005"></a>ATR005<br>**May Be Listed Last**<br>ProductCompositionMayBeListedLast | Whether the ingredient may be listed at the end of the ingredient list, because it is under two per cent or a spice mix where none stands out. | Yes or no | No | [DRQ003](#drq003) |

#### Product Variants (relationship) (REL002)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr015"></a>ATR015<br>**Difference Type**<br>ProductVariantsDifferenceType | What makes the variant differ from the other variants of its logical product: its size, its format or its pack count. | One of: Ways variants differ | Yes | [DRQ006](#drq006) |
| <a id="atr016"></a>ATR016<br>**Difference Value**<br>ProductVariantsDifferenceValue | The value on that dimension for this variant, such as 200 grams or a pack of six. | Text | Yes | [DRQ006](#drq006) |

#### Product Alternatives (relationship) (REL003)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr006"></a>ATR006<br>**Conditions**<br>ProductAlternativesConditions | The conditions under which the alternative may stand in for the ingredient. | Long text | No | [DRQ004](#drq004) |
| <a id="atr007"></a>ATR007<br>**Label Consequence**<br>ProductAlternativesLabelConsequence | What using the alternative changes on the label, such as an extra allergen or a different order of ingredients. | Long text | Yes | [DRQ004](#drq004) |

#### Product Claim Comparators (relationship) (REL004)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr009"></a>ATR009<br>**Difference**<br>ProductClaimComparatorsDifference | The relative difference between the claiming product and a named comparator, as a percentage, worked out from their declared values. It is worked out from the facts it names and is never typed in. | Number | No | [DRQ010](#drq010) |

#### Product Authorised Sources (relationship) (REL005)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr010"></a>ATR010<br>**Programme**<br>ProductAuthorisedSourcesProgramme | The programme under which the supplier is authorised to supply this ingredient or packaging item. | Text | Yes | [DRQ014](#drq014) |
| <a id="atr011"></a>ATR011<br>**Suspended On**<br>ProductAuthorisedSourcesSuspendedOn | The date the authorisation was suspended, where it has been. | Date | No | [DRQ014](#drq014) |

#### Product Certifications (relationship) (REL006)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr012"></a>ATR012<br>**Scheme**<br>ProductCertificationsScheme | The certification scheme the certification is held under. | Text | Yes | [DRQ016](#drq016) |
| <a id="atr013"></a>ATR013<br>**Certificate Number**<br>ProductCertificationsCertificateNumber | The number the certifying body gave the certification. | Text | No | [DRQ016](#drq016) |
| <a id="atr121"></a>ATR121<br>**Revoked On**<br>ProductCertificationsRevokedOn | The date the certification was revoked, where it has been. | Date | No | [DRQ016](#drq016) |

#### Product Responsible Businesses (relationship) (REL007)

| Attribute | What it holds | Type of answer | Required | Serves |
|---|---|---|---|---|
| <a id="atr091"></a>ATR091<br>**Region**<br>ProductResponsibleBusinessesRegion | The region the named business is responsible in, when the pack serves a region and not a single country. Exactly one of the region and the country is given. | One of: Wider markets | No | [DRQ026](#drq026) |
| <a id="atr092"></a>ATR092<br>**Country**<br>ProductResponsibleBusinessesCountry | The country the named business is responsible in, when the pack serves a single country. Exactly one of the country and the region is given. | One of: Country codes | No | [DRQ026](#drq026) |

## Appendix A — Sources

Every requirement rests on at least one of these. Each title links to the source.

| ID | Source | Organisation | Type | Why it is included | Supports |
|---|---|---|---|---|---|
| SRC001 | [The GTIN management handbook](https://www.gs1uk.org/sites/default/files/The_GTIN_management_handbook.pdf) | GS1 UK | Industry standard | The external rule for when a change makes a different product rather than a new version of the same one. | [REQ008](#req008) · [REQ009](#req009) · [REQ010](#req010) · [REQ011](#req011) · [REQ033](#req033) · [REQ035](#req035) · [REQ043](#req043) · [REQ052](#req052) |
| SRC002 | [GTIN allocation rules](https://www.gs1nz.org/assets/Resources/Services/GS1NZ_Fact-sheet-gtin-allocation-rules.-V2.pdf) | GS1 New Zealand | Industry standard | Defines formulation in the identity rules, tying what a product is made from to what it is. | [REQ001](#req001) · [REQ002](#req002) · [REQ005](#req005) · [REQ008](#req008) · [REQ009](#req009) · [REQ011](#req011) · [REQ035](#req035) · [REQ052](#req052) |
| SRC003 | [Labelling requirements for packaged food products: the ingredients list](https://www.bromley.gov.uk/leaflet/323910/3/733/d) | London Borough of Bromley Trading Standards | Regulator or law | The clearest statement that an ingredient made of other ingredients must still show what is inside it. It is the labelling rule that makes composition a structural requirement rather than a convenience. | [REQ003](#req003) · [REQ004](#req004) · [REQ005](#req005) · [REQ007](#req007) |
| SRC004 | [Labeling Requirements — ingredients](https://library.regask.com/docs/4-labeling-requirements-78) | Regask | Industry practice | Fixes the basis of the order — weight at the time of use, not weight in the finished product. | [REQ002](#req002) · [REQ004](#req004) |
| SRC005 | [Labeling Requirements — nutrition declaration](https://library.regask.com/docs/4-labeling-requirements-49) | Regask | Industry practice | Names exactly which values must be declared, and on what basis. | [REQ014](#req014) · [REQ055](#req055) |
| SRC006 | [Pre-packaged food labels](https://teagasc.ie/wp-content/uploads/media/website/rural-economy/rural-development/diversification/5-Pre-Packaged-Food-Labels.pdf) | Teagasc | Regulator or law | The full set of what must appear on pack, which is the set the model must be able to produce. | [REQ012](#req012) · [REQ021](#req021) · [REQ026](#req026) |
| SRC007 | [Food labelling](https://gimb.public.lu/en/gesond-iessen/bien-manger/etiquettage-nutritionnel.html) | Luxembourg Ministry of Health (GIMB) | Regulator or law | Establishes that what may not be said is as governed as what must be, and that some requirements vary by market. | [REQ012](#req012) · [REQ019](#req019) · [REQ020](#req020) |
| SRC008 | [FDA Releases Draft Compliance Policy Guide for Major Food Allergen Labeling and Cross-contact](https://www.hoganlovells.com/en/publications/fda-releases-draft-compliance-policy-guide-for-major-food-allergen-labeling-and-cross-contact) | Hogan Lovells | Industry practice | Establishes that an allergen is declared by its source food, including where it arrives inside another ingredient. | [REQ013](#req013) |
| SRC009 | [CPG Sec. 555.250 Labeling and Preventing Cross-contact of Common Food Allergens](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cpg-sec-555250-statement-policy-labeling-and-preventing-cross-contact-common-food-allergens) | US Food and Drug Administration | Regulator or law | The US regulator's own statement of the allergen declaration duty. | [REQ013](#req013) |
| SRC010 | [The Fundamentals of Food Product Labeling and Packaging](https://foodlabelmaker.com/gb/regulatory-hub/fda/food-labeling-packaging/) | Food Label Maker | Industry practice | Confirms the same ordering rule applies in the United States, so the model's structure is not tied to one market. | [REQ004](#req004) · [REQ020](#req020) |
| SRC011 | [EuroFIR recipe calculation guideline](https://www.eurofir.org/wp-admin/wp-content/uploads/2015/12/EUROFIR-RECIPE-GUIDELINE_FINAL.pdf) | European Food Information Resource Association | Industry standard | The source for nutrition having three possible bases rather than one, and for declared values being averages within tolerance. | [REQ009](#req009) · [REQ014](#req014) · [REQ015](#req015) · [REQ016](#req016) |
| SRC015 | [Supplier management and food safety](https://www.bsigroup.com/globalassets/localfiles/vi-vn/news/CE%20Marking/bsi_supplier_management_food_assessment_a4_brochure_en_in_092019_web.pdf) | BSI | Industry standard | Establishes that supplier authorisation is per material rather than per supplier, and that packaging counts. | [REQ001](#req001) · [REQ022](#req022) · [REQ027](#req027) · [REQ028](#req028) · [REQ033](#req033) |
| SRC016 | [Vulnerability Assessment for Food Fraud](https://www.nsf.org/za/en/training/series/brcgs-vulnerability-assessment-for-food-fraud) | NSF | Industry standard | The obligation to assess each ingredient for fraud, which the model must hold per ingredient rather than per supplier. | [REQ023](#req023) · [REQ029](#req029) · [REQ030](#req030) |
| SRC017 | [Food Fraud: Vulnerability Assessment Checklist](https://www.highspeedtraining.co.uk/hub/food-vulnerability-assessment-checklist/) | High Speed Training | Industry practice | Confirms the assessment is per ingredient and produces controls, not just a score. | [REQ029](#req029) · [REQ030](#req030) |
| SRC018 | [Traceability for BRC and acceptance of SALSA (quoting BRCGS Issue 9, clause 3.5.1.2)](https://www.salsafood.co.uk/news/add0d885-6016-4280-9ce9-820cc152bc39-354) | SALSA (a UK food safety scheme) | Industry standard | The food industry standard's own wording on authorising suppliers. It shows that authorisation covers packaging as well as ingredients and rests on evidence. | [REQ027](#req027) |
| SRC019 | [Guide to batch tracking](https://www.cleverence.com/amp/articles/business-blogs/guide-batch-tracking-5829/) | Cleverence | Industry practice | A supplier's guide, used only to show that a supplier's statement about what it supplied is a document the organisation holds and can point to. | [REQ007](#req007) · [REQ031](#req031) |
| SRC020 | [Supplier Change Control Failures During Food Substitutions](https://humanfocus.co.uk/blog/supplier-change-control-failures-during-food-substitutions/) | Human Focus | Industry practice | Shows that a substitute ingredient is a change to several linked records at once, which is why the design keeps what an alternative changes on the label. | [REQ006](#req006) · [REQ032](#req032) |
| SRC021 | [SQF 2.3.2.4 supplier notification of product composition changes](https://www.ifsqn.com/forum/index.php/topic/50089-sqf-2324-supplier-notification-of-product-composition-changes/) | IFSQN (Institute of Food Safety and Quality Network) forum | Industry practice | Quotes the supplier-notification clause of an audit standard as discussed in a practitioner forum. It adds how the clause is applied in practice. | [REQ032](#req032) |
| SRC022 | [Shelf life: best before and use by dates](https://www.fsai.ie/Business-Advice/Running-a-Food-Business/Food-Safety-and-Hygiene/Shelf-life/Shelf-life-Best-before-and-Use-by-Dates) | Food Safety Authority of Ireland | Regulator or law | The regulator's own account of the two kinds of date mark and who chooses between them. | [REQ026](#req026) |
| SRC023 | [Guidance on date marking and related food information: part 1 (date marking)](https://efsa.europa.eu/en/efsajournal/pub/6306) | European Food Safety Authority | Regulator or law | Establishes that a shelf life depends on storage conditions and is decided for each product. | [REQ024](#req024) |
| SRC024 | [Industry Guidance on Setting Product Shelf-Life](https://www.fdfscotland.org.uk/globalassets/resources/publications/guidance/shelf-life-guidance.pdf) | Food and Drink Federation Scotland | Industry practice | Industry guidance that a shelf life belongs to ingredients and part-made goods as well as to what is sold. | [REQ025](#req025) |
| SRC025 | [Determining shelf life](https://cdnmedia.eurofins.com/european-west/media/jtgbfkxv/eurofins-determining-shelf-life-ftuki102.pdf) | Eurofins Food Testing UK | Industry practice | States what limits a shelf life. | [REQ024](#req024) |
| SRC026 | [BRCGS Issue 9 implementation guide: UK retail](https://ascfoodsafety.com/?p=39508) | ASC Food Safety | Industry practice | Ties supplier authorisation to specifications, certificates of analysis and authenticity controls. It is a consultancy's summary of the standard, not the standard itself. | [REQ022](#req022) · [REQ023](#req023) · [REQ031](#req031) |
| SRC027 | [Regulation (EU) No 1169/2011, Annex II: substances or products causing allergies or intolerances](https://www.legislation.gov.uk/eur/2011/1169/annex/II) | legislation.gov.uk (UK-published text of the EU Regulation) | Regulator or law | The European allergen list, which the design carries beside the United States list. | [REQ013](#req013) · [REQ020](#req020) · [REQ040](#req040) · [REQ047](#req047) |
| SRC028 | [Frequently asked questions: food allergen labeling guidance for industry](https://www.fda.gov/food/food-allergensgluten-free-guidance-documents-regulatory-information/frequently-asked-questions-food-allergen-labeling-guidance-industry) | US Food and Drug Administration | Regulator or law | The current United States position on which tree nuts must be declared, which differs from the European list of nuts. | [REQ013](#req013) · [REQ020](#req020) · [REQ040](#req040) · [REQ045](#req045) · [REQ047](#req047) |
| SRC029 | [The FASTER Act: sesame as a major food allergen](https://www.canr.msu.edu/news/the-faster-act-sesame-as-major-food-allergen) | Michigan State University Extension | Industry practice | Fixes the United States list at nine allergens and the date sesame joined it. | [REQ013](#req013) |
| SRC030 | [ProductGroup](https://schema.org/ProductGroup) | Schema.org | Reference model | The published model for a grouping of sizes and formats above the products that are sold. | [REQ008](#req008) · [REQ035](#req035) |
| SRC035 | [EU Trade Item Implementation Guideline, Release 1.5](https://gs1.eu/wp-content/uploads/2024/11/GS1inEU_Trade_Item_Implementation_Guideline_v1.5.pdf) | GS1 in Europe | Industry standard | The external rule for naming a market by country or by a wider area. | [REQ039](#req039) |
| SRC036 | [T4452 Trade item trade channel code](https://gs1.se/en/guides/documentation/code-lists/t4452-trade-item-trade-channel-code/) | GS1 Sweden | Industry standard | The published list of the kinds of trade a product is sold through. | [REQ039](#req039) |
| SRC037 | [tradeItemTradeChannelCode (BMS ID 65)](https://gdsn.gs1-germany.de/BMSattribute?id=65) | GS1 Germany | Industry standard | Shows that one product may be sold through several channels. | [REQ039](#req039) |
| SRC038 | [GS1 Product Image Specification Standard](https://ref.gs1.org/standards/product-image-specification/) | GS1 | Industry standard | The external rule for what identifies a picture of a product. | [REQ043](#req043) |
| SRC039 | [Allergen labelling for food manufacturers](https://www.gov.uk/government/publications/allergen-labelling-for-food-manufacturers/allergen-labelling-for-food-manufacturers) | UK Government, Food Standards Agency | Regulator or law | The United Kingdom's own allergen list, held apart from the European Union's. | [REQ020](#req020) · [REQ040](#req040) · [REQ047](#req047) |
| SRC041 | [Language and presentation of food information](https://food.ec.europa.eu/food-safety/labelling-and-nutrition/food-information-consumers-legislation/language-and-presentation-food-information_en) | European Commission | Regulator or law | Why the language of each label item depends on the country it is sold in. | [REQ041](#req041) |
| SRC042 | [Regulation (EU) No 1169/2011, Article 8](https://www.legislation.gov.uk/eur/2011/1169/article/8/data.htm) | UK Government (legislation.gov.uk) | Regulator or law | Why the business named on a pack depends on the market, and that a business must carry a change to an ingredient through to its label. | [REQ006](#req006) · [REQ031](#req031) · [REQ042](#req042) |
| SRC043 | [Food Allergies](https://www.fda.gov/food/food-labeling-nutrition/food-allergies) | US Food and Drug Administration | Regulator or law | The US rule that an allergen may be declared as possibly present, and that doing so is voluntary. | [REQ045](#req045) |
| SRC044 | [Precautionary allergen labelling](https://www.gov.uk/government/publications/precautionary-allergen-labelling/precautionary-allergen-labelling) | UK Government, Food Standards Agency | Regulator or law | The UK rule for a statement that an allergen may be present. | [REQ045](#req045) |
| SRC045 | [No more going nuts on food allergen labelling](https://www.fao.org/newsroom/story/no-more-going-nuts-on-food-allergen-labelling/en) | Food and Agriculture Organization of the United Nations | Industry practice | A news report on the Codex guidelines for stating an allergen as possibly present. It summarises the guidelines and is not the guidelines themselves. | [REQ045](#req045) |
| SRC046 | [Regulation (EU) No 1169/2011, Article 9: list of mandatory particulars](https://www.legislation.gov.uk/eur/2011/1169/chapter/IV/adopted) | legislation.gov.uk (UK-published text of the EU Regulation) | Regulator or law | The European rule that storage conditions are printed on the pack. | [REQ046](#req046) · [REQ054](#req054) |
| SRC047 | [Questions and answers on the application of Regulation (EU) No 1169/2011](https://www.fsai.ie/getmedia/21d61e0e-f402-4ce5-a683-0d42b8044529/Information-regulation-Commission-qanda.pdf) | European Commission, Health and Consumer Directorate-General | Regulator or law | How the European storage-condition rule applies to the pack. | [REQ046](#req046) |
| SRC048 | [Guidance for industry: labeling of foods that need refrigeration by consumers](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-labeling-foods-need-refrigeration-consumers) | US Food and Drug Administration | Regulator or law | The US rule that a food needing refrigeration says so on its pack. | [REQ046](#req046) |
| SRC049 | [Food allergen labelling and information requirements technical guidance](https://www.gov.uk/government/publications/food-allergen-labelling-and-information-requirements-technical-guidance/food-allergen-labelling-and-information-requirements-technical-guidance) | Food Standards Agency | Regulator or law | The regulator's statement of which law applies in Northern Ireland, and that the same fourteen allergens are listed there. | [REQ040](#req040) |
| SRC050 | [Regulation (EC) No 1924/2006, Article 2: definitions](https://legislation.gov.uk/eur/2006/1924/article/2/data.htm) | UK Government (legislation.gov.uk) | Regulator or law | What each of the three kinds of claim means in law. A comparison is a form of nutrition claim. | [REQ048](#req048) |
| SRC051 | [Regulation (EC) No 1924/2006, Chapter IV: health claims](https://www.legislation.gov.uk/eur/2006/1924/chapter/IV) | UK Government (legislation.gov.uk) | Regulator or law | The authorisation a health claim needs, and what must accompany it. | [REQ049](#req049) · [REQ051](#req051) |
| SRC052 | [Nutrition and health claims from 1 January 2021](https://www.gov.uk/government/publications/nutrition-and-health-claims-from-1-january-2021) | Department of Health and Social Care | Regulator or law | Where the authorisation for a claim in Great Britain is held. | [REQ049](#req049) |
| SRC053 | [Label Claims for Food & Dietary Supplements](https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/label-claims-food-dietary-supplements) | US Food and Drug Administration | Regulator or law | The kinds of claim a pack can make in the United States. | [REQ048](#req048) |
| SRC054 | [Structure/Function Claims](https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/structurefunction-claims) | US Food and Drug Administration | Regulator or law | What a structure/function claim is and when FDA must be told of it. | [REQ050](#req050) |
| SRC055 | [Authorized Health Claims That Meet the Significant Scientific Agreement (SSA) Standard](https://www.fda.gov/food/food-labeling-nutrition/authorized-health-claims-meet-significant-scientific-agreement-ssa-standard) | US Food and Drug Administration | Regulator or law | That a United States health claim needs FDA authorisation. | [REQ050](#req050) |
| SRC056 | [Regulation (EU) No 1169/2011, Annex VII, Part A](https://www.legislation.gov.uk/eur/2011/1169/annex/VII) | UK Government (legislation.gov.uk) | Regulator or law | The rule behind the order ingredients are listed in, and the exception for small amounts. | [REQ004](#req004) |
| SRC057 | [Regulation (EC) No 1924/2006, Chapter III: nutrition claims](https://www.legislation.gov.uk/eur/2006/1924/chapter/III) | UK Government (legislation.gov.uk) | Regulator or law | The conditions a nutrition claim must meet, and what a comparison must hold. | [REQ017](#req017) · [REQ018](#req018) |
| SRC058 | [Regulation (EC) No 1924/2006, Article 7: nutrition labelling](https://legislation.gov.uk/eur/2006/1924/article/7/data.xht) | UK Government (legislation.gov.uk) | Regulator or law | That a claim obliges the label to carry the figure behind it. | [REQ017](#req017) |
| SRC059 | [21 CFR 101.13: nutrient content claims, general principles](https://www.law.cornell.edu/cfr/text/21/101.13) | Legal Information Institute, Cornell Law School (text of the regulation) | Regulator or law | The conditions a nutrient content claim must meet in the United States, and what a comparison must state. | [REQ017](#req017) · [REQ018](#req018) |
| SRC060 | [GTIN decision support tool: declared net content](https://gs1.org/1/gtinrules/en/rule/266/declared-net-content) | GS1 | Industry standard | The identity rule for a change to the net quantity of a product. | [REQ052](#req052) |
| SRC061 | [Shelf-life guidance for food businesses, version 1.2 (March 2025)](https://www.foodstandards.gov.scot/downloads/Shelf-life_guidance_2025.pdf) | Food Standards Scotland | Regulator or law | Why the shelf life of an ingredient has to be known: it limits the shelf life of what is made from it. | [REQ025](#req025) |
| SRC063 | [21 CFR 117.415: responsibilities of the receiving facility](https://www.law.cornell.edu/cfr/text/21/117.415) | Legal Information Institute, Cornell Law School (text of the regulation) | Regulator or law | That a buyer may rely on a supplier's statement only to the extent it has checked it, so the model records both. | [REQ031](#req031) |
| SRC064 | [SQF Food Safety Code: Food Manufacturing, Edition 10, requirement 2.3.2.4](https://www.sqfi.com/the-sqf-code/choose-your-code/library-of-codes/food-manufacturing) | Safe Quality Food Institute | Industry standard | The certification scheme's own wording on what a supplier must tell the buyer. | [REQ032](#req032) |
| SRC065 | [GTIN decision support tool: declared formulation or functionality](https://gs1.org/1/gtinrules/en/rule/263/declared-formulation-or-functionality) | GS1 | Industry standard | The identity rule for a change to what goes into a product. | [REQ009](#req009) · [REQ053](#req053) · [REQ058](#req058) |
| SRC066 | [GTIN Management Standard](https://ref.gs1.org/standards/gtin-management) | GS1 | Industry standard | The standard that the identity rules come from. | [REQ009](#req009) · [REQ010](#req010) · [REQ058](#req058) |
| SRC067 | [GTIN decision support tool: trade item supplied in new size](https://www.gs1.org/1/gtinrules/en/rule/139/trade-item-supplied-in-new-size) | GS1 | Industry standard | The identity rule for a change of size. | [REQ052](#req052) |
| SRC068 | [GTIN decision support tool: specifications vary within parameters](https://www.gs1.org/1/gtinrules/en/rule/144/specifications-vary-within-parameters) | GS1 | Industry standard | Why a change within limits the business has set is still the same product. | [REQ010](#req010) · [REQ053](#req053) |
| SRC069 | [Regulation (EU) No 1169/2011, Articles 30 to 33: the nutrition declaration](https://www.legislation.gov.uk/eur/2011/1169/chapter/IV/section/3/data.html) | European Union and United Kingdom (retained law) | Regulator or law | The nutrients and the quantity they are stated for in the European Union and the United Kingdom. | [REQ055](#req055) |
| SRC070 | [21 CFR 101.9: nutrition labeling of food](https://www.law.cornell.edu/cfr/text/21/101.9) | United States | Regulator or law | The nutrients and the quantity they are stated for in the United States. | [REQ055](#req055) · [REQ057](#req057) · [REQ059](#req059) |
| SRC071 | [21 CFR Part 101, Subpart A: general provisions of food labeling](https://www.law.cornell.edu/cfr/text/21/part-101/subpart-A) | United States | Regulator or law | The items a pack must show in the United States. | [REQ054](#req054) |
| SRC072 | [Working with the food industry to reduce confusion over date labels](https://www.fda.gov/news-events/fda-voices-perspectives-fda-leadership-and-experts/working-food-industry-reduce-confusion-over-date-labels/) | United States Food and Drug Administration | Regulator or law | That a date mark is required in the United States only for infant formula, so the items a pack must show differ by market. | [REQ054](#req054) |
| SRC073 | [Commission Implementing Regulation (EU) No 828/2014: requirements for the provision of information on the absence or reduced presence of gluten in food](https://www.legislation.gov.uk/eur/2014/828/data.html) | European Union and United Kingdom (retained law) | Regulator or law | The condition an absence claim rests on in the European Union and the United Kingdom. | [REQ048](#req048) · [REQ056](#req056) |
| SRC074 | [Questions and answers: gluten-free food labeling final rule](https://www.fda.gov/food/allergens/questions-and-answers-gluten-free-food-labeling-final-rule) | United States Food and Drug Administration | Regulator or law | The condition an absence claim rests on in the United States. | [REQ048](#req048) · [REQ056](#req056) |
| SRC075 | [21 CFR 101.60: nutrient content claims for the calorie content of foods](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-101/subpart-D/section-101.60) | United States | Regulator or law | The condition a claim of no added sugars rests on in the United States. | [REQ059](#req059) |
| SRC076 | [Regulation (EC) No 1924/2006, Annex: nutrition claims and the conditions applying to them](https://www.legislation.gov.uk/eur/2006/1924/annex) | European Union and United Kingdom (retained law) | Regulator or law | The condition a claim of no added sugars rests on in the European Union and the United Kingdom. | [REQ059](#req059) |
| SRC077 | [Regulation (EU) No 1169/2011, Annex III: foods that need further particulars on the label](https://www.legislation.gov.uk/eur/2011/1169/annex/III) | European Union and United Kingdom (retained law) | Regulator or law | The statements a pack carries because of what is in the food, in the European Union and the United Kingdom. | [REQ060](#req060) |
| SRC078 | [21 CFR 172.804: aspartame](https://www.law.cornell.edu/cfr/text/21/172.804) | United States | Regulator or law | The statement a pack carries because of what is in the food, in the United States. | [REQ061](#req061) |

