<div align="center">

# Rami Abdelrazzaq

**Computer Science graduate · CompTIA A+ certified · Open-source contributor**

Agentic AI · Energy forecasting · Model evaluation · Data applications

[Projects](#loadline) · [Experience](#experience) · [Open source](#open-source-contributions) · [LinkedIn](https://www.linkedin.com/in/rami-abdelrazzaq)

**B.S. Computer Science, Cum Laude — University of Houston, May 2025**

</div>

---

## Loadline

**Day-ahead electricity demand forecasting for the Texas grid**

<img src="./assets/projects/loadline-logo.png" alt="Loadline logo" width="40" height="40" align="right"/>

- **Forecasting pipeline** — Python and XGBoost combine historical demand with weather forecasts. GitHub Actions publishes hourly predictions and scores them against actual demand and ERCOT’s forecast. MLflow tracks model experiments.
- **Agentic analysis** — A LangGraph workflow uses Claude to query weather, similar days, and forecast performance. It retrieves National Weather Service discussions for context. A separate verifier checks numerical claims against a computed fact sheet and tool results, then sends failed drafts back for revision.
- **Evaluation** — In a 7,968-hour walk-forward backtest, Loadline averaged **1.48 GW** absolute error, compared with **4.43 GW** for the same-hour-last-week baseline and **1.01 GW** for ERCOT. The verifier checked 900 numerical claims across 29 replayed briefs.

[Dashboard](https://raminoodle733.github.io/loadline/) · [Source](https://github.com/RamiNoodle733/loadline) · [Live track record](https://github.com/RamiNoodle733/loadline/blob/main/track_record/README.md) · [Backtest](https://github.com/RamiNoodle733/loadline/blob/main/results/scorecard.md) · [Brief evaluation](https://github.com/RamiNoodle733/loadline/blob/main/results/brief_eval.md)

[![Loadline dashboard with an hourly ERCOT demand forecast and peak-demand drivers](./assets/projects/loadline-dashboard.jpg)](https://raminoodle733.github.io/loadline/#forecast)

## Experience

- **AI Evaluation Specialist, Outlier AI** · Nov 2024–Mar 2026. Completed 400+ technical AI evaluations over 325 hours, reviewing generated Python and JavaScript, documenting defects, and proposing corrections.
- **Coding Instructor, Coder Kids** · Aug 2024–Jan 2025. Taught Scratch and Python fundamentals and helped students debug programming and setup issues.
- **Retail Brand Representative, Mosaic / Acosta (Trend Micro program)** · Since Jul 2026. Explained consumer cybersecurity products to customers and retail staff.

## Spotlight — Animal Battle Stats

**Creator and developer** · [Website](https://animalbattlestats.com) · [Source](https://github.com/RamiNoodle733/animal-battle-stats) · [Project story](https://devpost.com/software/animal-battle-stats)

An interactive animal powerscaling database with **346 animals**, searchable rankings, detailed profiles, head-to-head comparisons, tier lists, tournament brackets, and community features. The interface brings wildlife data into the visual language of a fighting game.

Development spans interface and data visualization, responsive layouts, comparison features, release tooling, and browser verification. The stack combines JavaScript, HTML/CSS, Astro, Node.js, Vercel Functions, and MongoDB/Mongoose.

[![Animal Battle Stats homepage with animal cards, comparisons, and links to both Roblox games](./assets/screenshots/animal-battle-stats-home-4.25.jpg)](./assets/screenshots/animal-battle-stats-home-4.25.jpg)

<table>
<tr>
<td width="50%">
<a href="./assets/screenshots/animal-battle-stats-database-4.25.jpg"><img src="./assets/screenshots/animal-battle-stats-database-4.25.jpg" alt="Searchable animal database with 346 animals, power rankings, and six stat ratings" width="100%"/></a>
<sub><b>Animal database</b> — searchable rankings and comparison controls.</sub>
</td>
<td width="50%">
<a href="./assets/screenshots/animal-battle-stats-orca-4.25.jpg"><img src="./assets/screenshots/animal-battle-stats-orca-4.25.jpg" alt="Orca profile with stat bars, a radar chart, and a size comparison" width="100%"/></a>
<sub><b>Animal profiles</b> — visual ratings, measurements, abilities, and sources.</sub>
</td>
</tr>
</table>

<sub>Screenshots from the v4.25.0 release build. Ratings and simulated matchups are game-style interpretations of animal traits.</sub>

Both Roblox games use the same Animal Battle Stats research and roster.

<table>
<tr>
<td width="50%" valign="top">
<h3><img src="./assets/projects/9-islands-icon.webp" alt="" width="36" height="36" align="middle"/> &nbsp; 9 Islands RPG</h3>
<p>Explore nine islands, collect real-animal photo cards, and duel wild packs, guardians, or other players.</p>
<a href="https://www.roblox.com/games/118592355937726"><img src="./assets/projects/9-islands-cover.webp" alt="9 Islands RPG Roblox cover showing a first-person strike against a blue gorilla card" width="100%"/></a>
<br/><a href="https://www.roblox.com/games/118592355937726">Play on Roblox</a>
</td>
<td width="50%" valign="top">
<h3><img src="./assets/projects/animal-quiz-icon.webp" alt="" width="36" height="36" align="middle"/> &nbsp; Who Would Win? Animal Quiz</h3>
<p>Go head-to-head across seven rounds on animal matchups, sizes, and weights. A bot can take the second seat.</p>
<a href="https://www.roblox.com/games/113904062957932"><img src="./assets/projects/animal-quiz-cover.webp" alt="Who Would Win? Animal Quiz artwork showing a polar bear and an African lion on a golden scale" width="100%"/></a>
<br/><a href="https://www.roblox.com/games/113904062957932">Play on Roblox</a>
</td>
</tr>
</table>

<sub><a href="./assets/projects/credits.md">Game artwork and photo credits</a></sub>

## Selected projects

<table>
<tr>
<td width="68%" valign="top">
<h3><img src="./assets/cardio-vision-logo.png" alt="Cardio Vision logo" width="40" height="40" align="middle"/> &nbsp; Cardio Vision</h3>
<p><b>Boston Scientific-sponsored UH capstone</b><br/><sub>Six-person team · January–May 2025</sub></p>
<p>ECG uploads, waveform plots, and electrical-axis visualization. Contributions include database operations, bulk uploads, schema handling, responsive graphing, troubleshooting, and automated tests. Led the team’s final presentation to the sponsors.</p>
<p><sub><b>Python · Flask · SQLAlchemy · MySQL · JavaScript · Matplotlib · Plotly · pytest · Vitest</b></sub></p>
<a href="https://www.youtube.com/watch?v=EwiMXSH537k">Recorded presentation</a> · <a href="https://devpost.com/software/cardio-vision-15zp0l">Project details</a>
<br/><sub>Completed collaborative academic prototype.</sub>
</td>
<td width="32%" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=EwiMXSH537k"><img src="./assets/screenshots/cardio-vision-ecg.png" alt="Cardio Vision ECG waveform plots from the original capstone" width="250"/></a>
<br/><sub>Original capstone waveform visualization</sub>
</td>
</tr>
<tr>
<td width="68%" valign="top">
<h3><img src="./assets/cougar-degree-logo.png" alt="Cougar Degree logo" width="40" height="40" align="middle"/> &nbsp; Cougar Degree</h3>
<p><b>CodeRED Astra winner</b><br/><sub>[MLH] Best Use of DigitalOcean Gradient AI</sub></p>
<p>AI-assisted degree planning built with Mahmoud Badi and Michael Monroe. The three-person team built the award-winning DigitalOcean Gradient AI version and the original Gemini prototype.</p>
<p><sub><b>JavaScript · HTML/CSS · Node.js · Express · DigitalOcean Gradient AI</b></sub></p>
<a href="https://github.com/mvmonr0e/cougardegree/tree/hackathon-winning-version">Winning-version source</a> · <a href="https://devpost.com/software/cougar-degree">Award and project</a>
</td>
<td width="32%" align="center" valign="middle">
<a href="https://github.com/mvmonr0e/cougardegree/tree/hackathon-winning-version"><img src="./assets/screenshots/cougar-degree-planner.jpg" alt="Cougar Degree’s University of Houston degree planner home screen" width="250"/></a>
<br/><sub>Winning-version interface</sub>
</td>
</tr>
</table>

## Open-source contributions

**16 merged pull requests across 10 upstream repositories**, verified October 7, 2026. Contributions include reliability fixes, data handling, regression coverage, and documentation.

| Project | Accepted contribution | Upstream evidence |
| --- | --- | --- |
| <a href="https://github.com/openclaw/openclaw"><img src="./assets/icons/openclaw.jpg" alt="OpenClaw logo" width="28" height="28" align="middle"/></a>&nbsp; **[OpenClaw](https://github.com/openclaw/openclaw)** | Prevent gateway crash loops after failed self-updates, preserve case-distinct peer IDs during session cleanup, and clarify context-overflow recovery | [#18131](https://github.com/openclaw/openclaw/pull/18131) · [#122006](https://github.com/openclaw/openclaw/pull/122006) · [#12973](https://github.com/openclaw/openclaw/pull/12973) |
| <a href="https://github.com/simonw/sqlite-utils"><img src="./assets/icons/sqlite-utils.svg" alt="Database icon" width="28" height="28" align="middle"/></a>&nbsp; **[sqlite-utils](https://github.com/simonw/sqlite-utils)** | Empty/whitespace-only input handling, header-only CSV imports, and test-mode plugin isolation | [#837](https://github.com/simonw/sqlite-utils/pull/837) · [#707](https://github.com/simonw/sqlite-utils/pull/707) · [#719](https://github.com/simonw/sqlite-utils/pull/719) |
| <a href="https://github.com/simonw/datasette"><img src="./assets/icons/datasette.png" alt="Datasette icon" width="28" height="28" align="middle"/></a>&nbsp; **[Datasette](https://github.com/simonw/datasette)** | Numeric filter parameter coercion | [#2876](https://github.com/simonw/datasette/pull/2876) |
| <a href="https://github.com/vega/altair"><img src="./assets/icons/altair.png" alt="Vega logo" width="28" height="28" align="middle"/></a>&nbsp; **[Altair](https://github.com/vega/altair)** | Readable Unicode JSON export with an explicit ensure_ascii option, tests, and documentation | [#3952](https://github.com/vega/altair/pull/3952) |
| <a href="https://github.com/meltano/meltano"><img src="./assets/icons/meltano.png" alt="Meltano logo" width="28" height="28" align="middle"/></a>&nbsp; **[Meltano](https://github.com/meltano/meltano)** | Drop unset .env values and correct documentation | [#9825](https://github.com/meltano/meltano/pull/9825) · [#9833](https://github.com/meltano/meltano/pull/9833) · [#9827](https://github.com/meltano/meltano/pull/9827) |
| <a href="https://github.com/pandas-dev/pandas"><img src="./assets/icons/pandas.png" alt="pandas logo" width="28" height="28" align="middle"/></a>&nbsp; **[pandas](https://github.com/pandas-dev/pandas)** | Remove an unused shared aggregate documentation template | [#64052](https://github.com/pandas-dev/pandas/pull/64052) |
| <a href="https://github.com/jupyterlab/jupyterlab"><img src="./assets/icons/jupyter.png" alt="Jupyter logo" width="28" height="28" align="middle"/></a>&nbsp; **[JupyterLab](https://github.com/jupyterlab/jupyterlab)** | Naming consistency in documentation | [#18450](https://github.com/jupyterlab/jupyterlab/pull/18450) |
| <a href="https://github.com/jupyter/notebook"><img src="./assets/icons/jupyter.png" alt="Jupyter logo" width="28" height="28" align="middle"/></a>&nbsp; **[Jupyter Notebook](https://github.com/jupyter/notebook)** | Repair troubleshooting and migration documentation links | [#7824](https://github.com/jupyter/notebook/pull/7824) |
| <a href="https://github.com/TrystanScottLambert/pyFoF"><img src="./assets/icons/pyfof.svg" alt="Astronomy icon" width="28" height="28" align="middle"/></a>&nbsp; **[pyFoF](https://github.com/TrystanScottLambert/pyFoF)** | Astronomical input validation, integration, and tests | [#80](https://github.com/TrystanScottLambert/pyFoF/pull/80) |
| <a href="https://github.com/lingdojo/kana-dojo"><img src="./assets/icons/kana-dojo.png" alt="Kana Dojo organization logo" width="28" height="28" align="middle"/></a>&nbsp; **[Kana Dojo](https://github.com/lingdojo/kana-dojo)** | Educational content contribution | [#3236](https://github.com/lingdojo/kana-dojo/pull/3236) |

[Browse upstream pull requests →](https://github.com/pulls?q=is%3Apr+author%3ARamiNoodle733+is%3Amerged)

<sub>Upstream maintainers and collaborators retain credit for their projects. The review and merge records document the accepted changes, including work developed with AI assistance.</sub>

<details>
<summary>Other projects</summary>

<p><img src="./assets/icons/perfume-pal.png" alt="Perfume Pal logo" width="28" height="28" align="middle"/> <b>Perfume Pal</b> · Cloud Run Hackathon prototype</p>

Drawing on perfume-brand experience, the prototype pairs a Scent Planner with a Formula Architect to turn preferences into fragrance recipe concepts. Contributions span the concept, interface, agent prompts, and backend integration.

<sub>Python · FastAPI · Google ADK · Gemini · Docker · Google Cloud Run</sub>

[Source and setup](https://github.com/RamiNoodle733/Perfume-Pal) · [Recorded demo](https://www.youtube.com/watch?v=oRqwuaTzXdw)

<sub>The hosted demo needs repair. The video and source document the prototype.</sub>

</details>

## Technical skills

- **Languages:** Python · JavaScript · TypeScript · SQL · HTML/CSS
- **Applied AI and ML:** LangGraph · Claude tool use · retrieval-augmented generation · XGBoost · MLflow · Google ADK · model and agent evaluation
- **Web and data:** Node.js · Express · React · Next.js · Flask · FastAPI · MongoDB · PostgreSQL · MySQL
- **Delivery and verification:** Git · GitHub Actions · Docker · Linux · Vercel · Google Cloud Run · pytest · Vitest · Playwright
- **IT support training:** Windows · Ubuntu · PC hardware · Networking · Active Directory labs · Microsoft 365 · ServiceNow

## Background

- **CompTIA A+ ce** — earned June 2026.
- **Per Scholas IT Support Training** — completed June 2026; systems, hardware, networking, support workflows, and labs.
- **B.S. Computer Science, Cum Laude** — University of Houston, May 2025. Dean's List: Spring 2024, Fall 2024, Spring 2025.

## GitHub activity

[![Rami Abdelrazzaq's GitHub activity over the last 30 days](./assets/activity-graph.svg)](https://github.com/RamiNoodle733?tab=overview)

<sub>Generated daily from GitHub's contribution calendar and stored in this repository. The image shows its date range; GitHub's live contribution graph below remains the current account view.</sub>

[Refresh workflow](https://github.com/RamiNoodle733/RamiNoodle733/actions/workflows/profile-activity.yml) · [How the graph is generated](./scripts/update_activity_graph.py)
