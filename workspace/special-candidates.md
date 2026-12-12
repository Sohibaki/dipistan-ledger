# Genomics ledger evidence: Graveyard and Black Swan candidates

Dec 12, 2026 · @Sajad

## Scope, method and reading notes

Five cases are returned: two Graveyard (454 pyrosequencing, NgAgo genome editing) and three Black Swan (He Jiankui germline editing, 23andMe breach and bankruptcy, Intellia nex-z clinical hold). All sources were opened on 12 December 2026.

- **How pages were read.** Through a page-reading tool that returns extracted answers, not the raw page. Every quote below is a fragment that tool returned as verbatim. Spot-check each one against its URL before it enters the ledger.
- **Quote length.** Quotes are kept far below the 400-character limit: under 15 words, one per source.
- **Identifiers.** A DOI, PMID or PMCID appears only if it was seen on a fetched page or in a search-result excerpt. Identifiers seen only in an excerpt are marked "excerpt only". Anything else is written "identifier not recalled".
- **Access labels.** "full" = the whole page was returned. "partial" = the tool read only the first part of a long page. "excerpt only" = search-result snippet; the page itself was not opened.
- **Pages that did not load.** nature.com/articles/nbt.3547 (original NgAgo paper); the HTML version of nature.com/articles/d41586-019-00726-5 (its PDF loaded); the ico.org.uk news page (maintenance notice; the cy.ico.org.uk mirror loaded).

## Case 1: graveyard

- **Subject (technology or scenario name):** 454 pyrosequencing platform (Roche / 454 Life Sciences GS sequencers)
- **Domain:** genomics
- **One-line summary (max 250 characters):** The first commercial next-generation sequencer line (GS20, 2005). Roche began closing 454 Life Sciences in October 2013 and ended service in mid-2016 after the platform fell behind rivals on yield and cost.
- **Proposed record fields (graveyard):**
  - graveyard\_state: extinct. \[inference: the maker ended manufacture and service (S1, S2) and a 2016 review records the platform as discontinued (S3); no source read shows a revival\]
  - peak\_year: 2007. \[inference: S2 says 454 held a dominant position in NGS when Roche bought it in 2007; no market-share series was found, so the true peak year is not established\]
  - decline\_year: 2013. \[fact: S1, S2\] Closure was announced in October 2013; manufacture ran through 2015 and service through mid-2016 \[fact: S1\].
  - primary\_cause: competitive. \[fact: S3, S4\] S3 states the platform could not compete on yield or cost, and S4 reports that Roche cited noncompetitiveness. The gap is also economic: S3's Table 1 lists about $9,500 to $19,500 per Gb for 454 instruments against about $7 to $50 per Gb for Illumina HiSeq models \[fact: S3\].
  - lesson\_claim: A first-mover sequencing chemistry with the longest short-read lengths was still retired once rivals won on yield and cost per base. \[inference: combines S3's read-length advantage (up to about 700 bp) with S3's stated reason for discontinuation\]
  - analytical\_link: Single-vendor instrument platforms whose cost per gigabase drifts away from competitors; users in mid-study are forced to migrate when the vendor ends reagent supply. \[inference: generalises from the fixed end-of-service date in S1; not tested against any current platform\]
- **Ledger-ready lesson/statement:** Roche began closing 454 Life Sciences in October 2013 and ended sequencer service in mid-2016; a 2016 review attributes this to the platform's yield and cost gap.
- **Sources:**

