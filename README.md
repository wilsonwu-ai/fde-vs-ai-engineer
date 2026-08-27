# Forward deployed, and the word Palantir stopped using

**In February 2024, Palantir changed three words in a risk factor. It is the most interesting fact about the forward-deployed engineer boom, and nobody has mentioned it.**

Here are the same sentence from two consecutive annual reports, word-for-word identical except for the part in bold:

> **FY2022 10-K** (filed 2023-02-21) — "…the ability of our **forward-deployed engineers** to assist our customers in identifying new use cases, modernizing their data architectures…"

> **FY2023 10-K** (filed 2024-02-20) — "…the ability of our **employees** to assist our customers in identifying new use cases, modernizing their data architectures…"

The FY2023 filing contains **zero** occurrences of "forward-deployed."

Across all Palantir SEC filings, the phrase "forward-deployed engineers" appears in **24 filings between 2020-07-06 and 2023-08-08, and none since.** The company that invented the term retired it from its regulatory language in early 2024 — precisely as the rest of the industry started adopting it.

I verified all of this myself. You can too, in about thirty seconds:

```bash
curl -H "User-Agent: Your Name you@example.com" \
  "https://efts.sec.gov/LATEST/search-index?q=%22forward-deployed+engineers%22&ciks=0001321655"
```

That is where this article starts, because it suggests the interesting question is not "what is an FDE?" but "why does everyone want to be one now, at the exact moment the originator stopped saying it?"

---

## What prompted this

