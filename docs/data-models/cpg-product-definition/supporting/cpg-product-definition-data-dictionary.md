# CPG - Product Definition Data Dictionary

This dictionary lists every attribute in the design, as the companion to the Data Design Document. It holds every fact the design keeps about a concept, and about the links between products where the link carries facts of its own. *Required* says whether the fact must always be given. A fact with a list of values takes one of that list's values.

**Product** (SBJ001)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR017<br>**Name**<br>ProductName | The name the product is known by inside the organisation. This fact is kept in this one place for a product. | Text | Yes | DRQ001 |

**Product Identifiers** (SBJ002)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR021<br>**Type**<br>ProductIdentifiersType | The kind of identifier: a trade item number, an internal material number or a supplier's part number. This fact is kept in this one place for a product identifier. | One of: Identifier types | Yes | DRQ017 |
| ATR022<br>**Value**<br>ProductIdentifiersValue | The identifier itself, exactly as issued. This fact is kept in this one place for a product identifier. | Text | Yes | DRQ017 |
| ATR023<br>**Start Date**<br>ProductIdentifiersStartDate | The first date from which the identifier identifies the product, as the issuer allocated it. This fact is kept in this one place for a product identifier. | Date | Yes | DRQ017 |
| ATR024<br>**Expiry Date**<br>ProductIdentifiersExpiryDate | The date after which the identifier no longer identifies the product; left blank while it is still in use. This fact is kept in this one place for a product identifier. | Date | No | DRQ017 |
| ATR025<br>**Scope**<br>ProductIdentifiersScope | Who issued the identifier and where it applies, such as GS1 or the organisation's own systems. This fact is kept in this one place for a product identifier. | Text | No | DRQ017 |
| ATR026<br>**Comment**<br>ProductIdentifiersComment | Any note about the identifier that its other details do not carry. This fact is kept in this one place for a product identifier. | Long text | No | DRQ017 |

**Product Formulation Versions** (SBJ003)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR027<br>**Version**<br>ProductFormulationVersionsVersion | Which version of the formulation this is, as the organisation numbers its versions. This fact is kept in this one place for a formulation version. | Text | Yes | DRQ001 · DRQ006 |
| ATR028<br>**Effective From**<br>ProductFormulationVersionsEffectiveFrom | The date from which this version of the formulation applies. This fact is kept in this one place for a formulation version. | Date | Yes | DRQ001 · DRQ006 |

**Product Specifications** (SBJ004)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR030<br>**Version**<br>ProductSpecificationsVersion | Which version of the specification this is. This fact is kept in this one place for a specification. | Text | Yes | DRQ011 |
| ATR031<br>**Characteristic**<br>ProductSpecificationsCharacteristic | The property being specified, such as moisture, fat content or origin. This fact is kept in this one place for a specification. | Text | Yes | DRQ011 |
| ATR032<br>**Limit**<br>ProductSpecificationsLimit | The limit the characteristic must fall within, stated with its unit. This fact is kept in this one place for a specification. | Text | Yes | DRQ011 |
| ATR033<br>**Effective From**<br>ProductSpecificationsEffectiveFrom | The date from which this version of the specification applies. This fact is kept in this one place for a specification. | Date | Yes | DRQ011 |

**Product Allergens** (SBJ005)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR034<br>**Type**<br>ProductAllergensType | The allergen the product declares for a market, named by the food it comes from. The value says which market's list it belongs to. This fact is kept in this one place for a product's allergen. | One of: Allergens by market | Yes | DRQ008 |
| ATR035<br>**Is From Ingredient**<br>ProductAllergensIsFromIngredient | Whether the allergen comes into the product through an ingredient rather than being added directly, worked out from the formulation. This fact is kept in this one place for a product's allergen. It is worked out from the facts it names and is never typed in. | Yes or no | Yes | DRQ008 |
| ATR036<br>**Is Supplier Declared**<br>ProductAllergensIsSupplierDeclared | Whether the allergen is known only because a supplier declared it, rather than worked out from what the organisation holds. This fact is kept in this one place for a product's allergen. | Yes or no | Yes | DRQ008 · DRQ005 |
| ATR093<br>**Presence**<br>ProductAllergensPresence | Whether the product contains the allergen or it may be present through cross-contact that cannot be avoided. This fact is kept in this one place for an allergen entry. | One of: Whether an allergen is contained or may be present | Yes | DRQ029 |
| ATR094<br>**Explanation**<br>ProductAllergensExplanation | How the allergen came to be associated with the product, in plain words: for example, that it comes from the lecithin in the coating, or that a production line is shared with a nut product. This fact is kept in this one place for an allergen entry. | Text | No | DRQ029 |