| S# | title | authors | venue | year | DOI | PMID | URL | access | retraction status | exactly what it documents |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | Six Years After Acquisition, Roche Quietly Shutters 454 | Bio-IT World Staff | Bio-IT World | 2013 | none | none | [bio-itworld.com](https://bio-itworld.com/news/2013/10/16/six-years-after-acquisition-roche-quietly-shutters-454) | full | not applicable (news) | Closure began October 2013; 130 employees; manufacture through 2015; service through mid-2016; GS20 released in 2005 as the first commercial NGS instrument; technology eclipsed by Illumina MiSeq and Ion Proton |
| S2 | Roche to shutter 454, 6 years after buying NGS business | Nick Paul Taylor | FierceBiotech | 2013 | none | none | [fiercebiotech.com](https://www.fiercebiotech.com/r-d/roche-to-shutter-454-6-years-after-buying-ngs-business) | full | not applicable (news) | Roche bought 454 from Curagen in 2007 for $155 million, when 454 held a dominant NGS position; it lost ground to Illumina and Life Technologies; Branford site to close in 2016 |
| S3 | Coming of age: ten years of next-generation sequencing technologies | Goodwin S, McPherson JD, McCombie WR | Nature Reviews Genetics 17(6):333-351 | 2016 | 10.1038/nrg.2016.49 | 27184599 | [PubMed record](https://pubmed.ncbi.nlm.nih.gov/27184599/); full text read from a [course-hosted PDF copy](https://fab.cba.mit.edu/classes/S63.21/class_site/pages/class_5/Supplemental%20PDFS/nrg.2016.49.pdf) | partial (first 100,000 of 124,607 characters) | none seen | 454 reads up to about 700 bp; indel and homopolymer errors; Table 1 cost and throughput figures; 454 unable to compete on yield or cost; Roche discontinuing the platform in 2016 |
| S4 | title not shown on the retrieved page (news item on Roche ending its PacBio agreement) | not shown | Nature Biotechnology, article id nbt0217-100 | 2017 (inferred from the article id; not shown on the page) | not confirmed | none seen | [nature.com](https://www.nature.com/articles/nbt0217-100) | full | none seen | Roche wound down 454 in 2013, six years after buying it for $155 million, citing noncompetitiveness of the technology |

- **Verbatim quotes:**

| S# | quote (<= 400 characters) |
| --- | --- |
| S1 | "454's technology has been eclipsed by other next-generation sequencers" |
| S2 | "After losing ground to competitors over the past few years" |
| S3 | "This limitation has led Roche to discontinue the platform in 2016" |
| S4 | "citing the noncompetitiveness of its technology in a market dominated by Illumina" |

- **Gaps and uncertainty:**
  - Roche's own statement was not retrieved. The GenomeWeb report that carried it is behind registration; S2 relays it secondhand.
  - Headcount conflict: S1 and S2 say 130 employees; other outlets say about 100 (excerpt only).
  - No market-share or installed-base series was found, so peak\_year rests on one journalist's wording.
  - Reference 49 in S3, the source behind its discontinuation sentence, could not be identified because the reference list was outside the part read.
  - The 2005 Nature paper describing the method is mentioned in S1; its authors, DOI and PMID were not retrieved: identifier not recalled.
  - Not checked: whether any third party still supplies 454 reagents or runs the instruments.
- **Self-assessment:** Documented decline is shown by two independent trade reports with dates (S1, S2). The cause is stated in a peer-reviewed review (S3) and repeated in a journal news item (S4). The weakest field is peak\_year.

## Case 2: graveyard

- **Subject (technology or scenario name):** NgAgo (Natronobacterium gregoryi Argonaute) as a DNA-guided genome-editing tool
- **Domain:** genomics
- **One-line summary (max 250 characters):** A 2016 paper claimed the Argonaute protein NgAgo could edit human genomes using DNA guides. Independent labs could not reproduce the key result and the authors retracted the paper in August 2017.
- **Proposed record fields (graveyard):**
  - graveyard\_state: retracted. \[fact: S1\]
  - peak\_year: 2016. \[fact: S2, S4\] The paper appeared in May 2016 to heavy coverage; S4 reports nearly 4,000 Chinese news stories citing it in the first two months.
  - decline\_year: 2017. \[fact: S1, S3\] The retraction was posted on 2 August 2017. Doubts were public from summer 2016 and the journal issued an Editorial Expression of Concern in November 2016 \[fact: S2, S4\].
  - primary\_cause: technical. \[fact: S1, S3\] The key genome-editing result (Figure 4) was not independently replicated. S2 and S4 report that the journal's image screening found no obvious anomalies; no source read alleges misconduct.
  - lesson\_claim: A genome-editing method reported by one lab is not established until independent labs reproduce its key result. \[inference: restates the position of the journal's editorial, S2\]
  - analytical\_link: New-editor claims that rest on one paper plus heavy press and institutional investment before replication; replication status is the field to monitor. \[inference: S3 reports a planned 224 million yuan gene-editing centre tied to the paper\]
- **Ledger-ready lesson/statement:** The 2016 paper claiming NgAgo edits human genomes was retracted by its authors in August 2017 because independent labs could not replicate its key result.
- **Sources:**

| S# | title | authors | venue | year | DOI | PMID | URL | access | retraction status | exactly what it documents |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | Retraction Note: DNA-guided genome editing using the Natronobacterium gregoryi Argonaute | Gao F, Shen X, Jiang F, et al. | Nature Biotechnology 35, 797 | 2017 | 10.1038/nbt0817-797a | identifier not recalled | [nature.com](https://www.nature.com/articles/nbt0817-797a) | full (tool returned a summary plus fragments; the notice text was also read as quoted in S4) | this is the retraction notice | Authors retract because the key results in Figure 4 could not be replicated; cites four failed replication reports; authors say they continue to investigate |
| S2 | Time for the data to speak | editorial, unsigned | Nature Biotechnology 35, 689 | 2017 | 10.1038/nbt.3938 | identifier not recalled | [nature.com](https://www.nature.com/articles/nbt.3938) | full | none seen | Timeline from May 2016 publication to retraction; Expression of Concern in November 2016; refutation by three groups published early 2017; further data from December 2016 judged not publishable |
| S3 | Authors retract controversial NgAgo gene-editing study | Cyranoski D | Nature (news) | 2017 | 10.1038/nature.2017.22412 | none seen | [nature.com](https://www.nature.com/articles/nature.2017.22412) | full | none seen | Retraction posted 2 August; four follow-up papers reported no editing; planned 224 million yuan (about US$32 million) centre; Han's contaminant explanation |
| S4 | "The data have spoken:" Controversial NgAgo gene editing study retracted | McCook A | Retraction Watch | 2017 | none | none | [retractionwatch.com](https://retractionwatch.com/2017/08/02/data-spoken-controversial-ngago-gene-editing-study-retracted) | full | not applicable | Text of the notice; list of the four replication-failure papers; 53 citations at retraction (Web of Science); timeline of doubts; nearly 4,000 Chinese news stories in two months |
| S5 | DNA-guided genome editing using the Natronobacterium gregoryi Argonaute | Gao F, Shen XZ, Jiang F, Wu Y, Han C | Nature Biotechnology 34, 768-773 | 2016 | 10.1038/nbt.3547 | identifier not recalled | [nature.com](https://www.nature.com/articles/nbt.3547) | excerpt only (page failed to load); metadata confirmed in S1 and S2 | RETRACTED (see S1) | The original claim; not read |

Replication-failure papers cited in the notice and not read: Protein Cell 7, 913-915 (2016); Nat. Biotechnol. 35, 17-18 (2017); Cell Res. 26, 1349-1352 (2016); PLOS One 12, e0177444 (2017). DOIs seen in a third-party index only (excerpt only, unverified): 10.1007/s13238-016-0343-9; 10.1038/nbt.3753; 10.1038/cr.2016.134; 10.1371/journal.pone.0177444.

- **Verbatim quotes:**

| S# | quote (<= 400 characters) |
| --- | --- |
| S1 | "to maintain the integrity of the scientific record" |
| S2 | "Publication of the NgAgo paper was not the end of the scientific process" (the sentence continues) |
| S3 | "continued inability of the research community to replicate the key results" (authors' statement as reported) |

- **Gaps and uncertainty:**
  - No PMID was retrieved for S1, S2 or S5.
  - The four replication-failure papers were not opened; only their citations in the notice were read.
  - The exact publication date of the retraction note is not shown on its page; 2 August 2017 comes from S3 and S4.
  - The outcome of the university's later investigation was seen only in a Wikipedia excerpt: unverified.
  - Not researched: whether NgAgo has any accepted non-editing use today. The record should be scoped to the human genome-editing claim, not to the protein.
- **Self-assessment:** Retraction is documented by the notice itself (S1) and by the journal's editorial (S2), with independent confirmation from Nature's news desk (S3) and Retraction Watch (S4). The lesson is the journal's own stated reading of the episode (S2).

## Case 3: black\_swan

- **Subject (technology or scenario name):** Births from CRISPR-edited human embryos (the He Jiankui case, 2018)
- **Domain:** genomics
- **One-line summary (max 250 characters):** In November 2018 He Jiankui's team was revealed to have produced twins from CRISPR-edited embryos. A Chinese court jailed him, and 18 scientists called for a global moratorium on clinical germline editing.
- **Proposed record fields (black\_swan):**
  - title\_en: Unsanctioned births from CRISPR-edited embryos lead to convictions and a moratorium call. \[inference: wording is mine; the events are in S3, S5 and S6\]
  - trigger\_signs:
    1. The December 2015 summit statement said clinical germline editing would be irresponsible until safety and broad societal consensus were met. \[fact: S1\]
    2. About five dozen people outside the study knew or suspected the plan before it became public; several say they argued against it. \[fact: S4\]
    3. A March 2017 hospital ethics application and a June 2017 consent meeting preceded the births; an August 2017 conference talk on CCR5 editing omitted the trial. \[fact: S4\]
    4. A trial entry was submitted to the Chinese Clinical Trial Registry on 8 November 2018, where a journalist found it before the announcement. \[fact: S5\]
  - impact\_estimate: {min: 2, max: 3, unit: "children born from edited embryos"}. \[fact: S3\] Twins were born in late 2018 and the court stated that a third baby had been born. Other documented impact: three people sentenced, He to three years in prison and a 3 million yuan fine \[fact: S3\]; 18 signatories proposing an initial five-year moratorium \[fact: S6\].
  - supporting\_evidence: S2 (the summit committee's list of flaws in the procedure), S3 (sentences and official bans), S6 (moratorium call, which describes the 2015 statement as inadequate in light of later events).
  - narrative\_survival: 0.9. \[inference: the case is the reference point of S2, S5 and S6 and is named in this ledger's own search guidance; no evidence of fading was looked for\]
- **Ledger-ready lesson/statement:** He Jiankui's 2018 use of CRISPR-edited embryos led to at least two births, a three-year prison sentence in China and a 2019 call by 18 scientists for a global moratorium.
- **Sources:**

| S# | title | authors | venue | year | DOI | PMID | URL | access | retraction status | exactly what it documents |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | On Human Gene Editing: International Summit Statement | Organizing Committee for the International Summit on Human Gene Editing | National Academies (statement) | 2015 | none | none | [nationalacademies.org](https://www.nationalacademies.org/news/2015/12/on-human-gene-editing-international-summit-statement) | full | not applicable | Conditions under which clinical germline editing would be irresponsible; finding that they were not met in 2015; call for an ongoing international forum |
| S2 | Statement by the Organizing Committee of the Second International Summit on Human Genome Editing | Organizing Committee | National Academies (statement) | 2018 | none | none | [nationalacademies.org](https://www.nationalacademies.org/news/2018/11/statement-by-the-organizing-committee-of-the-second-international-summit-on-human-genome-editing) | full | not applicable | Committee heard the claim of edited embryos and twins; lists inadequate medical indication, poor protocol, failure to protect subjects, lack of transparency; calls for independent verification and a registry |
| S3 | What CRISPR-Baby Prison Sentences Mean for Research | not shown (republication; original publisher appears to be Nature) | Scientific American | date unverified (the tool returned 3 January 2019, which cannot be right for a December 2019 sentencing) | none seen | none | [scientificamerican.com](https://www.scientificamerican.com/article/what-crispr-baby-prison-sentences-mean-for-research/) | full | not applicable | He: three years for illegal medical practice and 3 million yuan fine; Zhang Renli: two years and 1 million yuan; Qin Jinzhou: 18 months suspended and 500,000 yuan; third baby; ministry bans on the three |
| S4 | The untold story of the 'circle of trust' behind the world's first gene-edited babies | Cohen J | Science (read via Pulitzer Center republication) | 2019 | identifier not recalled | identifier not recalled | [pulitzercenter.org](https://pulitzercenter.org/stories/untold-story-circle-trust-behind-worlds-first-gene-edited-babies) | full | not applicable | List of about five dozen people who knew or suspected; named scientists and what each did; March 2017 ethics application (signatures later said by the hospital to be suspected forgeries); June 2017 consent meeting; August 2017 Cold Spring Harbor talk |
| S5 | CRISPR'd babies: human germline genome editing in the 'He Jiankui affair' | Greely HT | Journal of Law and the Biosciences 6(1):111-183 | 2019 | 10.1093/jlb/lsz010 | 31666967 (PMCID PMC6813942) | [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6813942/) | partial (first 100,000 of 268,549 characters) | none seen | Story broke 25 November 2018 via MIT Technology Review; registry entry submitted 8 November 2018; prior warnings (2015 statement, 2017 NAS/NAM report, 2018 Nuffield report); national bans in at least 11 countries |
| S6 | Adopt a moratorium on heritable genome editing | Lander E, Baylis F, Zhang F, Charpentier E, Berg P, and 13 others | Nature 567, 165-168 | 2019 | 10.1038/d41586-019-00726-5 (excerpt only; not printed on the PDF read) | none seen | [PDF](https://media.nature.com/original/magazine-assets/d41586-019-00726-5/d41586-019-00726-5.pdf) | full | none seen | Moratorium call; about 30 nations bar clinical germline editing; proposed initial five-year period; statement that scientists aware of the work did not take adequate measures to stop it |
| S7 | He Jiankui faces three years in prison for CRISPR babies | not shown | MIT Technology Review | 2019 | none | none | [technologyreview.com](https://www.technologyreview.com/2019/12/30/131061/he-jiankui-sentenced-to-three-years-in-prison-for-crispr-babies/amp/) | excerpt only (paywalled) | not applicable | Sentence handed down 30 December by Shenzhen Nanshan District People's Court; court said the plan dated from 2016 |

- **Verbatim quotes:**

| S# | quote (<= 400 characters) |
| --- | --- |
| S1 | "It would be irresponsible to proceed with any clinical use of germline editing" (the sentence continues with the conditions) |
| S2 | "the procedure was irresponsible and failed to conform with international norms" |
| S3 | "The court fined He 3 million yuan (US$430,000)." |
| S4 | "five dozen people who were not part of the study" |
| S5 | "This is criminally reckless and I unequivocally condemn the experiment" (Greely citing his own press comment) |
| S6 | "We call for a global moratorium on all clinical uses of human germline editing" |

- **Gaps and uncertainty:**
  - The sentencing date (30 December 2019) and the court's name were seen only in the S7 excerpt. The court judgment and the Xinhua report were not retrieved.
  - S3's publication date is unverified.
  - The forged ethics signatures are a hospital statement reported in S4, not a court finding reported in S3.
  - Chinese regulatory changes made after the case were not researched.
  - S5 was read only in part; the author's verdict on the adequacy of earlier governance lies beyond the part read.
  - S4's DOI and the PMIDs of S4 and S6 were not retrieved.
- **Self-assessment:**
  - Low probability: \[inference\] S4 reports that Jennifer Doudna, who co-organised an early-2017 ethics meeting that He attended, learned of the experiment only in the week of the announcement, and S2 shows the committee treating it as an unverified claim. Neither source gives a prior probability.
  - High impact: criminal sentences and official bans (S3); a moratorium proposal from 18 scientists in seven countries (S6).
  - Retrospective explainability: a standing warning (S1), a documented circle of people who knew (S4) and a public registry entry (S5).

## Case 4: black\_swan

- **Subject (technology or scenario name):** 23andMe data breach (2023) followed by Chapter 11 and a court-supervised sale of its genetic database (2025)
- **Domain:** genomics
- **One-line summary (max 250 characters):** A 2023 credential-stuffing attack exposed data on nearly 7 million 23andMe users. The company filed for Chapter 11 on 23 March 2025 and its customer genetic database was sold under court supervision.
- **Proposed record fields (black\_swan):**
  - title\_en: Consumer genomics leader's data breach is followed by bankruptcy and a court sale of its DNA database. \[inference: wording is mine; "followed by" is chronological, not causal\]
  - trigger\_signs:
    1. No mandatory multi-factor authentication and no extra verification before raw genetic data could be downloaded (regulator finding). \[fact: S1\]
    2. July 2023 unauthorised activity was handled as isolated incidents; an August 2023 claim of theft covering over 10 million users was dismissed as a hoax. \[fact: S1\]
    3. On 17 September 2024 all seven independent directors resigned, citing no fully financed buyout proposal and a strategic disagreement with the CEO. \[fact: S3\]
    4. The 28 January 2025 results stated substantial doubt about going concern; cash fell from $216.5 million (March 2024) to $79.4 million (December 2024). \[fact: S6\]
  - impact\_estimate: {min: 7000000, max: 13000000, unit: "individuals"}. Minimum: users affected by the breach, given as "nearly 7 million" \[fact: S5\]. Maximum: about 13 million customers per court documents at the time of the sale \[fact: S4\]; treating all of them as affected by the sale is an \[inference: the sold assets were substantially all of the consumer genetics business\]. Other excerpts give 6.9 million and 15 million (excerpt only).
  - supporting\_evidence: S2 (the Chapter 11 release says the company intends to resolve liabilities from the October 2023 cyber incident), S4 (court approval of a $305 million sale to TTAM Research Institute; 27 states and the District of Columbia sued over sale of genetic data without consent), S1 (a fine of 2.31 million pounds).
  - narrative\_survival: 0.7. \[inference: heavily covered in 2025 general and trade press (S4, S5), but the database stayed with a founder-led nonprofit, which may soften the story over time\]
- **Ledger-ready lesson/statement:** 23andMe disclosed a breach affecting nearly 7 million users in October 2023, filed for Chapter 11 on 23 March 2025, and a court approved a $305 million sale of its assets.
- **Sources:**

| S# | title | authors | venue | year | DOI | PMID | URL | access | retraction status | exactly what it documents |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | 23andMe fined 2.31 million pounds for failing to protect UK users' genetic data | Information Commissioner's Office | ICO news release | 2025 | none | none | [ico.org.uk](https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2025/06/23andme-fined-for-failing-to-protect-uk-users-genetic-data) (read via the [cy.ico.org.uk mirror](https://cy.ico.org.uk/about-the-ico/media-centre/news-and-blogs/2025/06/23andme-fined-for-failing-to-protect-uk-users-genetic-data)) | full | not applicable | Credential stuffing, April to September 2023; 155,592 UK users; list of security failings; July, August and October 2023 warning signs; breach confirmed after stolen data was advertised on Reddit; fixes sufficient by end of 2024 |
| S2 | 23andMe Initiates Voluntary Chapter 11 Process to Maximize Stakeholder Value Through Court-Supervised Sale Process | 23andMe Holding Co. | company press release (GlobeNewswire) | 2025 | none | none | [globenewswire.com](https://www.globenewswire.com/news-release/2025/03/24/3047517/0/en/23andMe-Initiates-Voluntary-Chapter-11-Process-to-Maximize-Stakeholder-Value-Through-Court-Supervised-Sale-Process.html) | full | not applicable | Filing on 23 March 2025 in the Eastern District of Missouri; sale of substantially all assets; up to $35 million DIP financing; CEO resignation; intent to resolve liabilities from the October 2023 cyber incident; statement on customer data |
| S3 | Independent Directors of 23andMe Resign from Board (Form 8-K, Exhibit 17) | independent directors of 23andMe | SEC EDGAR | 2024 | none | none | [sec.gov](https://www.sec.gov/Archives/edgar/data/1804591/000119312524221081/d894676dex17.htm) | full | not applicable | Seven named directors resigned on 17 September 2024; reasons given in their letter |
| S4 | Anne Wojcicki's nonprofit gets court approval to buy 23andMe for $305 million | Associated Press | AP via NY1 | 2025 | none | none | [ny1.com](https://ny1.com/nyc/all-boroughs/ap-top-news/2025/07/01/anne-wojcickis-nonprofit-gets-court-approval-to-buy-23andme-for-305-million) | full | not applicable | $305 million sale to TTAM approved by Judge Brian C. Walsh; rival $256 million Regeneron bid; about 13 million customers; 27 states and DC sued; five states still opposed |
| S5 | 23andMe customers notified of bankruptcy and potential claims; deadline to file is July 14 | Loizos C | TechCrunch | 2025 | none | none | [techcrunch.com](https://techcrunch.com/2025/05/11/23andme-customers-notified-of-bankruptcy-and-potential-claims-deadline-to-file-is-july-14) | full | not applicable | Breach disclosed October 2023 and affected nearly 7 million users; data types exposed; $30 million class settlement on hold; company and 11 subsidiaries filed |
| S6 | 23andMe Reports Third Quarter Fiscal Year 2025 Financial Results | 23andMe Holding Co. | company press release (GlobeNewswire, read via Manila Times republication) | 2025 | none | none | [manilatimes.net](https://manilatimes.net/2025/01/29/tmt-newswire/globenewswire/23andme-reports-third-quarter-fiscal-year-2025-financial-results/2046264) | full | not applicable | Cash balances at three dates; going-concern statement; Special Committee costs |

- **Verbatim quotes:**

| S# | quote (<= 400 characters) |
| --- | --- |
| S1 | "23andMe failed to take basic steps to protect this information." (John Edwards, UK Information Commissioner) |
| S2 | "No Changes to Customer Data Management and Access" (summary line of the release) |
| S3 | "we differ on the strategic direction for the Company going forward" |
| S4 | "privacy concerns related to customers' genetic information also emerged" |
| S5 | "compromised sensitive personal information of nearly 7 million users" |
| S6 | "substantial doubt about the Company's ability to continue as a going concern" |

- **Gaps and uncertainty:**
  - No source read establishes that the breach caused the bankruptcy. S2 names breach liabilities among several reasons; weak demand is cited in press excerpts only.
  - The ICO penalty notice of 5 June 2025 (PDF) was seen in search results but not opened. It is the primary document behind S1.
  - 23andMe's own October 2023 disclosure and its SEC filings on the breach were not opened.
  - Customer counts differ across sources: about 13 million (S4) against 15 million (excerpt only).
  - The closing date of the sale (14 July 2025) was seen in an excerpt only.
  - Not researched: what happened to the data after closing, and the outcome of the states' objections.
- **Self-assessment:**
  - Low probability: \[inference\] 23andMe was valued at $3.5 billion when it listed in 2021 (excerpt only); a court sale of a 13-million-person genetic database had no precedent in the sources read.
  - High impact: scale of exposure (S5), regulatory penalty (S1), bankruptcy and sale (S2, S4), litigation by 27 states (S4).
  - Retrospective explainability: the regulator itself lists dated, missed warning signs (S1); the governance and liquidity signals are in the company's own filings and releases (S3, S6).

## Case 5: black\_swan

- **Subject (technology or scenario name):** FDA clinical hold on the Phase 3 trials of nex-z (nexiguran ziclumeran, NTLA-2001), an in vivo CRISPR therapy (2025)
- **Domain:** genomics
- **One-line summary (max 250 characters):** On 29 October 2025 the FDA put both Phase 3 trials of Intellia's in vivo CRISPR therapy nex-z on clinical hold after a Grade 4 liver event in one patient, who later died. The holds were lifted in January and March 2026.
- **Proposed record fields (black\_swan):**
  - title\_en: FDA clinical hold on a Phase 3 in vivo CRISPR therapy after a severe liver event. \[inference: wording is mine; the events are in S1, S2 and S3\]
  - trigger\_signs:
    1. Phase 1 data in ATTRv-PN: three participants had Grade 3 or greater liver enzyme elevations, described as non-serious, asymptomatic and resolving. \[fact: S3\]
    2. A 28 May 2025 SEC filing disclosed one asymptomatic MAGNITUDE patient with Grade 4 liver transaminase elevations; the company said it would keep monitoring as the trial progressed, and shares fell about 25%. \[fact: S4\]
    3. The MAGNITUDE protocol carried pre-defined pausing criteria for liver laboratory values, which the October 2025 event met. \[fact: S2\]
  - impact\_estimate: {min: 2, max: 4, unit: "months of clinical hold"}. \[inference: computed from the hold start on 29 October 2025 (S1) to the lifts in January 2026 for MAGNITUDE-2 (S3; day not verified) and on 2 March 2026 for MAGNITUDE (S2)\] Other documented impact: more than 650 and 47 patients were enrolled in the two halted trials \[fact: S1\]; milestone guidance for nex-z was suspended \[fact: S1\]; the patient died on 5 November 2025 \[fact: S3\].
  - supporting\_evidence: S1 (hold date, enrolment, guidance), S2 (lift and agreed mitigations: more liver monitoring, steroid guidance, exclusion of patients with certain liver abnormalities), S3 (clinical course and Phase 1 liver data).
  - narrative\_survival: 0.6. \[inference: the event is recent and well covered, but both holds were lifted within about four months, which may shorten its life in the narrative\]
- **Ledger-ready lesson/statement:** The FDA placed Intellia's two Phase 3 nex-z trials on clinical hold on 29 October 2025 after a Grade 4 liver event; the holds were lifted in January and March 2026.
- **Sources:**

| S# | title | authors | venue | year | DOI | PMID | URL | access | retraction status | exactly what it documents |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | Intellia Therapeutics Announces Third Quarter 2025 Financial Results and Recent Updates (Form 8-K, Exhibit 99.1) | Intellia Therapeutics, Inc. | SEC EDGAR | 2025 | none | none | [sec.gov](https://www.sec.gov/Archives/edgar/data/1652130/000119312525269479/d53244dex991.htm) | full | not applicable | Event reported 27 October 2025; FDA hold on both INDs on 29 October 2025; patient's death; more than 650 and 47 patients enrolled; Grade 4 elevations in under 1% of MAGNITUDE patients; guidance suspended |
| S2 | Intellia Therapeutics Announces FDA Lift of Clinical Hold on MAGNITUDE Phase 3 Clinical Trial in ATTR-CM | Intellia Therapeutics, Inc. | company press release | 2026 | none | none | [ir.intelliatx.com](https://ir.intelliatx.com/news-releases/news-release-details/intellia-therapeutics-announces-fda-lift-clinical-hold-0) | full | not applicable | Release dated 2 March 2026; event met protocol-defined pausing criteria; mitigation measures agreed with the FDA; planned trial sizes of about 1,200 and about 60 |
| S3 | Intellia Therapeutics, Inc. Form 10-K for fiscal year 2025 | Intellia Therapeutics, Inc. | SEC EDGAR | 2026 | none | none | [sec.gov](https://www.sec.gov/Archives/edgar/data/1652130/000119312526076550/ntla-20251231.htm) | partial (first 100,000 of 717,155 characters) | not applicable | Death on 5 November 2025; investigator attributed it to septic shock secondary to a perforated duodenal ulcer; course included acute liver injury treated with corticosteroids; MAGNITUDE-2 hold lifted January 2026; Phase 1 liver enzyme elevations |
| S4 | Intellia filing spurs safety concerns over CRISPR drug | Jensen K | BioPharma Dive | 2025 | none | none | [biopharmadive.com](https://www.biopharmadive.com/news/intellia-crispr-liver-enzyme-adverse-event-ttr-cardiomyopathy/749231/) | full | not applicable | 28 May 2025 disclosure of a Grade 4 transaminase elevation; 365 patients recruited at that point; about 25% share drop; analysts saying timelines were intact |

- **Verbatim quotes:**

| S# | quote (<= 400 characters) |
| --- | --- |
| S1 | "the company has suspended its milestone guidance for nex-z pending regulatory alignment" |
| S2 | "enhanced monitoring of liver laboratory tests" |
| S3 | "As previously reported, three participants had Grade 3 or greater liver enzyme elevations" |
| S4 | "We continue to monitor these events as the Magnitude study progresses" (company statement as quoted) |

- **Gaps and uncertainty:**
  - No source read establishes that nex-z caused the death. S3 gives the investigator's attribution to septic shock secondary to a perforated duodenal ulcer, with acute liver injury in the course.
  - Every fact comes from the sponsor or from press reporting on the sponsor's filings. The FDA's hold letter and any FDA statement were not retrieved.
  - The exact day of the January 2026 lift for MAGNITUDE-2 was not verified.
  - Trial identifiers NCT06128629 and NCT06672237 were seen in a trade-press excerpt only and were not checked on ClinicalTrials.gov: unverified.
  - The original 28 May 2025 SEC filing was not opened; S4 reports it.
  - Whether the liver events relate to the editing, to the lipid nanoparticle delivery or to the individual patient is not established in the sources read. No comparison with other in vivo editing programmes was researched.
- **Self-assessment:**
  - Low probability: the sponsor put Grade 4 liver transaminase elevations at under 1% of MAGNITUDE patients (S1), and analysts treated the May 2025 signal as leaving timelines intact (S4).
  - High impact: two Phase 3 trials with about 700 enrolled patients halted, guidance suspended (S1), and new exclusion and monitoring rules on resumption (S2).
  - Retrospective explainability: liver enzyme elevations were already on record in Phase 1 (S3) and in a May 2025 filing (S4), and the protocol anticipated the event class (S2).

## Candidates considered and not returned

The five-case limit was reached, so these were not researched. They are leads from general knowledge only; no source was opened for any of them and every item is unverified.

- Helicos single-molecule sequencing (possible graveyard)
- SOLiD sequencing by ligation (possible graveyard)
- Restrictions on Illumina sequencer sales in China in 2025 (possible black swan, supply chain and regulation)
- Enrolment pause in an in vivo base-editing trial in 2024 (possible black swan, safety)
- The 1999 death of a gene therapy trial participant (possible black swan; gene therapy rather than genomics, so domain fit is doubtful)

## Closing checklist

| Checklist item | Result |
| --- | --- |
| \[ \] No identifier was invented from memory | Met. Each DOI, PMID and PMCID shown was seen on a fetched page or in a search-result excerpt; excerpt-only identifiers are flagged, and missing ones are written "identifier not recalled". |
| \[ \] Every fact has an S# source | Met for the record fields. Facts seen only in excerpts are kept out of the fields and listed under Gaps. |
| \[ \] Inferences are labelled \[inference\] | Met. Classifications into enumerated values, peak years, impact ranges and narrative\_survival scores are all labelled as inferences. |
| \[ \] Quotes are verbatim and <= 400 characters | Length met (all under 15 words). Verbatim status is as returned by the page-reading tool and was not checked by eye: spot-check before use. |
| \[ \] No DIP-\* identifier was invented | Met. None appears in this document. |
| \[ \] If evidence was insufficient, I returned fewer cases | Not triggered. Five cases are returned; the weakest fields are named in each case's Gaps and Self-assessment. |