Alexey Grigorev published [an analysis of 113 AI FDE job postings](https://aishippingblog.com/p/what-ai-forward-deployed-engineers) in July 2026. It's a good piece of work and the method is sound. I set out to extend it and instead found that **my numbers and his disagree so violently that the disagreement is the finding.**

I pulled all **122 live postings** with "Forward Deployed" in the title from seven companies' applicant-tracking APIs — Anthropic and Scale AI and Glean via Greenhouse, OpenAI and Sierra and Decagon via Ashby, Palantir via Lever — and coded them the same way.

| Claim | His figure | Mine (122 postings) | |
|---|---:|---:|---|
| RAG | 50% | **0%** | contradicted |
| LangChain | 32% | **0%** | contradicted |
| Prompt engineering | 56% | 5% | contradicted |
| Vector databases | 23% | 3% | contradicted |
| AWS / GCP / Azure | 40 / 36 / 32% | 18 / 8 / 10% | contradicted |
| Docker / Kubernetes | 35 / 31% | 7 / 12% | contradicted |
| **Travel required** | **10%** | **70%** | contradicted, badly |
| Python | 89% | 80% | confirmed |
| React | 14% | 12% | confirmed |
| Eval / testing / monitoring | 41% | 40% | confirmed |
| TypeScript | 29% | 52% | contradicted, *upward* |

Zero. Not "low" — **zero postings out of 122 mention RAG or LangChain.** The result survives excluding Palantir, which is 61% of my sample.

### The travel number is the one that matters

His figure says 10% of FDE postings mention travel. Mine says 70%, and every flagship posting doesn't just mention it — it quantifies it:

| Company | Travel |
|---|---|
| OpenAI (FDE and FDSE) | "Travel up to 50% is required" |
| Anthropic FDE | 25% |
| Anthropic Technical Deployment Lead | 25–50% |
| Glean Founding FDE | 25–50% |
| Palantir FDSE | 25% |
| Palantir Deployment Strategist | "Ability to travel 25 – 75% required" |
| Scale AI | 25–50% |

If you are deciding whether to pursue this career, the difference between "10% of jobs involve travel" and "the job is half travel" is the entire decision. **His 10% is a keyword-extraction artefact.**

### But he isn't wrong, and this is the real point

The temptation is to say his data is bad. I don't think that's it, and the fairer reading is more interesting.

His sample is drawn from an AI-jobs universe — 4,894 AI-engineering postings scraped monthly. That universe is dominated by mid-market vendors, consultancies and integrators, who advertise the buzzword stack: RAG, LangChain, vector databases, prompt engineering. My sample is seven frontier labs and Palantir, who advertise production engineering, evaluation, and getting on a plane.

> **There are two FDE markets, and they barely share vocabulary.** One is hiring people to build RAG pipelines with LangChain. The other is hiring people to ship production software inside a customer's infrastructure and be on site while it happens. Both call the role "forward deployed."

Which one you're applying to determines what you should learn, what you'll be paid, and how many nights you'll spend in a hotel. No amount of aggregate analysis tells you which one a given posting is — but three signals do, and I'll get to them.

---

## The distinction that actually holds up

Every article about this role tries to distinguish FDE from solutions engineer, sales engineer, and consultant by comparing responsibility lists. The lists all look the same, because everyone writes the same list.

There's a better test, and it's machine-readable. Ashby publishes each posting's pay *structure*, including whether any component is commission. Across every **priced** live posting at OpenAI, Sierra and Decagon — 1,084 postings, of which these are the priced ones:

| Role family | Priced postings | Carry commission |
|---|---:|---:|
| **Forward deployed / deployment engineer** | 30 | **0%** |
| Applied AI Engineer | 10 | 0% |
| Architect (Applied AI / Solutions) | 16 | 38% |
| **Solutions engineer / sales engineer** | 21 | **90%** |

Decagon shows the whole thesis on one screen. Its *Agent Deployment Engineers* sit in a department called "Customer Team" and carry no commission; its *Directors of Solutions Engineering* sit in "Sales" and do.

```mermaid
flowchart LR
    Q{"How is the<br/>role paid?"}
    Q -->|"base + equity<br/>no quota"| E["ENGINEER<br/>FDE, Applied AI Engineer"]
    Q -->|"OTE + commission"| S["SELLER<br/>Solutions / Sales Engineer"]
    Q -->|"sometimes both"| A["ARCHITECT<br/>straddles, 38% carry quota"]
```

**FDEs are paid like engineers. Sales engineers are paid like sellers. The compensation instrument classifies more reliably than the title does**, because titles are marketing and pay structure is a commitment.

Watch what it catches that a title search misses. Decagon's *Field Engineer* — "own the technical win… partnering with Account Executives" — carries commission. It never appears in a search for "forward deployed," and it reads like an engineering role, but it is paid like a seller. Run the check on any posting whose title you are unsure about.

### Anthropic's three adjacent roles are a natural experiment

The same company, the same quarter, three neighbouring titles. The coding bar is the whole distinction, in five words:

| Title | Years | Coding requirement | Travel |
|---|---|---|---|
| Forward Deployed Engineer | 4+ | "experience shipping production applications" | 25% |
| Applied AI Engineer | 4+ | "proficiency in Python or TypeScript" | occasional |
| Applied AI Architect | 5+ | **"Comfortable with python"** | occasional |
| Technical Deployment Lead | — | **"You won't write production code"** | 25–50% |

"Comfortable with python" versus "shipping production applications." That posting also self-describes as "a Pre-Sales architect," which settles where it sits.

---

## What it pays

All bands below are employer-posted, pulled from the companies' own ATS APIs.

| Company | Role | Band |
|---|---|---|
| **Anthropic** | Technical Deployment Lead | **$275K–$380K** |
| Anthropic | Forward Deployed Engineer | $280K–$320K |
| Anthropic | Applied AI Engineer | $200K–$320K |
| Anthropic | Applied AI Architect | $240K–$315K |
| **OpenAI** | Forward Deployed Software Engineer | $185K–$325K |
| OpenAI | Forward Deployed Engineer | $162K–$280K |
| OpenAI | *Software Engineer, API (comparator)* | **$293K–$385K** |
| **Sierra** | Deployed Infrastructure Engineer | **$230K–$390K** |
| Sierra | *Software Engineer, Agent Architecture (comparator)* | **$230K–$390K — identical** |
| **Palantir** | Forward Deployed Software Engineer | $135K–$200K |
| Palantir | *Backend Software Engineer (comparator)* | **$135K–$200K — identical** |
| Palantir | Deployment Strategist | $110K–$170K |
| **Glean** | Founding Forward Deployed Engineer | $160K–$270K |

Two things fall out.

**Where FDE sits inside engineering, it is paid exactly like engineering.** Palantir's forward-deployed and backend bands are the same numbers. Sierra's are the same numbers. That is what it looks like when a company means it.

**Where it sits outside engineering, it is paid less than that company's own engineers.** OpenAI's FDE tops out at $280K while its API engineers start at $293K.

Scale AI runs the cleanest experiment of all — identical titles differing only by a parenthetical:

| Level | (Applied AI) | (Forward Deployed Engineering) |
|---|---|---|
| Frontier Agents Engineer | $180K–$225K | $180K–$225K — same |
| **Senior** | $216K–$270K | **$252K–$315K** |
| Staff | $252K–$315K | $252K–$315K — same |

The premium appears at exactly one level, and the Senior forward-deployed band is precisely the Staff Applied AI band. **That isn't a percentage premium. It's a one-level uplift**, and only where the ladder pinches.

⚠️ These are posted bands with no independent cross-check against levels.fyi or Glassdoor. Posted bands are arguably better evidence than self-reported surveys, but they are one source.

---

## Does the role get absorbed into professional services?

This is the sceptic's question — asked, in almost these words, in the comments under Alexey's piece: do these teams stay small on purpose, or get reorganised into "professional services" and lose the plot?

It is answerable, and the answer is that **five companies picked five different designs.**

```mermaid
flowchart TD
    Q["Where does forward-deployed<br/>engineering live?"]
    Q --> D["DATABRICKS<br/>94 of 120 postings sit in a<br/>dept named Professional<br/>Services Operations"]
    Q --> P["PALANTIR<br/>absorbed into core engineering;<br/>term deleted from SEC filings"]
    Q --> O["OPENAI / ANTHROPIC<br/>in-house FDE dept, PLUS a<br/>separately capitalised<br/>services company"]
    Q --> S["SIERRA / GLEAN<br/>small, in-house,<br/>engineering pay parity"]
```

**Databricks did exactly what the sceptics feared.** 94 of its ~120 forward-deployed postings sit in a Greenhouse department called "Professional Services Operations," two are titled "Sr. Forward Deployed Engineer – National Security Professional Services," and its own engineering blog describes "formalizing this OKR-driven FDE model as part of Databricks Professional Services offerings." Incidentally, Databricks is the largest FDE employer I found — more postings than Palantir.

**Palantir went the other way**, absorbing the function into engineering and quietly dropping the label.

**And in May 2026, both frontier labs split the difference — within a week of each other.** Anthropic announced an enterprise AI services company on 4 May with Blackstone, Hellman & Friedman and Goldman Sachs as founding partners. OpenAI announced The OpenAI Deployment Company on 11 May: $4B from TPG and Advent at a $14B valuation, with OpenAI as partner rather than owner, and a first acquisition of a 150-person UK FDE consultancy.

Neither lab moved its own FDE org into these vehicles. OpenAI still runs 22 forward-deployed reqs as its own top-level department.

Barry McCardel — Hex's CEO, five years a Palantir Deployment Strategist — supplies the discriminator that makes sense of all of it: if you have "a team of bean-counters sweating customer margins, you're really doing Solution Engineering or Professional Services."

> A PE-backed vehicle acquiring consultancies exists precisely to sweat customer margins. **Both labs deliberately split the two functions apart**: in-house FDE stays R&D-shaped and unmeasured on margin; margin-managed delivery lives in a separate company with separate investors.

So the question isn't "will this drift into consulting?" It's **"which of five designs did this specific employer choose?"** — and you can answer that from one API call before you apply.

---

## Three signals to check before you apply

Everything above collapses into three checks that take ten minutes:

1. **What department is the req in?** Fetch the company's Greenhouse or Ashby board as JSON. "Engineering" and "Professional Services Operations" are different careers with the same title.
2. **Does the posting carry commission?** Ashby publishes the flag. Commission means you have a quota, whatever the title says.
3. **What does it pay relative to that company's own backend engineers?** Pull both bands. Parity means the company means it. A discount tells you where the role actually sits.

Add a fourth if you're deciding rather than comparing: **find the travel percentage**, and believe it.

---

## On the "2006" origin story

Almost every write-up, Alexey's included, opens with Palantir inventing the FDE model in 2006. I went looking for the primary source and it isn't there.

Bisecting Internet Archive captures of Palantir's careers page:

| Capture | "Forward Deployed" postings |
|---|---|
| **2008-07-09** | **0** |
| **2008-07-31** | **1** |

The title first appears in a 22-day window in **July 2008**, and the structure is the surprise. The earlier page lists 16 roles across five categories. The later page has those same 16 plus a brand-new "International" category containing exactly one job: **Forward Deployed Engineer – Australia.**

**FDE was not a rename of the domestic delivery role.** "Client Services Engineer" and "Embedded Analyst" both continue alongside it, with unchanged counts. It was born as a single international-expansion posting. The "Forward Deployed *Software* Engineer" variant — the one that became Palantir's Delta track — doesn't appear until October 2010. "Deployment Strategist" is listed by 2013.

A sweep of 2,198 archived URLs across the whole palantirtech.com domain from 2004–2013 finds nothing matching "forward" before 2009. *The one hole: blog post bodies were not searched, only URLs, so a pre-2008 blog usage isn't strictly ruled out.*

The accurate sentence: **Palantir named the Forward Deployed Engineer role in July 2008, as a single posting for Australia, alongside rather than in place of its existing delivery titles.**

---

## The framing problem, and who this role is actually for

One more thing worth saying, because it undercuts the title of this very article. Across **2,281 open roles** at those seven companies, the number titled plain "AI Engineer" is **zero**. There are 122 titled "Forward Deployed [something]."

"FDE vs AI Engineer" compares a real job title against a category label that the companies doing the hiring do not use.

And a caution on the growth statistic. The widely repeated "FDE postings grew 4x in six months" is **posting volume, not jobs.** Databricks posts one role 14 times across 14 cities. Palantir posts FDSE 51 times, largely one role across 20 locations. OpenAI posts per city. One company changing its posting practice moves a market-wide count by 50 without a single new job existing.

**Who the role is genuinely for**, on the evidence: four of seven companies say so explicitly in the posting.

> Anthropic: "Former technical founders are also encouraged to apply."
> Glean: "Former technical founders are strongly encouraged to apply."

OpenAI and Decagon say versions of the same. Palantir, Scale and Sierra say nothing of the kind. If you have run something and shipped software, four of these seven doors are written open for you — which is a far more actionable fact than any percentage in this article.

---

## Method, and what I could not verify

**Verified first-hand:** the Palantir SEC filing analysis (EDGAR full-text search plus both 10-K documents fetched and diffed); the commission-structure counts, reproduced across all three Ashby boards with `scripts/check_board.py`; Anthropic's $280–320K band and OpenAI's department placements, re-pulled with the same script.

**One correction I had to make to my own work:** my first version of `check_board.py` read a field called `offersCommission` that does not exist in Ashby's schema, so every posting came back "no commission" and the sales-engineer rate printed as 0%. Commission is actually a `compensationType` component inside `compensationTiers`. The bug also conflated *unpriced* postings with *no commission*; unpriced ones are now excluded from the denominator rather than counted as zero. The corrected numbers are the ones in the table above.

**Verified by the research pass, spot-checked by me:** the remaining compensation bands; the 122-posting keyword coding; the Internet Archive bisect; the founder-language quotes.

**Reported from research, not personally reproduced:** the May 2026 services-company announcements and their terms; the McCardel blog post; the Databricks engineering blog; Palantir's pre-2010 dedicated-URL dates.

**Could not verify, and deliberately absent:** any pilot-to-production failure rate. The "95% of enterprise GenAI pilots fail" figure that circulates is contested and I could not trace it to a primary document, so this article makes no claim about why enterprise AI stalls. It is the obvious "why now" argument and I don't have the evidence for it.

**Also unverified:** Grigorev's responsibility percentages (90% client engagement, 87% production deployment, and so on). I coded skills and travel, not responsibilities. His "21% of non-FDE AI roles are customer-facing" is unverifiable without his dataset.

**My own sample is biased**, in the opposite direction to his: seven hand-picked elite employers, 61% Palantir, measured at a point in time against his seven-month cumulative scrape. The zero-hits result for RAG and LangChain survives every slice I tried. Treat the rest as directional.

## Sources

- Palantir filings — [EDGAR full-text search](https://efts.sec.gov/LATEST/search-index?q=%22forward-deployed+engineers%22&ciks=0001321655) · [FY2022 10-K](https://www.sec.gov/Archives/edgar/data/1321655/000132165523000011/pltr-20221231.htm) · [FY2023 10-K](https://www.sec.gov/Archives/edgar/data/1321655/000132165524000022/pltr-20231231.htm)
- Job boards — [Anthropic](https://boards-api.greenhouse.io/v1/boards/anthropic/jobs) · [OpenAI](https://api.ashbyhq.com/posting-api/job-board/openai?includeCompensation=true) · [Palantir](https://api.lever.co/v0/postings/palantir?mode=json) · [Scale AI](https://boards-api.greenhouse.io/v1/boards/scaleai/jobs) · [Glean](https://boards-api.greenhouse.io/v1/boards/gleanwork/jobs)
- [Alexey Grigorev, *What AI Forward-Deployed Engineers Do*](https://aishippingblog.com/p/what-ai-forward-deployed-engineers)
- [Barry McCardel, *FDE culture*](https://www.barry.ooo/posts/fde-culture)
- [Databricks, *OKR-centric delivery*](https://www.databricks.com/en/blog/agile-and-flexible-services-deployment-okr-centric-delivery)
- [Anthropic, enterprise AI services company](https://www.anthropic.com/news/enterprise-ai-services-company) · [Pragmatic Engineer on the OpenAI Deployment Company](https://blog.pragmaticengineer.com/the-pulse-forward-deployed-engineering-heats-up-again/)

Figures current as of 26 August 2026. Job boards move daily.

## Licence

[MIT](LICENSE)
