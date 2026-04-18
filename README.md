# Nanoparticles in Green Pesticides & Sustainable Agriculture
### A Review Paper — NTCC Summer Internship 2022

**Author:** Shruti Banerjee  
**Enrollment No.:** A91704419040  
**Department:** AIBNK — BSc Biotechnology (Honours)  
**Institution:** Amity University, Kolkata  
**Subject:** Summer Internship 2022 (BTPJ100)  
**Faculty Guide:** Dr. Sarmistha Ray  

---

## Data Visualizations

Key quantitative findings from this review, generated using Python (Matplotlib + NumPy).  
See [`visualizations.py`](./visualizations.py) to reproduce all charts.

### Chart 1 — Nickel nanoparticle inhibition of *Fusarium oxysporum* pathogens
> Percentage mycelial growth inhibition at 50 ppm and 100 ppm (solid media, p ≤ 0.05)

![Chart 1 - Fungal Inhibition](chart1_fungal_inhibition.png)

---

### Chart 2 — Conventional fertiliser nutrient uptake efficiency
> How little of each nutrient actually reaches crops — the case for nanofertiliser alternatives

![Chart 2 - Nutrient Efficiency](chart2_nutrient_efficiency.png)

---

### Chart 3 — Spore development reduction by nickel nanoparticles at 100 ppm
> Conidial germination negatively affected in both *Fusarium* strains

![Chart 3 - Spore Reduction](chart3_spore_reduction.png)

---

## Python Visualisation Script

All charts are reproducible using [`visualizations.py`](visualizations.py).

**To run:**
```python
pip install matplotlib numpy
python visualizations.py
```
`Python` `Matplotlib` `NumPy` `Data Visualisation`

---

## Table of Contents

