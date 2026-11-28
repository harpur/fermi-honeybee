---
title: "Honey Bee Fermi Math Cheatsheet"
pagetitle: "Honey Bee Fermi Math Cheatsheet — genome, colony and worked examples"
author: "Brock A. Harpur"
description: "Rules of thumb, length scales, population-genetic and colony-level numbers, and worked Fermi problems for the western honey bee (Apis mellifera), with references."
bibliography: references.bib
csl: nature-compact.csl
link-citations: true
---

<!-- ===================== PAGE 1: genome & population genetics ===================== -->
::: {#p1 .page}
# Honey Bee Genetics — Fermi Math Cheatsheet

[*Apis mellifera*, the western honey bee: genome, population genetics and history. Assume every estimate is approximate (∼). Page 2 covers the colony.]{.lede .plain}

## The “Rule of Thumb” Top 10

::: top10
| Quantity                                     | Fermi Number                              | Exact / Literature Range                                                                                                                                                       |
|-----------------------|---------------------|---------------------------------------------------------------------------------------------|
| Haploid genome size (*G*)                    | 225 Mb (2.25 × 10^8^ bp)                 | 225.25 Mb in 16 chromosomes (Amel_HAv3.1; contig N50 5.4 Mb)[@wallberg2019]; drones are haploid (*n* = 16), queens and workers diploid (2*n* = 32)[@hgsc2006]  |
| Protein-coding genes                         | 10^4^                                    | 9,935 in RefSeq annotation 104[@ncbi104]                                                                                                                                      |
| Mutation rate (*μ*)                          | 3.5 × 10^−9^ bp^−1^ gen^−1^              | 3.4 × 10^−9^ (95% CI 2.2–4.9 × 10^−9^) by parent–offspring sequencing[@yang2015; @liu2017] (0.8 new mutations per haploid genome); bumblebee 3.6 × 10^−9^[@liu2017] |
| Recombination rate (*r*)                     | 25 cM/Mb (2.5 × 10^−7^ bp^−1^)           | 19 cM/Mb (4,553 cM map)[@beye2006] to 37 cM/Mb (high-resolution crossover map)[@liu2015]; 50 crossovers per egg; drones never recombine (Notes)       |
| Recombination ÷ mutation (*r*/*μ*)           | 70                                       | 56–109 for 19–37 cM/Mb; *ρ*/*θ* = ⅔ *r*/*μ* ≈ 40–70 because only queens recombine (Notes)                                                                                       |
| Nucleotide diversity (*θ*~W~)                | 0.5% (5 × 10^−3^)                        | 0.79% in African (A) bees, 0.30–0.33% in European M and C lineages, 0.75% across all samples[@wallberg2014]; 1 SNP per 130–330 bp; >12 M SNPs in 40 genomes[@harpur2014]                                     |
| Pop-scaled mutation (*θ* = 3*N*~e~*μ*)       | 0.005                                    | Haplodiploid: a female–male pair carries 3 genome copies, so *θ* = 3*N*~e~*μ*, not 4*N*~e~*μ*[@wallberg2014]                                                                  |
| Effective pop. size (*N*~e~)                 | 5 × 10^5^ (long-term)                    | 2 × 10^5^ (Europe) to 5 × 10^5^ (Africa)[@wallberg2014]; 3–8 × 10^5^ from *θ*~W~/3*μ* with the pedigree *μ*; ≈ 2 × 10^5^ effective colonies (Notes)             |
| Census size (*N*~c~)                         | 10^8^ managed colonies (10^12^ workers) | 101.6 M hives in 2021, 45% of them in Asia, +47% since 1990[@destatis]; × 2 × 10^4^ workers each[@ifas] ≈ 2 × 10^12^ workers; wild colonies uncounted                 |
| Mating system                                | 12 drones per queen                      | Queens mate with 12 drones on average[@tarpy2023] and store 4–7 × 10^6^ sperm for life[@cobey2007]                                                                  |
:::

## Genomic Length Scales (smallest → largest)

-   **Exon: 200 bp** (213 bp median)[@ncbi104] • **Intron: 170 bp median**, but with a long tail (2.8 kb mean)[@ncbi104]
-   **Linkage disequilibrium: 0.5 kb** (*r*^2^ halves within 500 bp)[@wallberg2014]
-   **Gene span: 3.6 kb** (3,614 bp median; 7 exons per transcript median, 9.6 mean)[@ncbi104]
-   **One centimorgan: 40 kb** (27–53 kb at 37–19 cM/Mb)[@beye2006; @liu2015]
-   **Spacing of crossovers in one egg: 4–5 Mb** (225 Mb ÷ 46–56 crossovers; Notes)
-   **Chromosome: 14 Mb** (225 Mb ÷ 16)[@wallberg2019], with 3 crossovers per chromosome per egg (5.7 per bivalent)[@beye2006]

## Genome Composition, Variation & Selection

-   **Few transposons:** repeats are 8% of Amel_HAv3, DNA transposons 1.4%[@wallberg2019]; the genome is AT-rich (2/3 A+T)[@hgsc2006].
-   **Gene families:** 170 odorant receptors but only 10 gustatory receptors[@robertson2006]; 1/3 as many immune genes as *Drosophila* or *Anopheles*[@evans2006].
-   **Sex determination:** heterozygosity at the single *csd* locus makes a female; haploid or homozygous eggs become males[@beye2003]. *csd* has ≥15 allelic variants differing at 3% of amino acids[@gempe2009] and 116–145 specificities worldwide[@lechner2014] (diploid-male load: Examples 5–6).
-   **DNA methylation:** sparse and mostly in gene bodies (methylated CpGs in exons of 5,900 genes in the brain); >550 genes differ in methylation between queens and workers[@lyko2010].
-   **Positive selection:** across 12,303 genes the scaled selection coefficient *γ* runs from −1.6 to 11.8, with 88 genes above 3; worker-biased proteins and *Apis*-specific genes carry the strongest signal, including *foraging* and the royal-jelly *Mrjp* genes[@harpur2014].
-   **Haploid males:** every allele a drone carries is expressed, so recessive deleterious mutations are exposed to selection in males, as on a mammalian X chromosome.
-   **Structure & admixture:** 7 lineages radiating from western Asia (251 genomes, 18 subspecies)[@dogantzis2021]; European M and C lineages hold less than half the diversity of African A bees[@wallberg2014]; managed populations in North America and Europe are more diverse than their progenitors through admixture[@harpur2012], though critics warn admixture can erode local adaptation[@delarua2013]; Africanized bees in the Americas descend from *A. m. scutellata* crossed with European stock[@usda2004].

## Evolutionary & Human Timeline (approximate)

-   **30 MYA (Oligocene):** first definitive Apini fossils, France & Germany[@kotthoff2011] → **6–9 MYA:** *A. mellifera*–*A. cerana* split[@han2012] → origin in western Asia with ≥3 expansions into Africa and Europe[@dogantzis2021]
-   **≥8.5 kya (7th millennium BCE):** beeswax in Neolithic pottery from Anatolia to North Africa[@roffetsalque2015] → **2400 BCE:** Egyptian bee iconography[@roffetsalque2015] → **10th–9th c. BCE:** oldest excavated apiary, Tel Rehov (30 of 100–200 clay hives)[@bloch2010]
-   **1622:** first recorded shipment to North America (Virginia); ≥9 subspecies from 4 of the 5 lineages imported since[@carpenter2021] → **1852:** Langstroth movable-frame hive patent[@langstroth1852] → **1956–57:** *A. m. scutellata* imported to Brazil and escapes → **1990:** Africanized bees reach Texas[@usda2004]
-   **1950s–60s:** *Varroa* jumps from *A. cerana* in East Asia → S. America 1971 → N. America 1987 → New Zealand 2000[@traynor2020] → Australia 2022[@csiro2022] • **2006:** genome sequenced[@hgsc2006] • **2024–25:** record 55.6% US annual colony loss[@aia2025]
:::

<!-- ===================== PAGE 2: the colony ===================== -->
::: {#p2 .page}
# The Colony — Superorganism Cheatsheet

## Colony “Rule of Thumb” Top 10

::: top10
| Quantity                       | Fermi Number                      | Exact / Literature Range                                                                                                                                    |
|-----------------------|---------------------|---------------------------------------------------------------------------------------------|
| Colony size                    | 2 × 10^4^ workers                | 20,000 in a typical colony[@ifas]; 6,000–20,000 in dance-decoding studies[@beekman2004]; 10^5^ workers reared per year (Notes)                          |
| Queen egg-laying               | 1,500 eggs/day                   | 1,500–2,000 per day[@winston1987]; a median of 2 sperm per fertilized egg allows 1.5 × 10^6^ fertilized eggs per lifetime[@baer2016]                     |
| Development (egg → adult)      | 16 / 21 / 24 days                 | Queen / worker / drone; eggs hatch after 3 days, and caste is set by larval diet[@winston1987]                                                         |
| Adult lifespan                 | worker 1 month; queen 2 yr      | Workers 15–38 d in summer, 140 d in winter; queens 1–3 yr, up to 8[@chittka2010]                                                                         |
| Body mass                      | worker 0.1 g; queen 0.2 g       | Workers 81–151 mg; queens 178–292 mg[@chittka2010]                                                                                                        |
| Caste dimorphism               | 30× more ovarioles in queens     | 150–180 ovarioles in queens vs. 2–12 in workers; 3,500 vs. 5,000–6,000 facets per eye[@chittka2010]                                                     |
| Foraging range                 | 2 km (median)                    | 1.7 km median, 95% within 6 km (forest)[@visscher1982]; 6.1 km median on heather[@beekman2000]; maximum 14 km[@ratnieks2015]                             |
| Flight                         | 7 m/s (25 km/h); 230 wingbeats/s | 6.95 m/s[@seeley1995]; 230 Hz with a short 90° stroke on a 9.7 mm wing[@altshuler2005]                                                                   |
| Brain                          | 10^6^ neurons in 1 mm^3^        | 960,000 neurons[@menzel2001]                                                                                                                              |
| Brood-nest temperature         | 35 °C                            | Held at 33–36 °C by workers[@stabentheiner2010]; steadier in genetically diverse (multiply mated) colonies[@jones2004]                                     |
:::

## Spatial Scales (cell → landscape)

-   **Worker cell: 5.3 mm** across (5.2–5.4 mm); **drone cell: 6.3 mm**[@winston1987] • **Bee space: 6–9 mm** (¼–⅜ in), the gap bees leave open, which makes movable frames possible[@winston1987; @langstroth1852]
-   **Nest cavity: 40 L** preferred (most wild nests 30–60 L), entrance 12.5 cm^2^ (10–40 cm^2^), 5 m up[@seeley1976; @seeley1978]
-   **Foraging area: 9 km^2^** inside the median radius, **110 km^2^** within 6 km[@visscher1982], **600 km^2^** at the 14 km maximum[@ratnieks2015] (*πr*^2^)

## Colony Life & Time Scales

-   **Waggle dance:** the duration of the waggle run encodes distance (of order 1 s per km; calibrations differ among colonies and landscapes)[@schurch2019]. Foragers make 10 trips a day[@winston1987].
-   **Swarming:** colonies reproduce by fission; scouts commit to a new home once a quorum of 10–15 scouts is at one site[@seeley2003; @seeley2010].
-   **Worker policing:** 85% of worker-laid eggs are removed within a day and 1 worker in 10^4^ has a developed egg[@ratnieks1993]; only 0.1% of males are workers' sons[@visscher1989].

## Kinship Under Haplodiploidy (a worker's view)

::: kin
| Relative                     | *r*            | Why                                                                                         |
|----------------|----------|------------------------------------------------------------------|
| Full (“super”) sister        | 0.75           | Same father, who passes on his whole haploid genome[@hamilton1964]                          |
| Half sister                  | 0.25           | Different father                                                                             |
| Average sister, *k* fathers  | ¼ + 1/(2*k*)   | 0.29 at *k* = 12, less than full siblings in a diploid species (0.5)                        |
| Brother · own son            | 0.25 · 0.5     | Brothers are the queen's haploid sons                                                        |
| Average nephew               | ⅛ + 1/(4*k*)   | 0.15 at *k* = 12, below brothers whenever *k* > 2, so workers police each other[@ratnieks1988] |
:::
:::

<!-- ===================== PAGE 3: worked examples ===================== -->
::: {#p3 .page}
# Worked Fermi Math Examples for Honey Bees

[Back-of-the-envelope calculations combining the numbers on pages 1–2. Assumptions are stated in each example.]{.lede}

::: example
#### 1. How many paired-end reads give 30× coverage of a drone genome?

$\frac{30 \times \left( 2.25 \times 10^{8}\,\text{bp} \right)}{2 \times 150\,\text{bp/pair}} = \frac{6.75 \times 10^{9}\,\text{bp}}{300\,\text{bp/pair}} \approx$ **2.3 × 10^7^ read pairs** (23 million)

A drone has one copy of each chromosome, so there is no heterozygosity to phase, and with only 8% of the genome repetitive[@wallberg2019] few reads land in repeats.
:::

::: example
#### 2. Does a drone carry a brand-new mutation?

$\lambda = \mu G = (3.4 \times 10^{-9}) \times (2.25 \times 10^{8}) \approx 0.77$ → $P(\geq 1) = 1 - e^{-\lambda} \approx$ **53%**

Nearly half of all drones carry no new mutation at all. A drone's sperm are copies of his single genome, so any new mutation he does carry goes to every daughter he fathers. A diploid worker carries 1.5.
:::

::: example
#### 3. How many crossovers happen in one egg, and how fast is a 100 kb haplotype broken up?

$\frac{225\,\text{Mb} \times 25\,\text{cM/Mb}}{100\,\text{cM per crossover}} \approx$ **56 crossovers per egg** (3 per chromosome); $r_{\text{100 kb}} = 0.1\,\text{Mb} \times 25\,\text{cM/Mb} = 0.025$ → $T \approx \frac{1}{r} =$ **40 queen generations**

About 70 crossovers happen for every new mutation. A lineage spends only ⅔ of its time in queens, so the per-lineage wait is 60 generations, against 1,000 at 1 cM/Mb.
:::

::: example
#### 4. How related are workers?

$\bar r_{\text{sister}} = \tfrac{1}{4} + \tfrac{1}{2k} = 0.25 + \tfrac{1}{24} \approx$ **0.29**; $\bar r_{\text{nephew}} = \tfrac{1}{8} + \tfrac{1}{4k} \approx 0.15 < r_{\text{brother}} = 0.25$ (*k* = 12)

With a singly mated queen sisters share *r* = 0.75. Polyandry erases most of that. Because nephews are worth less to a worker than brothers, policing pays: 85% of worker-laid eggs are removed within a day and 0.1% of males are workers' sons[@ratnieks1993; @visscher1989].
:::

::: example
#### 5. What share of a queen's worker brood does the sex locus kill?

$P(\text{drone matches}) = \tfrac{2}{k}$, half of that drone's daughters are diploid males → expected loss $= \tfrac{2}{k} \times \tfrac{1}{2} = \tfrac{1}{k} \approx$ **7% at *k* = 15** (2% at *k* = 50)

With one mate, 13% of queens (2/15) would lose half their fertilized eggs. With 12 mates the mean stays 1/*k*, but the spread shrinks to ±5% and 82% of queens have at least one matched mate: $1-(13/15)^{12}$.
:::

::: example
#### 6. How many colonies does a closed population need before most queens avoid a matched mating at *csd*?

$P(\text{no matched mate}) = \left(1 - \tfrac{2}{k}\right)^{12} \geq 0.5$ → $k \geq \frac{2}{1 - 0.5^{1/12}} \approx 36$ alleles → at least **18 colonies** (each queen carries 2 alleles)

That floor assumes every founder queen brings two new alleles. Drawing founders at random from a pool of 130 alleles takes 21 colonies, and drift then loses alleles each generation, which is why simulations call for ≥ 50 breeder queens to keep brood viable for 20 generations[@page1985]. No population avoids matches entirely: even with all 116–145 known specificities[@lechner2014], 15–19% of 12-times-mated queens have a matched mate, and a 90% match-free rate would need 230 alleles. Polyandry lowers the variance in brood loss but not the mean[@pagemarks1982].
:::

::: example
#### 7. How many flowers and how many kilometres go into a kilogram of honey?

Assume 30 mg of nectar per trip at 40% sugar (12 mg) and honey at 82% sugar[@brodschneider2010]: $\frac{8.2 \times 10^{5}\,\text{mg sugar}}{12\,\text{mg/trip}} \approx 6.8 \times 10^{4}$ trips → × 50–100 flowers ≈ **5 × 10^6^ flowers**; × 3.4 km (2 × 1.7 km)[@visscher1982] ≈ **2.3 × 10^5^ km**, about 6 times around the Earth

At 10 trips a day[@winston1987], that is 7,000 forager-days. Real totals are higher, because bees burn much of the sugar they collect.
:::


::: example
#### 8. How many bees pollinate California's almonds?

(1.4 × 10^6^ acres) × (2 colonies/acre) ≈ 2.8 × 10^6^ colonies[@goodrich2025] × (2 × 10^4^ bees) ≈ **6 × 10^10^ bees**

That is roughly seven bees for every person alive, trucked into one valley for a few weeks of bloom.
:::
:::

<!-- ===================== PAGE 4: notes and references ===================== -->
::: {#p4 .page .flow}
## Notes on Derived & Computed Values

-   **Gene structure:** medians and means from the feature statistics of RefSeq annotation 104[@ncbi104], not recomputed from the GFF.
-   **Per gamete:** *μG* = 3.4 × 10^−9^ × 2.25 × 10^8^ = 0.77 mutations[@yang2015]. Beye's 4,553 cM map spans the 238 Mb then assembled (19 cM/Mb)[@beye2006]: 46 crossovers per egg, 2.8 per chromosome, 5.7 per bivalent; at 25 cM/Mb, 225 Mb ≈ 5,600 cM ≈ 56 crossovers. 1 cM = 1 Mb ÷ (19–37) = 27–53 kb; 225 Mb ÷ (46–56) = 4.0–4.9 Mb between crossovers.
-   **Haplodiploid scaling:** a breeding female carries 2 genome copies and a male 1, so *θ* = 3*N*~e~*μ* (*N*~e~ in individuals, even sex ratio)[@wallberg2014]. Only queens, who carry ⅔ of all copies, cross over, so *ρ* = 2*N*~e~*r* and *ρ*/*θ* = ⅔ *r*/*μ* = ⅔ × (56–109) = 37–73 for 19–37 cM/Mb (gene conversion ignored). Pedigree-*μ* *N*~e~ = (0.0030–0.0079) ÷ (3 × 3.4 × 10^−9^) = 2.9–7.7 × 10^5^.
-   **Polyandry and *N*~e~:** Wright's haplodiploid *N*~e~ = 9*N*~m~*N*~f~/(4*N*~m~ + 2*N*~f~), in diploid units (*θ* = 4*N*~e~*μ*)[@wright1933]. With *N*~f~ queens each mating *m* distinct drones, *N*~e~ = 9*mN*~f~/(4*m* + 2): 1.5*N*~f~ (*m* = 1), 2.16*N*~f~ (*m* = 12), ≤ 2.25*N*~f~. Effective colonies = *θ*/(4 × 2.16*μ*) = 0.005/(8.64 × 3.4 × 10^−9^) ≈ 1.7 × 10^5^. Assumes Poisson family sizes and equal paternity.
-   **Relatedness:** life-for-life *r*[@hamilton1964]. With *k* equal patrilines a random sister is a full sister with probability 1/*k*: *r̄* = 0.75/*k* + 0.25(1 − 1/*k*) = ¼ + 1/(2*k*); nephews 0.375/*k* + 0.125(1 − 1/*k*) = ⅛ + 1/(4*k*).
-   ***csd* sampling:** a match-free share *P* with *m* mates needs *k* = 2/(1 − *P*^1/*m*^) alleles (36 for *P* = 0.5, 229 for *P* = 0.9, *m* = 12); *N* founders drawn from *K* equally common alleles carry on average *K*[1 − (1 − 1/*K*)^2*N*^] distinct alleles, which reaches 36 at *N* ≈ 21 for *K* = 116–145.
-   **Census, food, areas, mites:** 101.6 × 10^6^ hives[@destatis] × 2 × 10^4^ workers[@ifas] ≈ 2 × 10^12^; (15–55 kg pollen) ÷ (140–180 mg per worker) = 0.8–3.9 × 10^5^ workers reared a year[@ifas; @keller2005]. *πr*^2^ = 9.1, 113, 616 km^2^ for *r* = 1.7, 6, 14 km. *Varroa* *T*~2~ = *t* ln 2 / ln(fold) = 37 d (31.7-fold, 182 d) and 31 d (18.9-fold, 133 d)[@deguzman2007].

## References


::: {#refs}
:::
:::
