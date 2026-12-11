---
title: 'Practical Data: Data Governance Is Not the Goal'
date: '2026-11-17T10:00:00-05:00'
tags:
- Data Governance
- financial services
- data lineage
- critical data elements
- data architecture
- AI Adoption
---

# Practical Data: Data Governance Is Not the Goal

![MAOS editorial illustration of an unhappy business leader reviewing a falling chart while data engineering and governance colleagues celebrate completed Data Policy, CDE Definitions, Data Lineage and Score Cards tickets against a fragmented data ecosystem.](images/ART000035-01.png)

For many organizations, lineage, critical data elements (CDEs), ownership and controls are now non-negotiable. They matter, but they are not the outcome. The outcome is data that people can responsibly rely on to make the right decision.

Financial-services organizations have spent years formalizing ownership, quality, lineage, secure handling and explainability through centralized governance programs. For too long, organizations treated data as a technical by-product of their applications and systems rather than as a valuable asset that supports customers, markets, employees and investors. A request for a number could trigger a frantic search through spreadsheets, manually adjusted reports and competing departmental definitions. When a number could not be reproduced, the problem was too often described as a reporting issue rather than a failure to manage information responsibly.

For smaller organizations, the language of data governance can feel large, formal, intimidating and unnecessary, especially when they are not subject to explicit regulatory demands to run programs of this kind. They still need a practical way to know who owns the data behind their decisions, what it means, whether it can be relied on and how a defect will be addressed.

> Do not mistake evidence of good data governance for evidence of good data itself.

## A lineage diagram does not make a decision reliable

Lineage is important. It shows where information originated, how it changed, where a calculation was applied and which report or decision consumed the result. A well-designed lineage record helps an organization investigate a problem, assess the effect of a change, explain a material return and establish accountability.

Lineage can be complete and still lead to the wrong answer. It does not, by itself, establish that the underlying customer identity was correctly matched, that the exposure belongs to the right legal entity, that a balance has been interpreted in the right context, or that the calculation reflects the approved business policy.

The same is true of critical data elements. Naming an attribute as critical is useful because it signals that the organization should define, control and monitor it with care. But a register containing hundreds of CDEs is not evidence that those elements are consistently understood or fit for the decisions that depend on them.

Consider a customer identifier used in financial-crime monitoring, customer service and credit decisions. A governance inventory may record the identifier, its owner, its lineage and its quality rules. Those artifacts matter. Yet the operational question is more demanding: **Can the organization consistently determine which records belong to the same person or legal entity, understand the role that person plays in each relationship, protect the information appropriately, and make a timely decision without exposing someone to unnecessary risk or friction?**

If the answer is no, the governance program has produced documentation without achieving its purpose.

## What governance artifacts tell an organization

A well-designed CDE discipline provides a shared understanding of the information that enables the business, why it matters, who is accountable for it and the conditions under which it can be trusted.

CDEs and lineage give an organization much of the evidence it needs to answer the responsible-data question. A complete catalog and an attractive lineage graph do not make a decision appropriate, nor do they remove the need for sound business definitions, simpler architecture, quality controls, privacy safeguards and accountable operational practice.

## Responsible outcomes are the point

A responsible organization must be able to explain the information behind a capital calculation, liquidity position, risk exposure, customer outcome or material submission. It must be confident that a material number is not an untraceable product of manual adjustment, an undocumented spreadsheet or a local interpretation of a business term.

The intended outcome is not a larger catalog. It is an organization that can make material decisions on information that is reliable, secure, privacy-aware and understood consistently across the organization.

A better question is: **can the organization show that important decisions are made using information it understands, can explain, and can rely on?**

That question connects data governance to the things that actually matter. It asks whether a lending decision treats the customer fairly; whether a sanctions-control process identifies the right parties; whether a risk calculation represents the organization's true exposure; whether a complaints team sees the same customer history as the service team; and whether confidential information is available only to people with a legitimate reason to use it.

## Start with the decision, not the artifact

The most effective data-design work begins with an important business decision or outcome and works backward.

Take a credit decision. The organization should be able to explain which customer and legal-entity information was used, which income, collateral, affordability and risk measures applied, which policy was in force, what data was unavailable or uncertain, and who was accountable for the result. It should be able to reproduce the decision appropriately, investigate an exception and correct a defect without creating a new inconsistency elsewhere.

The organization needs definitions because customer, borrower, guarantor, exposure and affordability must mean the same thing to the business, the model, the process and the control functions. It needs controlled identifiers and relationships because a person can be a borrower, beneficial owner, director or signatory in different contexts. It needs quality requirements because a decision cannot be more reliable than the information and rules used to reach it. It needs lineage because the organization must be able to demonstrate how the information and calculation came together. It needs privacy and security controls because data that is accurate but inappropriately exposed is still badly managed.

Critical data elements and lineage are part of designing a decision the organization can explain and reproduce.

## A simpler data architecture is a governance outcome

