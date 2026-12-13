# Workforce Training Assurance

**Decision lab:** [Training slot planner](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/workforce-training-assurance/planner.html) · [Methods and findings](ACTION-PLAYBOOK.md). With ten provisional seats per team, 13 expired or missing requirements still wait.

[**Open the interactive case study**](https://ndautukwabala-lab.github.io/africa-infrastructure-intelligence/projects/workforce-training-assurance/)

**Question:** Which people or teams have required training gaps that a report based only on existing records would miss?

The fictional dataset has **120 people** and **240 required person-skill pairs**. The assessment finds **18 missing records**, **25 expired requirements**, **2 unknown expiries** and **38 valid requirements due within 30 days**. **81.3%** of requirements have valid evidence, but full coverage is calculated separately at the person level.

### Model and validation

1. Join the fictional employees’ current roles to their requirements. The unit of analysis is one employee × required skill.
2. Among records issued on or before **30 November 2026**, rank evidence by issue date and ID. Keep the latest evidence, then left join it to the requirement list so missing evidence remains visible.
3. An expiry before the review date is expired; an expiry on the review date or within the following 30 days is due soon but remains valid. A blank expiry is unknown, not non-expiring.
4. The reproducible test fixture checks that DEMO-001’s newer First Aid renewal takes precedence over older expired evidence, a future record is ignored, and the absent Equipment Safety record remains in the denominator. It also verifies the 240 unique person-skill pairs and referential integrity.

The model assumes one current role per person, latest issued evidence is authoritative, and known expiry is required. It does not encode any real employer policy. All data is synthetic.

### Reproduce

Run `python3 build.py` from this directory. It creates the fictional rows, executes [the SQLite model](model.sql), checks the assertions and exports [assessment.csv](assessment.csv) plus dashboard data. Open `index.html` in a browser. Python standard library only.