**Product Nutrition Values** (SBJ006)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR037<br>**Nutrient Type**<br>ProductNutritionValuesNutrientType | The nutrient or energy value being declared. This fact is kept in this one place for a nutrition value. | One of: Nutrients | Yes | DRQ009 |
| ATR038<br>**Value**<br>ProductNutritionValuesValue | The declared value, per the reference quantity stated on the pack, in the unit for that nutrient. This fact is kept in this one place for a nutrition value. | Number | Yes | DRQ009 · DRQ010 |
| ATR039<br>**Basis Type**<br>ProductNutritionValuesBasisType | How the value was arrived at: analysis, calculation from ingredients, or accepted published data. This fact is kept in this one place for a nutrition value. | One of: How a nutrition value was arrived at | Yes | DRQ009 |
| ATR040<br>**Tolerance**<br>ProductNutritionValuesTolerance | How far the value may vary and still be correct, as the rules of the market allow. This fact is kept in this one place for a nutrition value. | Text | Yes | DRQ009 |
| ATR041<br>**Edible Portion Factor**<br>ProductNutritionValuesEdiblePortionFactor | For a calculated value, the share of each ingredient that is eaten, as a fraction. This fact is kept in this one place for a nutrition value. | Number | No | DRQ009 |
| ATR042<br>**Yield Factor**<br>ProductNutritionValuesYieldFactor | For a calculated value, the change in weight during preparation, as a ratio of weight after to weight before. This fact is kept in this one place for a nutrition value. | Number | No | DRQ009 |
| ATR043<br>**Retention Factor**<br>ProductNutritionValuesRetentionFactor | For a calculated value, the share of the nutrient that remains after preparation, as a fraction. This fact is kept in this one place for a nutrition value. | Number | No | DRQ009 |
| ATR044<br>**Is As Prepared**<br>ProductNutritionValuesIsAsPrepared | Whether the value is for the food as prepared according to its instructions, rather than as sold. This fact is kept in this one place for a nutrition value. | Yes or no | Yes | DRQ009 |

**Product Label Items** (SBJ007)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR045<br>**Type**<br>ProductLabelItemsType | Which required label item this is. This fact is kept in this one place for a label item. | One of: Label items | Yes | DRQ007 |
| ATR047<br>**Text**<br>ProductLabelItemsText | What the pack prints for this item, exactly as printed. This fact is kept in this one place for a label item. | Long text | Yes | DRQ007 |
| ATR090<br>**Language**<br>ProductLabelItemsLanguage | The language the item is printed in. This fact is kept in this one place for a label item. | One of: Languages | Yes | DRQ025 |

**Product Claims** (SBJ008)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR048<br>**Type**<br>ProductClaimsType | What kind of claim this is: a content claim, a comparison, a health claim or a reduction of disease risk claim. This fact is kept in this one place for a claim. | One of: Kinds of claim | Yes | DRQ010 · DRQ033 |
| ATR050<br>**Wording**<br>ProductClaimsWording | The claim as it appears on the pack, word for word. This fact is kept in this one place for a claim. | Text | Yes | DRQ010 |
| ATR051<br>**Condition**<br>ProductClaimsCondition | The condition the claim rests on and the figure it requires, such as at least a set share of the daily intake in a serving, or, for a health claim, its conditions of use and the statements that must accompany it. This fact is kept in this one place for a claim. | Long text | Yes | DRQ010 · DRQ033 |
| ATR097<br>**Nutrient Type**<br>ProductClaimsNutrientType | The nutrient the claim is about, where it is about one, such as sugars for a claim of reduced sugar. This fact is kept in this one place for a claim. It lets the claims that a change to a nutrient reaches be found. | One of: Nutrients | No | DRQ010 · DRQ009 |
| ATR099<br>**Authorisation**<br>ProductClaimsAuthorisation | The authorisation the claim relies on where one is needed: its entry on the register of authorised claims, the regulation under which FDA authorises it, or the notice given to FDA. This fact is kept in this one place for a claim. | Text | No | DRQ033 |

