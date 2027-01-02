# Contributing to The Meaning and Empathy Project

We welcome corrections, negative results and replication attempts. Link the paper version and identify the table, claim, protocol, code revision or data record involved. Describe the expected and observed result. For an alternative explanation, tell us which observation would distinguish it. Keep identifying material and restricted data out of public issues.

For software changes, installation and device connectors, see [SignalBarn contributions](https://github.com/hbanks87/signalbarn/blob/main/CONTRIBUTING.md).

## Research contributions

Start with the [Research Program](research/README.md), [theory index](research/theory/README.md) and [protocols](research/protocols/README.md).

Useful contributions specify a falsifiable question, an operational definition, a competing explanation, a confound control, a prospective study plan or a reproducible reanalysis. Distinguish exploratory and confirmatory work and report missing estimates or negative results honestly.

Theory documents are part of the project's historical record. Propose a new version, correction note or clearly reviewed change; do not silently replace or remove the original. An implementation is not proof of a proposed mechanism.

## Evidence and privacy

Provide the smallest useful reproduction, preferably synthetic. Public issues and pull requests must not contain participant recordings, credentials, private identifiers, unreviewed personal material or stimuli you lack permission to redistribute.

Do not claim that PRAYCG demonstrates consciousness, clinical efficacy, cellular memory, quantum mechanisms or metaphysical conclusions merely because a tool runs or an exploratory output changes.

## Source and attribution

Identify upstream sources, exact versions or commits, applicable notices and material modifications. Preserve original notices. Citation and software availability do not by themselves establish permission or scientific validity.

[Attribution](CITATIONS_AND_ATTRIBUTION.md) · [License](LICENSE.md) · [Code of conduct](CODE_OF_CONDUCT.md)


## Checking a release

Run `python tools/check_docs.py` to check maintained links, navigation, the software citation and catalogs. Run `python research/reproducibility/check_examples.py` for the timing examples. Run `python tools/check_public_releases.py` after publication to compare public release assets, paper versions and hashes with GitHub. The last command needs internet access.

When adding a paper, update the publication catalog, its reading page and the matching materials entry. If an older deposit is intentionally outside the current list, retain the exact file digest and give the reason.
