# Citation Profile Catalog

This catalog lists the current family-level baselines available under `references/journals/`.

Coverage snapshot:

- 7 family profiles
- 19 journal-specific override profiles
- 1 custom fallback profile

## Family Profiles

- `ieee/`: IEEE-style numeric engineering baseline
- `apa/`: APA 7 author-date baseline
- `chicago/`: Chicago family baseline; decide Notes and Bibliography or Author-Date before editing
- `elsevier/`: Elsevier journal-family baseline; citation mode may be numeric or author-year depending on the journal
- `mla/`: MLA 9 literature and language baseline
- `gb-t-7714-2015/`: GB/T 7714-2015 baseline for Chinese academic writing
- `custom-journal/`: fallback when an exact journal guide overrides the generic families

## Journal-Specific Overrides

### IEEE Family

- `ieee/ieee-access/`: IEEE Access
- `ieee/ieee-control-systems-letters/`: IEEE Control Systems Letters
- `ieee/ieee-ral/`: IEEE Robotics and Automation Letters
- `ieee/ieee-sensors-journal/`: IEEE Sensors Journal
- `ieee/ieee-tits/`: IEEE Transactions on Intelligent Transportation Systems
- `ieee/ieee-tro/`: IEEE Transactions on Robotics
- `ieee/ieee-tnnls/`: IEEE Transactions on Neural Networks and Learning Systems
- `ieee/ieee-transactions-on-control-systems-technology/`: IEEE Transactions on Control Systems Technology
- `ieee/ieee-transactions-on-industrial-informatics/`: IEEE Transactions on Industrial Informatics
- `ieee/ieee-transactions-on-instrumentation-and-measurement/`: IEEE Transactions on Instrumentation and Measurement
- `ieee/ieee-transactions-on-pattern-analysis-and-machine-intelligence/`: IEEE Transactions on Pattern Analysis and Machine Intelligence

### Elsevier Family

- `elsevier/automatica/`: Automatica
- `elsevier/control-engineering-practice/`: Control Engineering Practice
- `elsevier/engineering-applications-of-artificial-intelligence/`: Engineering Applications of Artificial Intelligence
- `elsevier/expert-systems-with-applications/`: Expert Systems with Applications
- `elsevier/information-sciences/`: Information Sciences
- `elsevier/neurocomputing/`: Neurocomputing
- `elsevier/pattern-recognition/`: Pattern Recognition
- `elsevier/robotics-and-autonomous-systems/`: Robotics and Autonomous Systems

## Expansion Rule

- Keep family baselines at `references/journals/<family>/profile.md`
- Add an exact venue override at `references/journals/<family>/<journal>/profile.md` when a journal repeatedly needs different citation behavior
- Keep folder names lowercase and hyphenated
- Prefer exact author-guide rules over generic family assumptions
