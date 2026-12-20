# Rami Abdelrazzaq

B.S. Computer Science, Cum Laude · University of Houston · CompTIA A+ · [LinkedIn](https://www.linkedin.com/in/rami-abdelrazzaq)

[Animal Battle Stats](#animal-battle-stats) · [Developer tools](#developer-tools) · [Open source](#open-source) · [Experience](#experience) · [Other projects](#other-projects)

## Animal Battle Stats

**Creator and developer** · [Website](https://animalbattlestats.com) · [Source](https://github.com/RamiNoodle733/animal-battle-stats) · [Project story](https://devpost.com/software/animal-battle-stats)

<p align="center">
  <a href="https://animalbattlestats.com/compare?a=grizzly-bear&amp;b=gorilla&amp;nb=2"><img src="https://animalbattlestats.com/matchup-card/v1/grizzly-bear/1/gorilla/2/neutral.jpg" alt="Who would win, one grizzly bear or two gorillas? Open the matchup on Animal Battle Stats" width="560"/></a>
</p>

[**Pick a winner**](https://animalbattlestats.com/compare?a=grizzly-bear&b=gorilla&nb=2), then add a third gorilla and see how the odds change.

I built Animal Battle Stats for debates like this. It turns measurements such as weight and speed into fighting-game ratings. Each animal has a profile with sources, and the simulator lets you change the terrain or team size and run the matchup again.

The site includes rankings, tournament brackets and community discussions. I use JavaScript, Astro, Node.js and MongoDB, with release checks for desktop and mobile.

<table>
<tr>
<td width="50%" valign="top">
<h3><img src="./assets/projects/9-islands-icon.webp" alt="" width="36" height="36" align="middle"/> &nbsp; 9 Islands RPG</h3>
<a href="https://www.roblox.com/games/118592355937726"><img src="./assets/projects/9-islands-cover.webp" alt="9 Islands RPG Roblox cover showing a first-person strike against a blue gorilla card" width="100%"/></a>
<p>Hunt wild packs across nine islands, collect their cards and duel each island’s guardian.</p>
<a href="https://www.roblox.com/games/118592355937726">Play on Roblox</a>
</td>
<td width="50%" valign="top">
<h3><img src="./assets/projects/animal-quiz-icon.webp" alt="" width="36" height="36" align="middle"/> &nbsp; Who Would Win? Animal Quiz</h3>
<a href="https://www.roblox.com/games/113904062957932"><img src="./assets/projects/animal-quiz-cover.webp" alt="Who Would Win? Animal Quiz artwork showing a polar bear and an African lion on a golden scale" width="100%"/></a>
<p>Play seven rounds head-to-head. Predict a winner, match an animal’s length or guess its weight.</p>
<a href="https://www.roblox.com/games/113904062957932">Play on Roblox</a>
</td>
</tr>
</table>

<sub><a href="./assets/projects/credits.md">Game artwork credits</a> · Matchup photos by [Robert F. Tobler](https://commons.wikimedia.org/wiki/File:Kamchatka_Brown_Bear_near_Dvuhyurtochnoe_on_2015-07-23.jpg) and [Tuxyso](https://commons.wikimedia.org/wiki/File:Male_Gorilla_gorilla_gorilla_Apenheul_2023_02.jpg), cropped with backgrounds removed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).</sub>

## Developer tools

[**A2-OZOLL tools**](https://github.com/A2-OZOLL/tools) · Two local plugins tested in Codex and Claude Code.

- [**First Five**](https://github.com/A2-OZOLL/tools/blob/main/codex/roblox-first-five/skills/roblox-first-five/SKILL.md) compares Roblox retention in the first five minutes with the wait for the action shown in the thumbnail.
- [**Find My Edit**](https://github.com/A2-OZOLL/tools/blob/main/codex/find-my-edit/skills/find-my-edit/README.md) finds a missing change across Git worktrees and checks for conflicts with staged and unstaged edits.

[**Pickcut**](https://github.com/RamiNoodle733/pickcut) turns a screen recording into a vertical clip. FFmpeg keeps the gameplay visible while a synchronized close-up reveals the score. [Watch the ten-second example](https://github.com/RamiNoodle733/pickcut/blob/main/example/demo.gif)

## Open source

| Project | Merged change | Pull request |
| --- | --- | --- |
| <a href="https://github.com/openclaw/openclaw"><img src="./assets/icons/openclaw.jpg" alt="OpenClaw logo" width="28" height="28" align="middle"/></a>&nbsp; **[OpenClaw](https://github.com/openclaw/openclaw)** | Fixed a gateway restart loop after a failed update, kept case-sensitive peer IDs distinct and clarified how to recover from context overflow. | [#18131](https://github.com/openclaw/openclaw/pull/18131) · [#122006](https://github.com/openclaw/openclaw/pull/122006) · [#12973](https://github.com/openclaw/openclaw/pull/12973) |
| <a href="https://github.com/simonw/sqlite-utils"><img src="./assets/icons/sqlite-utils.svg" alt="Database icon" width="28" height="28" align="middle"/></a>&nbsp; **[sqlite-utils](https://github.com/simonw/sqlite-utils)** | Handled empty files and header-only CSVs, and isolated tests from installed plugins. | [#837](https://github.com/simonw/sqlite-utils/pull/837) · [#707](https://github.com/simonw/sqlite-utils/pull/707) · [#719](https://github.com/simonw/sqlite-utils/pull/719) |
| [cli_helpers](https://github.com/dbcli/cli_helpers) | Streamed vertical query results so the first row can print before the last row arrives. | [#138](https://github.com/dbcli/cli_helpers/pull/138) |
| [python-readability](https://github.com/buriy/python-readability) | Added plain-text article extraction that preserves paragraph breaks. | [#203](https://github.com/buriy/python-readability/pull/203) |
| [PyExcelerate](https://github.com/kz26/PyExcelerate) | Preserved carriage returns in spreadsheet cell text and formulas. | [#351](https://github.com/kz26/PyExcelerate/pull/351) |
| [rankmill](https://github.com/Wareeday/rankmill) | Explained why a resumed tuning run can finish without running any new trials. | [#132](https://github.com/Wareeday/rankmill/pull/132) |

<details>
<summary>More merged contributions</summary>

| Project | Change | Pull request |
| --- | --- | --- |
| <a href="https://github.com/simonw/datasette"><img src="./assets/icons/datasette.png" alt="Datasette icon" width="28" height="28" align="middle"/></a>&nbsp; **[Datasette](https://github.com/simonw/datasette)** | Numeric filter parameter coercion | [#2876](https://github.com/simonw/datasette/pull/2876) |
| <a href="https://github.com/vega/altair"><img src="./assets/icons/altair.png" alt="Vega logo" width="28" height="28" align="middle"/></a>&nbsp; **[Altair](https://github.com/vega/altair)** | Readable Unicode JSON export with an explicit ensure_ascii option, tests, and documentation | [#3952](https://github.com/vega/altair/pull/3952) |
| <a href="https://github.com/meltano/meltano"><img src="./assets/icons/meltano.png" alt="Meltano logo" width="28" height="28" align="middle"/></a>&nbsp; **[Meltano](https://github.com/meltano/meltano)** | Drop unset .env values and correct documentation | [#9825](https://github.com/meltano/meltano/pull/9825) · [#9833](https://github.com/meltano/meltano/pull/9833) · [#9827](https://github.com/meltano/meltano/pull/9827) |
| <a href="https://github.com/pandas-dev/pandas"><img src="./assets/icons/pandas.png" alt="pandas logo" width="28" height="28" align="middle"/></a>&nbsp; **[pandas](https://github.com/pandas-dev/pandas)** | Remove an unused shared aggregate documentation template | [#64052](https://github.com/pandas-dev/pandas/pull/64052) |
| <a href="https://github.com/jupyterlab/jupyterlab"><img src="./assets/icons/jupyter.png" alt="Jupyter logo" width="28" height="28" align="middle"/></a>&nbsp; **[JupyterLab](https://github.com/jupyterlab/jupyterlab)** | Naming consistency in documentation | [#18450](https://github.com/jupyterlab/jupyterlab/pull/18450) |
| <a href="https://github.com/jupyter/notebook"><img src="./assets/icons/jupyter.png" alt="Jupyter logo" width="28" height="28" align="middle"/></a>&nbsp; **[Jupyter Notebook](https://github.com/jupyter/notebook)** | Repair troubleshooting and migration documentation links | [#7824](https://github.com/jupyter/notebook/pull/7824) |
| <a href="https://github.com/TrystanScottLambert/pyFoF"><img src="./assets/icons/pyfof.svg" alt="Astronomy icon" width="28" height="28" align="middle"/></a>&nbsp; **[pyFoF](https://github.com/TrystanScottLambert/pyFoF)** | Astronomical input validation, integration, and tests | [#80](https://github.com/TrystanScottLambert/pyFoF/pull/80) |
| <a href="https://github.com/lingdojo/kana-dojo"><img src="./assets/icons/kana-dojo.png" alt="Kana Dojo organization logo" width="28" height="28" align="middle"/></a>&nbsp; **[Kana Dojo](https://github.com/lingdojo/kana-dojo)** | Educational content contribution | [#3236](https://github.com/lingdojo/kana-dojo/pull/3236) |

</details>

[Browse upstream merges](https://github.com/search?q=is%3Apr+author%3ARamiNoodle733+is%3Amerged+-user%3ARamiNoodle733+-org%3AA2-OZOLL&type=pullrequests) · [All merged pull requests](https://github.com/pulls?q=is%3Apr+author%3ARamiNoodle733+is%3Amerged) · <sub>Includes work developed with AI assistance.</sub>

## Experience

- **Retail Brand Representative · Mosaic / Acosta** · Jul 2026–present<br/>
  Explain Trend Micro cybersecurity products to customers and retail staff.
- **AI Evaluation Specialist · Outlier AI** · Nov 2024–Mar 2026<br/>
  Completed 400+ technical AI evaluations over 325 hours. Reviewed generated Python and JavaScript, documented defects and proposed corrections.
- **Coding Instructor · Coder Kids** · Aug 2024–Jan 2025<br/>
  Taught Scratch and Python and helped students debug code and resolve setup issues.

## Other projects

<table>
<tr>
<td width="68%" valign="top">
<h3><img src="./assets/cardio-vision-logo.png" alt="Cardio Vision logo" width="40" height="40" align="middle"/> &nbsp; Cardio Vision</h3>
<p><b>Boston Scientific-sponsored UH capstone</b><br/><sub>Six-person team · January–May 2025</sub></p>
<p>Built bulk ECG uploads, database operations and responsive plots for a waveform and electrical-axis viewer. Added automated tests and led the final sponsor presentation.</p>
<p><sub><b>Python · Flask · SQLAlchemy · MySQL · JavaScript · Matplotlib · Plotly · pytest · Vitest</b></sub></p>
<a href="https://www.youtube.com/watch?v=EwiMXSH537k">Recorded presentation</a> · <a href="https://devpost.com/software/cardio-vision-15zp0l">Project details</a>
</td>
<td width="32%" align="center" valign="middle">
<a href="https://www.youtube.com/watch?v=EwiMXSH537k"><img src="./assets/screenshots/cardio-vision-ecg.png" alt="Cardio Vision ECG waveform plots from the original capstone" width="250"/></a>
</td>
</tr>
<tr>
<td width="68%" valign="top">
<h3><img src="./assets/cougar-degree-logo.png" alt="Cougar Degree logo" width="40" height="40" align="middle"/> &nbsp; Cougar Degree</h3>
<p><b>CodeRED Astra winner</b><br/><sub>[MLH] Best Use of DigitalOcean Gradient AI</sub></p>
<p>Created an AI-assisted UH degree planner with Mahmoud Badi and Michael Monroe, from the Gemini prototype to the winning Gradient AI version.</p>
<p><sub><b>JavaScript · HTML/CSS · Node.js · Express · DigitalOcean Gradient AI</b></sub></p>
<a href="https://github.com/mvmonr0e/cougardegree/tree/hackathon-winning-version">Winning-version source</a> · <a href="https://devpost.com/software/cougar-degree">Award and project</a>
</td>
<td width="32%" align="center" valign="middle">
<a href="https://github.com/mvmonr0e/cougardegree/tree/hackathon-winning-version"><img src="./assets/screenshots/cougar-degree-planner.jpg" alt="Cougar Degree’s University of Houston degree planner home screen" width="250"/></a>
</td>
</tr>
</table>

<img src="./assets/projects/loadline-logo.png" alt="" width="28" height="28" align="left"/>

**[Loadline](https://github.com/RamiNoodle733/loadline)** · Texas grid demand forecasts with XGBoost. A LangGraph workflow checked 900 numerical claims across 29 replayed briefs written by Claude. [Backtest](https://github.com/RamiNoodle733/loadline/blob/main/results/scorecard.md) · [Brief evaluation](https://github.com/RamiNoodle733/loadline/blob/main/results/brief_eval.md) · [Forecast dashboard](https://raminoodle733.github.io/loadline/) · [Forecast archive](https://github.com/RamiNoodle733/loadline/blob/main/track_record/README.md)

<details>
<summary>Perfume Pal · Cloud Run Hackathon prototype</summary>

<img src="./assets/icons/perfume-pal.png" alt="" width="28" height="28" align="left"/>

A Scent Planner and Formula Architect turn fragrance preferences into recipe concepts. Contributions included the concept, interface, agent prompts and backend integration using FastAPI, Google ADK, Gemini and Cloud Run.

[Source and setup](https://github.com/RamiNoodle733/Perfume-Pal) · [Recorded demo](https://www.youtube.com/watch?v=oRqwuaTzXdw)

</details>

## Education and training

- **University of Houston** · B.S. Computer Science, Cum Laude · May 2025<br/>
  Dean’s List, Spring 2024, Fall 2024 and Spring 2025.
- **CompTIA A+ ce** · June 2026
- **Per Scholas IT Support Training** · June 2026 · Hardware, operating systems, networking and support workflows.

<details>
<summary>Technical skills</summary>

- **Languages** · Python · JavaScript · TypeScript · SQL · HTML/CSS
- **Applied AI and ML** · LangGraph · Claude tool use · retrieval-augmented generation · XGBoost · MLflow · Google ADK · model and agent evaluation
- **Web and data** · Node.js · Express · React · Next.js · Flask · FastAPI · MongoDB · PostgreSQL · MySQL
- **Delivery and verification** · Git · GitHub Actions · Docker · Linux · Vercel · Google Cloud Run · pytest · Vitest · Playwright
- **IT support training** · Windows · Ubuntu · PC hardware · Networking · Active Directory labs · Microsoft 365 · ServiceNow

</details>

<details>
<summary>Project screenshots and GitHub activity</summary>

Animal Battle Stats v4.25.0 · [Home](./assets/screenshots/animal-battle-stats-home-4.25.jpg) · [Database](./assets/screenshots/animal-battle-stats-database-4.25.jpg) · [Orca profile](./assets/screenshots/animal-battle-stats-orca-4.25.jpg)<br/>
Loadline · [Forecast view](https://raminoodle733.github.io/loadline/#forecast) · [Dashboard screenshot](./assets/projects/loadline-dashboard.jpg)

[![Rami Abdelrazzaq’s GitHub contribution calendar](./assets/activity-graph.svg)](https://github.com/RamiNoodle733?tab=overview)

[Refresh workflow](https://github.com/RamiNoodle733/RamiNoodle733/actions/workflows/profile-activity.yml) · [How the graph is generated](./scripts/update_activity_graph.py)

</details>