1. [Abstract](#abstract)
2. [Introduction](#introduction)
3. [Nanotechnology in Pesticides and Fertilisers](#nanotechnology-in-pesticides-and-fertilisers)
4. [Structure of Nanomaterials in Agriculture](#structure-of-nanomaterials-in-agriculture)
5. [Recent Advances in NPs for Plant Protection](#recent-advances-in-nps-for-plant-protection)
6. [Molecular Mechanism of Nano-Fertiliser Uptake, Translocation and Action](#molecular-mechanism-of-nano-fertiliser-uptake-translocation-and-action)
7. [Toxicological Impact of NP Risk and Health Hazards](#toxicological-impact-of-np-risk-and-health-hazards)
8. [Future Perspectives](#future-perspectives)
9. [Conclusion](#conclusion)
10. [References](#references)

---

## Abstract

Nanotechnology is the term given to areas of science and engineering where phenomena at the nanometre scale (1–100 nm) are utilised in the design, characterisation, production, and application of materials, structures, devices, and systems. Due to its unique features and capacity to control matter at the nanoscale, nanotechnology has the potential to transform agricultural systems.

The application of nanotechnology for the controlled delivery of pesticides, herbicides, and fertilisers provides novel approaches to improving product safety while increasing production efficiency and reducing environmental pollution. The primary advantage of nanocides (nanotechnology-based pesticides) is their minimal effect on non-targeted organisms and their eco-friendly profile.

Nanoparticles (NPs) used as nanopesticides can be synthesised via chemical, biological, or green synthesis routes — the latter using plant extracts as reducing agents. Smart delivery systems and nanocarriers for controlled chemical release represent currently critical aspects of modern agriculture.

---

## Introduction

Global demands on agricultural production and sustainable management are rapidly increasing. Maximising efficient output while minimising waste and harmful environmental impact are key priorities for the agriculture sector. Technologies such as biotechnology, nanotechnology, and information technology can accelerate improvements in life quality and food security.

Nanotechnology is a multidisciplinary field that manipulates matter at the nanoscale, creating new materials with wide-ranging applications across industries. With increasing demand for food, limitations on natural resources (land, water, soil fertility), and rising costs of chemical inputs, precision farming has emerged as a better option to reduce production costs and maximise output.

Key challenges in current agriculture that nanotechnology can address include:

- Phytotoxicity from systemic herbicides
- Effluent water treatment and contaminant detection
- Removal or detoxification of pesticides and disinfectants
- Detection of pathogenic agents and new materials for environmental protection

Fertiliser efficiency is a major problem: less than 20% of phosphorus applied as fertiliser remains in final agricultural products, and world cereal-grain nitrogen use efficiency is estimated at only 33%. Nanotechnology-based delivery systems offer a direct solution to these inefficiencies.

---

## Nanotechnology in Pesticides and Fertilisers

### 1. Control of Plant Pests

The occurrence and development of new pathogenic races of plant pests is a continuing problem, and chemical control is expensive and often ineffective. Nanomaterials have emerged as an alternative. Key findings include:

- **MgO nanoparticles (MgONPs)** synthesised by green methods using *neem* leaves extract, *Citrus limon* leaves extract, and *acacia* gum demonstrated effective pest control against the green peach aphid (*Myzus persicae*) under greenhouse conditions.
- **CuO, ZnO, MgOH, and MgO nanoparticles** synthesised using aqueous extracts of *Punica granatum* peels, *Olea europaea* leaves, and *Chamaemelum nobile* flowers significantly increased mortality in green peach aphids.
- Foliar spray of MgOH nanoparticles at 100–800 ppm produced healthier green pepper plants with greener leaves and higher fruit quality with no metal accumulation detected in plant fruits.

### 2. Nanoinsecticidal Potential

Copper oxide (CuONPs), zinc oxide (ZnONPs), magnesium hydroxide (MgOHNPs), and magnesium oxide (MgONPs) have been synthesised by various methods including precipitation, chemical reduction, hydrothermal routes, and green synthesis using plant extracts. In agriculture these offer several advantages:

- Nanotech-based pesticides and fertilisers with effective impact on plant growth
- Molecular farming via nanovectors (a promising replacement for viral vectors)

### 3. Antimicrobial Activity

Several nanomaterials are effective as antimicrobial agents in food packaging and crop protection:

| Nanoparticle | Key Properties |
|---|---|
| Silver (AgNPs) | Broad-spectrum antibacterial; approved by FDA (2009) for commercial water disinfection |
| Titanium dioxide (TiO₂) | Antimicrobial activity activated by UV light |
| Zinc oxide (ZnO) | Antimicrobial in packaging; effective against *S. aureus* and *E. coli* |
| Gold | High temperature stability; antifungal/antimicrobial against 150+ bacteria |
| MgO | Adsorbent, fire retardant, toxic waste remediation |

Some nanoparticles have demonstrated antifungal activity against *Candida albicans*, *Aspergillus niger*, and yeast.

### 4. Nano-Fungicides

Nanosilver has been studied against the phytopathogen *Colletotrichum gloeosporioides*. Among inorganic nanoparticle-based antimicrobial agents, silver has been most extensively studied due to advantages over copper, zinc, gold, ZnO, Al₂O₃, and TiO₂.

**Effect of Nickel Nanoparticles on Fungal Mycelial Growth:**

Both 50 ppm and 100 ppm nickel nanoparticles significantly inhibited fungal mycelial growth (p ≤ 0.05):

- At 100 ppm: inhibited mycelial growth of *F. oxysporum* f. sp. *lactucae* by **60.23%** and *F. oxysporum* f. sp. *lycopersici* by **59.77%** over control
- Spore development decreased by **81.40%** (*F. oxysporum* f. sp. *lactucae*) and **74.60%** (*F. oxysporum* f. sp. *lycopersici*) at 100 ppm
- Results were consistent in both solid and liquid media; fresh mycelial weight decreased by more than 50%

The inhibitory mechanism is attributed to: (a) large surface areas of NPs acting on fungal mycelia, and (b) small particle size enabling penetration through the cell membrane into the cytosol.

### 5. Pesticide Delivery

Nanopesticide delivery systems — including nanocapsules, nanocontainers, and nanocages — offer advantages over conventional emulsifiable concentrates:

- Reduced organic solvent content in agricultural formulations
- Enhanced dispersity, wettability, and penetration strength
- Diminished runoff and reduced unwanted environmental movement
- Greater efficacy demonstrated versus commercial counterparts (Kah & Hofmann, 2014)

### 6. Fertiliser Delivery

**Nanofertiliser solutions:**
- Slow-release nanofertilisers release nutrients throughout crop growth at a controlled rate, improving nutrient use efficiency (NUE) by ~6–17%
- Fertiliser particles coated with **nanomembranes** facilitate slow and steady release
- **Iron chelate nanofertilisers** increase the ratio of ferrous to ferric iron, enhancing chlorophyll synthesis
- A patented nanocomposite (N, P, K, micronutrients, mannose, and amino acids) increases nutrient uptake and utilisation in grain crops

---

## Structure of Nanomaterials in Agriculture

| Structure | Description |
|---|---|
| Nanocarriers | Nanoscale delivery vehicles (NPs, nanocapsules, polymer conjugates, dendrimers, carbon nanotubes, gold nanoshells) |
| Nanocomposites | Combined nano-scale materials for enhanced properties |
| Nanocrystalline materials | High surface area crystalline particles |
| Nanorods / Nanowires / Nanofibers | High aspect ratio structures for targeted delivery |
| Nanosheets | Flat structures including nanoclays derived from volcanic ash |
| Nanotubes | Carbon or metal nanotube structures |

---

## Recent Advances in NPs for Plant Protection

### Silicon NPs (SiNPs)
- Enhanced photosynthetic ability and relative water content
- Increased chlorophylls, carotenoids, and proline levels
- Improved water use efficiency and stomatal conductance under salt stress
- Prolonged hormone release (mesoporous silica NPs entrapping abscisic acid improved drought resistance in *Arabidopsis thaliana*)

### Titanium Dioxide NPs (TiO₂ NPs)
- At 0.01% exposure: increases chlorophyll content and biomass via antioxidant enzyme activation
- Triggers expression of non-coding RNA involved in abiotic stress resistance
- Improves hydration status by increasing nitrate reductase (NR) enzyme activity

### Polymer Nano-Pesticides
- Flexible to design and biodegradable (corn oil, beeswax, cashew gum)
- Biocompatible with slow and controlled pesticide release
- Forms include nanogels, nanospheres, and nanofibers

---

## Molecular Mechanism of Nano-Fertiliser Uptake, Translocation and Action

Two primary modes of nano-fertiliser entry into plants:

- **Foliar entry** — via stomata, hydathodes, lenticels, and wounds. Promotes direct nutrient entry, reducing wastage and giving rapid crop response.
- **Root entry** — via root tips, lateral roots, root hairs, and rhizodermis. Root systems are highly porous to nano-fertilisers.

NPs smaller than cell wall pore size (up to 20 nm) facilitate direct nutrient uptake, and transport via plasmodesmata (50–60 nm pores) enables cell-to-cell delivery, resulting in ~6–17% higher productivity.

---

## Toxicological Impact of NP Risk and Health Hazards

### Phytotoxicity Factors
- NPs <5 nm readily translocate through cell wall pores — smaller NPs cause more phytotoxicity at lower concentrations
- NPs can disrupt auxins, cytokinins, and salicylic acid, causing hormone imbalance
- Very high concentrations may suppress photosynthesis, leading to plant death

### Soil Interaction

| Factor | Effect |
|---|---|
| pH | Loamy clay at pH 5.5 showed no ZnO toxicity at 2,000 mg/kg; pH 7.36 showed toxicity at 45.45 mg/kg |
| Organic matter | Alginate addition (400–800 mg/kg) reduced ZnO NP toxicity |
| Cation exchange capacity | Influences NP fate and bioavailability |

---

## Future Perspectives

1. Open government awareness programs on food nanotechnology
2. Comprehensive risk examination of NP-based agricultural products
3. Minimum concentration dose studies in natural soil systems
4. Bioaccumulation and trophic chain transfer understanding
5. Soil physico-chemical interaction studies with NPs
6. Shift from synthetic to biosynthesised NPs with lower toxicity profiles

---

## Conclusion

This review highlights the diverse roles of NPs in agriculture. Nanotechnology contributes to the global economy by enhancing the effectiveness and agronomic efficiency of pesticides and fertilisers, providing better-controlled release via nano-formulation encapsulation, developing nano-sensors to detect pesticide residue and soil parameters, and offering solutions to challenges posed by population growth, plant diseases, and climate change.

---

## References

1. Ghidan AY, Al-Antary TM, Salem NM, Awwad AM. Facile green synthetic route to the zinc oxide (ZnONPs) nanoparticles: Effect on green peach aphid and antibacterial activity.
2. Pilarska A, Wysokowski M, Markiewicz E, Jesionowski T. Synthesis of magnesium hydroxide and its calcinates. *Powder Technology.*
3. Ghidan AY et al. Aphidicidal potential of green synthesized magnesium hydroxide nanoparticles. *ARPN Journal of Agricultural and Biological Science.* 2017.
4. Huang S et al. Nanotechnology in agriculture, livestock, and aquaculture in China. *Agronomy for Sustainable Development.* 2015.
5. Kah M, Hofmann T. Nanopesticide research: Current trends and future priorities. *Environment International.* 2014.
6. Mukhopadhyay SS. Nanotechnology in agriculture: Prospects and constraints. *Nanotechnology, Science and Applications.* 2014.
7. Sekhon BS. Nanotechnology in agri-food production: An overview. *Nanotechnology, Science and Applications.* 2014.
8. Nanowerk Spotlight. Nanotechnology in agriculture. 2014.
9. Shankramma K et al. Fe2O3 magnetic nanoparticles to enhance S. lycopersicum plant growth. *Applied Nanoscience.* 2016.
10. Lin D, Xing B. Phytotoxicity of nanoparticles. *Environmental Pollution.* 2007.
11. Salem NM et al. Sulfur nanoparticles improves root and shoot growth of tomato. *Journal of Agricultural Science.* 2016.
12. Ghidan AY et al. Comparison of different green synthesized nanomaterials on green peach aphid. *Fresenius Environmental Bulletin.*
13. Moorthy SK et al. Synthesis and characterization of MgO nanoparticles by neem leaves. *Materials Today: Proceedings.* 2015.
14. Awwad A, Ahmad A. Biosynthesis of magnesium hydroxide and oxide nanoflakes using Citrus limon leaf extract. *Arab Journal of Physical Chemistry.* 2014.
15. Ghidan AY et al. Physiological effect of some nanomaterials on pepper plants. *Fresenius Environmental Bulletin.* 2018.
16. Al-Antary T, Al-Momany A. *Pests of Garden and Home.* 1st ed. Cairo; 2013.
17. Al-Momany A, Al-Antary T. *Pests of Garden and Home.* 2nd ed. Amman; 2008.
18. Al-Antary T, Khader B. Toxicity of four insecticides on green peach aphid. *Jordan Journal of Agricultural Sciences.* 2013.
19. Al-Antary T, Al-Dabbas M, Shaderma A. Effect of UV-radiation on insecticide residues in lettuce. *Fresenius Environmental Bulletin.* 2014.
20. Madanat H et al. Toxicity of six ethanol plant extracts against green peach aphid. *Fresenius Environmental Bulletin.* 2016.
21. Jiang T et al. Facile synthesis of self-assembly CuO microspheres. *Superlattices and Microstructures.* 2015.
22. Ghidan AY et al. Green synthesis of copper oxide nanoparticles using Punica granatum. *Environmental Nanotechnology, Monitoring and Management.* 2016.
23. Sahooli M et al. Synthesis and characterization of mono sized CuO nanoparticles. *Materials Letters.* 2012.
24. Karthik AD, Geetha K. Synthesis of CuO nanoparticles by green chemical reduction. *Journal of Applied Pharmaceutical Science.* 2013.
25. Mohan S et al. Synthesis of CuO nanoparticles through green route using Citrus Limon juice. *Process Safety and Environmental Protection.* 2015.
26. Awwad A, Ibrahim Q. Characterization of biosynthesis copper oxide nanoparticles using carob leaf extract. *Arab Journal of Physical Chemistry.* 2015.

---

*Submitted as part of the Non-Teaching Credit Course (NTCC) Summer Internship, Amity University Kolkata (2022).*