**Product Shelf Lives** (SBJ009)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR053<br>**Days**<br>ProductShelfLivesDays | How many days the product, ingredient or part-made good lasts under the stated storage condition. This fact is kept in this one place for a shelf life. | Whole number | Yes | DRQ013 |
| ATR054<br>**Storage Condition**<br>ProductShelfLivesStorageCondition | The storage the figure assumes, such as chilled or ambient, and whether the pack is open. This fact is kept in this one place for a shelf life. | Text | Yes | DRQ013 |
| ATR055<br>**Date Mark Type**<br>ProductShelfLivesDateMarkType | Which kind of date mark the product carries: use-by or best-before. This fact is kept in this one place for a shelf life. | One of: Date marks | Yes | DRQ013 |
| ATR095<br>**Minimum Temperature**<br>ProductShelfLivesMinimumTemperature | The temperature, in degrees Celsius, below which the product must not be kept under this storage condition, for example because it spoils or freezes when colder. Left blank where no lower limit is stated. This fact is kept in this one place for a shelf life. | Number | No | DRQ030 |
| ATR096<br>**Maximum Temperature**<br>ProductShelfLivesMaximumTemperature | The temperature, in degrees Celsius, above which the product must not be kept under this storage condition, for example because it loses quality or becomes unsafe when warmer. Left blank where no upper limit is stated. This fact is kept in this one place for a shelf life. | Number | No | DRQ030 |

**Product Origins** (SBJ010)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR056<br>**Country**<br>ProductOriginsCountry | The country the product or ingredient is declared to come from. This fact is kept in this one place for a declared origin. | One of: Country codes | Yes | DRQ018 |
| ATR057<br>**Basis**<br>ProductOriginsBasis | What the origin statement rests on, such as a supplier's declaration or an audit. This fact is kept in this one place for a declared origin. | Text | No | DRQ018 |

**Product Fraud Assessments** (SBJ011)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR058<br>**Assessed On**<br>ProductFraudAssessmentsAssessedOn | The date the ingredient was assessed for fraud risk. This fact is kept in this one place for a fraud-risk assessment. | Date | Yes | DRQ015 |
| ATR059<br>**Outcome**<br>ProductFraudAssessmentsOutcome | What the assessment found: how likely the ingredient is to be tampered with or swapped. This fact is kept in this one place for a fraud-risk assessment. | Long text | Yes | DRQ015 |
| ATR060<br>**Factors**<br>ProductFraudAssessmentsFactors | What the judgement rested on, such as the length of the supply chain, the value of the ingredient and any history of substitution. This fact is kept in this one place for a fraud-risk assessment. | Long text | No | DRQ015 |
| ATR061<br>**Control**<br>ProductFraudAssessmentsControl | The extra checks or testing the assessment calls for. This fact is kept in this one place for a fraud-risk assessment. | Long text | No | DRQ015 |

**Product Identity Changes** (SBJ012)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR062<br>**Made On**<br>ProductIdentityChangesMadeOn | The date the change was made to the product. This fact is kept in this one place for a change to a product. | Date | Yes | DRQ006 |
| ATR063<br>**Made New Product**<br>ProductIdentityChangesMadeNewProduct | Whether the change made a different product, rather than a new version of what goes into the same one. This fact is kept in this one place for a change to a product. | Yes or no | Yes | DRQ006 |
| ATR064<br>**Reason**<br>ProductIdentityChangesReason | What was changed and which rule decided that it made a different product or did not. This fact is kept in this one place for a change to a product. | Long text | Yes | DRQ006 |

**Document** (SBJ016)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR065<br>**Name**<br>DocumentName | The name or reference the document is known by. This fact is kept in this one place for a document. | Text | Yes | DRQ012 |
| ATR066<br>**Type**<br>DocumentType | What kind of document it is: a certificate of analysis, a change notice, a certification document or a specification sheet. This fact is kept in this one place for a document. | One of: Kinds of document | Yes | DRQ012 |
| ATR067<br>**Issued On**<br>DocumentIssuedOn | The date the issuer issued the document. This fact is kept in this one place for a document. | Date | Yes | DRQ012 |

