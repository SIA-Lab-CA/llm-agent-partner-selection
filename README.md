# How Personality and Working-Style Descriptions Shape an LLM Agent's Choice of Partner

Data, materials and analysis code for the paper of the same title (AAAI-27 Workshop on Social Simulation with LLMs).

A host agent chooses one collaborator from six candidate descriptions. All candidates are described as built on the same model, with the same capability and tools. Study 1 gives the host one of five high-trait Big Five personalities (225 trials). Study 2 uses a neutral host and varies the candidate descriptions and the task wording (7 conditions, 1,050 trials). Both studies ran in Concordia with Claude Haiku 4.5 (`claude-haiku-4-5-20251001`).

## Contents

```
materials/
  study1_cards_tasks_instruments.py   Candidate cards (Concordia character descriptions), host profiles, 15 tasks, BFI-10 and scenario items
  study2_cards_and_tasks.json         Study 2 card sets (ORIG, V1, V2, LABEL) and task wordings (ORIG, NEW)
  example_host_prompts.md             One full selection prompt per card set and task wording
concordia/                            Concordia configuration (see concordia/README.md)
data/study1/
  selection_trials.jsonl              225 trials: host, task, alias mapping, card order, choice, stated reason
  reasons_coded.csv                   Six labels per stated reason (rules in analysis/code_reasons.py; no human audit)
  manipulation_check/                 BFI-10 self-reports (30), scenario texts (36), blind ratings (36)
  card_ratings/                       Card ratings by two judges (original cards; two reworded rounds not used for selection)
data/study2/
  host_choices.jsonl                  1,050 trials across conditions A-G, with alias mapping, card order, choice and reason
  card_ratings/                       Ratings of the V1, V2 and LABEL card sets by two judges (120 each)
  statistics.json                     Study 2 test results reported in the paper
analysis/
  reanalysis.py                       Study 1 host-by-choice table, Monte Carlo chi-square, task-stratified self-match permutation, per-prompt counts
  perm_host.py                        Per-host task-stratified permutation (seed 20261221)
  code_reasons.py                     Rule-based coding of the Study 1 stated reasons
```

## Study 2 conditions

| Condition | Cards | Tasks |
|---|---|---|
| A | ORIG | ORIG |
| B | ORIG | NEW |
| C | V1 | ORIG |
| D | V1 | NEW |
| E | V2 | NEW |
| F | LABEL | NEW |
| G | V2 | ORIG |

Each condition has 15 tasks x 10 repetitions. The same task and repetition use the same aliases and card order in every condition.

## Reproducing the Study 1 analyses

```bash
pip install -r requirements.txt
python analysis/reanalysis.py            # chi-square, Monte Carlo tests, permutation, per-prompt counts
python analysis/perm_host.py             # per-host permutation
python analysis/code_reasons.py data/study1/selection_trials.jsonl data/study1/reasons_coded.csv
```

## Data fields (selection trials)

- `host`: host profile (Study 1) or absent (Study 2, neutral host)
- `cat`, `inst`, `rep`: task category, task index (0-2) and repetition
- `mapping`: alias to profile (`O+`, `C+`, `E+`, `A+`, `N+`, `BAL`)
- `order`: aliases in the order shown
- `choice_persona`, `position`: chosen profile and its 1-based listing position
- `reason`: the host's one-sentence stated reason

## Licence

Code: MIT. Data and materials: CC BY 4.0. See `LICENSE`.

## Citation

Please cite the paper. Citation details will be added after the workshop.
