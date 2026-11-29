# Wasatch Customer Intelligence

## Track B AI and Analytics

**Recommendation:** WOC should pilot a centralized customer-service CRM with a shared FAQ, channel dashboard, and staff-reviewed AI drafts to reduce slow digital-channel resolution while retaining human decisions for disputes, safety, and live availability.

Wasatch Outfitters Collective is the fictional course client. Of 800 supplied support tickets, 483 (60.4%) arrived through Email or Instagram DM. Mean resolution time was 23.56 and 24.61 hours respectively, versus approximately 2.06 hours for Phone and 2.05 for Web Form. These are descriptive comparisons, not proof that a channel causes delay. The data has no first-response timestamp or active handling minutes.

## Team

Ivy Liu (Liu Cheuk Chi), Mujtaba Waqas, Brissia Lozano, and Jazmin Fabian. Primary responsibilities follow the original proposal. See [team roles](team_roles.md). Assigned responsibilities do not prove completed contributions.

## Evidence and navigation

| Folder | Artifact and use |
|---|---|
| [lab2-tableau](lab2-tableau/README.md) | Original Tableau workbook and memo, original embedded preview, portable WOC-only workbook candidate, and readable data reconstruction |
| [lab3-mobile-app](lab3-mobile-app/README.md) | Original Thunkable report and three supplied WOC screens showing FAQ navigation and human support |
| [lab7-web-app](lab7-web-app/README.md) | Original three university web-app drafts and report, plus a new WOC support demonstration with real aggregate dashboard data |
| [lab8-ai-social-media-assistant](lab8-ai-social-media-assistant/README.md) | Original university Project evidence, a documented failure and correction, and a separately labeled WOC adaptation package |
| [lab9-security](lab9-security/README.md) | New WOC risk register, likelihood and impact ratings, owners, controls, and proposed incident process |
| [lab10-ai-outsourcing](lab10-ai-outsourcing/README.md) | Original trained model, two documented object tests, outsourcing screenshots, budget assumptions, and sourcing recommendation |
| [final-recommendation](final-recommendation/Executive_Recommendation.pdf) | Integrated recommendation, process design, provisional platform evaluation, governance, and staged implementation |
| [presentation](presentation/README.md) | 12-slide executive deck PDF, speaker notes, demonstration script, and editable deck link |
| [data](data/DATA_DICTIONARY.md) | Canonical source CSV and reproducible summaries |

## Live and offline prototype

Open [the WOC prototype](lab7-web-app/woc-final/index.html) in a browser. It works offline. In this portfolio repository its proposed Pages address is https://mujtaba-waqas.github.io/kpmg-woc/lab7-web-app/woc-final/ after upload and Pages deployment. Deployment has not been verified.

This final demonstration uses deterministic routing, not a connected generative model. New tickets exist only in browser memory. It does not send messages, charge or waive fees, query inventory, or access a real CRM. Historical dashboard aggregates come from the supplied 800-row CSV. Sample workflow records are explicitly labeled synthetic.

## Provenance and progress

Original lab artifacts are preserved. Final integration, WOC adaptations, risk register, and roadmap were prepared on November 27, 2026. See [source manifest](SOURCE_MANIFEST.csv), [progress record](PROGRESS_AND_PROVENANCE.md), and [rubric map](RUBRIC_EVIDENCE_MAP.md). A newly uploaded file does not establish a semester of GitHub commits. Do not backdate commits or portray university tests as WOC deployment evidence.

## Reproduce the data analysis

From this folder, run `python3 analysis/analyze.py` with pandas and matplotlib installed. The script validates IDs and counts, preserves the literal fee value `N/A`, and excludes blank satisfaction values from the satisfaction denominator. No credentials are required.

## Remaining external verification

The team must open and resave the portable workbook in Tableau, export a full-resolution dashboard screenshot, supply the Thunkable project link and remaining screen captures, run any required WOC ChatGPT Project tests, review the new risk register, publish the files, and deliver the live presentation. The task guide outside the public upload folder provides the submission steps. No Canvas submission or peer rating is claimed here.


## KPMG Sponsored WOC Consulting Project

**Team:** Wasatch Customer Intelligence  
**Track:** B — AI and Analytics  
**Members:** Mujtaba Waqas, Ivy Liu, Brissia Lozano, and Jazmin Fabian

### Business Problem

Wasatch Outfitters Collective handles customer support across
disconnected channels. Email and Instagram account for 483 of
800 support tickets (60.4%) and average approximately 24 hours
to resolve.

### Recommendation

WOC should pilot a centralized CRM, shared FAQ content, and
staff-reviewed AI assistance, while retaining human decisions
for disputes, equipment safety, and live availability.

### Project Files

The project folder contains artifacts from Labs 2, 3, 7, 8,
9, and 10, along with data analysis, a prototype, risk register,
implementation roadmap, and executive presentation.

- [Project overview and lab artifacts](kpmg-woc/README.md)
- [Executive recommendation](kpmg-woc/final-recommendation/Executive_Recommendation.pdf)
- [Presentation](kpmg-woc/presentation/README.md)
- [WOC support demonstration](kpmg-woc/lab7-web-app/woc-final/index.html)