I often wonder whether larger organizations would have better outcomes if they put as much effort into improving their enterprise data architecture as they do into mapping its current complexity for governance purposes. Unfortunately, it often feels easier to hire more data governance people than to change the underlying technology architecture. In many organizations, the same information travels through too many hops, integrations, transformations, operational stores, pipelines, warehouses and reporting layers. Each hand-off creates another copy, another local interpretation, another reconciliation and another point at which meaning can drift.

Mapping that complexity then becomes necessary and takes a considerable amount of effort. It reveals where a critical element exists, how it changes and which reports depend on it. But no amount of documentation makes unnecessary complexity harmless. A lineage diagram with fifty arrows may demonstrate control effort; it should also provoke the question of why the organization needs fifty arrows to get information to a decision-maker.

I believe governance should drive architectural simplification, reduce avoidable integration points, retire duplicated pipelines and overlapping warehouses and reconcile or replace conflicting data models. Governed data products give teams shared definitions and reusable sources for customer, account, legal-entity, transaction and risk information. Teams spend less effort rebuilding and reconciling local versions.

This does not mean every organization needs one physical database or a single central team. It means the organization should be deliberate about where information is mastered, transformed, consolidated and published. The fewer avoidable translations between inconsistent models, the easier it is to protect, explain, test and rely on the resulting data.

When an organization has thought through and simplified this architecture, much of what data governance "demands" becomes a natural outcome of how it operates. Ownership follows the business subject and product. Definitions are designed into the shared model. Lineage follows the managed sourcing, transformation and publication paths. Quality, access and privacy controls are applied once at the right boundary and reused, rather than reconstructed repeatedly in downstream reports and local data stores.

Governance still requires accountability and oversight. But it should not need to survive as a permanent parallel program whose main task is documenting the complexity created elsewhere. The architecture itself should make responsible data management the normal way of working.

## Responsible data management has several tests

For each material decision, report or customer interaction, an organization should be able to answer a small set of practical questions.

**Does the organization know what the data means?** The concepts, measures, roles and permitted uses should have an agreed business definition, not merely a column name.

**Whose data is it and what does it represent?** The organization should be able to distinguish durable people, legal entities, accounts, instruments, transactions and the roles and relationships among them through time.

**Can the organization rely on it for this purpose?** Quality should be assessed against the decision being made: completeness, accuracy, timeliness, consistency, validity and uniqueness all matter differently depending on the use.

**Can the organization explain how the result was produced?** Lineage should cover the information, transformations, policy, model or calculation that materially affected the outcome—not simply show an attractive systems diagram.

**Is it protected and used appropriately?** Security, privacy, retention, access and purpose limitations must be built into how information is acquired, designed and consumed, rather than checked at the end.

**Can the organization correct and learn from failure?** The organization needs ownership, monitoring, issue management and change control that allow it to address a defect at the source and understand the downstream consequences.

These are demanding tests. They are also much closer to the real responsibility of a financial institution than asking whether a register has been completed.

## Measure whether the organization can rely on its data

Everyone loves metrics, and the data governance industry is no different. A program needs to know whether important CDEs have definitions, owners, controls and lineage. The mistake is making the presence of these measures the definition of success.

Add outcome measures that expose whether the controls are working in practice. Measure how often a material report or decision cannot be reproduced or explained. Measure unresolved identity conflicts in important customer and counterparty populations. Measure the time needed to assess the impact of a source-system change. Measure whether teams use the approved definition or maintain their own local version. Measure material data incidents by effect on customers, risk, operations and reporting—not only by the number of tickets closed.

Bring business leaders, risk owners, operations teams, technology teams and data specialists together around the actual decision. If each group cannot explain the information, rules and responsibilities in the same way, the organization has found a governance gap that no catalog will solve on its own.

## What the CEO should ask

> For a CEO, the question can be simple: **Is the organization managing its data responsibly and reliably enough to trust it for business decisions?**
>
> If the data professionals responsible for the answer hesitate, ask more questions. Ask which decisions are covered, where the evidence sits, what remains uncertain and how the organization would know when that answer has changed. If they can look the CEO in the eye and immediately say "yes", you can sleep at night! **That is what good data governance is for.**

## AI needs explicit data definitions and rules

As more organizations expand their use of AI, it becomes even more important that they fully understand the data those systems will use. Until now, trained and experienced staff have often been the people ultimately using the information to make decisions. They can recognize a discrepancy, draw on experience to interpret an exception, find the right colleague, and apply judgment where definitions or systems do not quite align.

AI does not yet have the benefit of a career. It cannot safely rely on the accumulated, often tacit, knowledge that allows an experienced person to navigate inconsistent identifiers, competing definitions, incomplete records, or a report that does not quite reconcile. An AI system needs that knowledge to be made explicit.

The organization's understanding of what its data means, how it is identified, how it changes, which rules govern it, where it comes from, and how it can be used to derive value must be codified in a form that AI can use appropriately. Definitions, relationships, provenance, quality expectations, access controls, and permitted uses are no longer merely evidence of good data management. They are critical inputs to successful AI.

> For every organization, data design can no longer be an afterthought. It must be a primary discipline in the AI journey.