**Document Declarations** (SBJ017)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR068<br>**Property**<br>DocumentDeclarationsProperty | The property the document states, such as an allergen content or a moisture level. This fact is kept in this one place for a document's statement. | Text | Yes | DRQ012 |
| ATR069<br>**Value**<br>DocumentDeclarationsValue | The value the document states for that property, exactly as stated, with its unit. This fact is kept in this one place for a document's statement. | Text | Yes | DRQ012 |

**Product Markets** (SBJ019)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR079<br>**Region**<br>ProductMarketsRegion | The region of the world the product is intended to be sold in, when the market is a region and not a single country. This fact is kept in this one place for a market. | One of: Wider markets | No | DRQ023 |
| ATR080<br>**Nation**<br>ProductMarketsNation | The country the product is intended to be sold in, when the market is a single country. This fact is kept in this one place for a market. | One of: Country codes | No | DRQ023 |
| ATR081<br>**Sold From**<br>ProductMarketsSoldFrom | The first day the product is on sale in the market, from which its pack items and claims for that market apply. This fact is kept in this one place for a market. | Date | Yes | DRQ023 |
| ATR082<br>**Sold Until**<br>ProductMarketsSoldUntil | The last day the product is sold in the market, after which nothing is sold there. This fact is kept in this one place for a market. | Date | No | DRQ023 |

**Product Channels** (SBJ020)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR083<br>**Type**<br>ProductChannelsType | The kind of trade the product is sold through: grocery, food service, online and so on. This fact is kept in this one place for a sales channel. | One of: Sales channels | Yes | DRQ023 |
| ATR084<br>**Sold From**<br>ProductChannelsSoldFrom | The day the channel opens for the product in the market, so that buying through it can begin. This fact is kept in this one place for a sales channel. | Date | Yes | DRQ023 |
| ATR085<br>**Sold Until**<br>ProductChannelsSoldUntil | The day the channel closes for the product in the market, after which buyers can no longer use it. This fact is kept in this one place for a sales channel. | Date | No | DRQ023 |

**Product Images** (SBJ021)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR086<br>**Side**<br>ProductImagesSide | The side of the product the picture shows. This fact is kept in this one place for a product picture. | One of: Sides of a product picture | Yes | DRQ027 |
| ATR087<br>**File Reference**<br>ProductImagesFileReference | Where the picture file is held. This fact is kept in this one place for a product picture. | Text | Yes | DRQ027 |
| ATR088<br>**File Type**<br>ProductImagesFileType | The kind of file the picture is held as. This fact is kept in this one place for a product picture. | One of: Picture file types | Yes | DRQ027 |
| ATR089<br>**Current From**<br>ProductImagesCurrentFrom | The date from which the picture is the current one for that side. This fact is kept in this one place for a product picture. | Date | Yes | DRQ027 |

**Product CPG Definition** (SBJ022)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR018<br>**Legal Name**<br>ProductCPGDefinitionLegalName | The name the food must be given by law on the pack, where it differs from the name it is sold under. This fact is kept in this one place for a product. | Text | No | DRQ007 |
| ATR019<br>**Net Quantity**<br>ProductCPGDefinitionNetQuantity | How much food the pack contains, as declared on the pack, in the unit stated with it. This fact is kept in this one place for a product. | Number | No | DRQ006 · DRQ007 |
| ATR020<br>**Unit Of Measure**<br>ProductCPGDefinitionUnitOfMeasure | The unit the declared net quantity is measured in. This fact is kept in this one place for a product. | One of: Units of measure | No | DRQ006 · DRQ007 |
| ATR098<br>**CPG Product Type**<br>ProductCPGDefinitionCPGProductType | Whether the product is a Logical product, a grouping of related sizes and packs that is never sold, or a Local product, a version of a logical product that can be sold, chosen from a list. A product with no variants is simply a product and has neither, and that a product is an ingredient is found from the formulations it appears in. This fact is kept in this one place for a product. | One of: Product CPG Definition CPG Product Types | No | DRQ032 · DRQ019 |

**Product Composition (the link)** (REL001)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR001<br>**Quantity Used**<br>ProductCompositionQuantityUsed | How much of the ingredient is used to make one of the product, by weight, as weighed at the time of use. This fact is kept in this one place for a formulation line. | Number | Yes | DRQ001 · DRQ003 · DRQ009 |
| ATR002<br>**Unit Of Measure**<br>ProductCompositionUnitOfMeasure | The unit the quantity used is measured in. This fact is kept in this one place for a formulation line. | One of: Units of measure | Yes | DRQ001 |
| ATR003<br>**Formulation Version**<br>ProductCompositionFormulationVersion | The version of the formulation this line belongs to. This fact is kept in this one place for a formulation line. | Text | Yes | DRQ001 |
| ATR004<br>**Declaration Order**<br>ProductCompositionDeclarationOrder | Where the ingredient falls in the declared list for the product, worked out from the quantities used, heaviest first. This fact is kept in this one place for a formulation line. It is worked out from the facts it names and is never typed in. | Whole number | Yes | DRQ003 |
| ATR005<br>**May Be Listed Last**<br>ProductCompositionMayBeListedLast | Whether the ingredient may be listed at the end of the ingredient list, because it is under two per cent or a spice mix where none stands out. This fact is kept in this one place for a formulation line. | Yes or no | No | DRQ003 |

**Product Variants (the link)** (REL002)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR015<br>**Axis Type**<br>ProductVariantsAxisType | The way the variant differs from the rest of its family: size, format or pack count. This fact is kept in this one place for a variant. | One of: Ways variants differ | Yes | DRQ006 |
| ATR016<br>**Axis Value**<br>ProductVariantsAxisValue | The value on that dimension for this variant, such as 200 grams or a pack of six. This fact is kept in this one place for a variant. | Text | Yes | DRQ006 |

**Product Alternatives (the link)** (REL003)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR006<br>**Conditions**<br>ProductAlternativesConditions | The conditions under which the alternative may stand in for the ingredient. This fact is kept in this one place for an alternative. | Long text | No | DRQ004 |
| ATR007<br>**Label Consequence**<br>ProductAlternativesLabelConsequence | What using the alternative changes on the label, such as an allergen added or the order of ingredients altered. This fact is kept in this one place for an alternative. | Long text | Yes | DRQ004 |

**Product Claim Comparators (the link)** (REL004)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR008<br>**Basis**<br>ProductClaimComparatorsBasis | What the claim is compared against: a named product, the average of leading brands, or a food composition database. The basis also says the category of foods the comparison is made within and the range of foods taken into account. This fact is kept in this one place for a comparison. | Text | Yes | DRQ010 |
| ATR009<br>**Difference**<br>ProductClaimComparatorsDifference | The relative difference between the claiming product and the comparator, as a percentage, worked out from their declared values. This fact is kept in this one place for a comparison. It is worked out from the facts it names and is never typed in. | Number | Yes | DRQ010 |

**Product Authorised Sources (the link)** (REL005)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR010<br>**Programme**<br>ProductAuthorisedSourcesProgramme | The programme under which the supplier is authorised to supply this ingredient or packaging item. This fact is kept in this one place for an authorisation. | Text | Yes | DRQ014 |
| ATR011<br>**Suspended On**<br>ProductAuthorisedSourcesSuspendedOn | The date the authorisation was suspended, where it has been. This fact is kept in this one place for an authorisation. | Date | No | DRQ014 |

**Product Certifications (the link)** (REL006)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR012<br>**Scheme**<br>ProductCertificationsScheme | The certification scheme the certification is held under. This fact is kept in this one place for a certification. | Text | Yes | DRQ016 |
| ATR013<br>**Certificate Number**<br>ProductCertificationsCertificateNumber | The number the certifying body gave the certification. This fact is kept in this one place for a certification. | Text | No | DRQ016 |

**Product Responsible Businesses (the link)** (REL007)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR091<br>**Region**<br>ProductResponsibleBusinessesRegion | The region the named business is responsible in, when the pack serves a region and not a single country. This fact is kept in this one place for a responsible business. | One of: Wider markets | No | DRQ026 |
| ATR092<br>**Country**<br>ProductResponsibleBusinessesCountry | The country the named business is responsible in, when the pack serves a single country. This fact is kept in this one place for a responsible business. | One of: Country codes | No | DRQ026 |

**Document Product Declarations (the link)** (REL008)

| Attribute | What it holds | Kind of answer | Required | Why it is needed |
|---|---|---|---|---|
| ATR014<br>**Verified**<br>DocumentProductDeclarationsVerified | Whether the organisation checked what the document states about the product. This fact is kept in this one place for a document's statement about a product. | Yes or no | Yes | DRQ012 |
