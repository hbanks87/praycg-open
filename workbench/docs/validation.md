# PRAYCG Workbench - Public - Alpha 11.18.2

## Release file

The published archive is [`PRAYCG_Workbench_Public_Alpha_11_18_2.zip`](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/PRAYCG_Workbench_Public_Alpha_11_18_2.zip). Its SHA-256 is `28871bc29784ba876753d2f23156c7ebce0d4522eda2c5de601bd34ff1f6c410`. During publication review, two older documents received a project link in place of a personal contact address and two packaging validators lost the corresponding email exception. The test logic for recording, timing, models and analysis is unchanged. The release copy passed renewed archive, signature, installer and launcher checks.

## What was tested

Both editions use the same compact joint recorder and qualification code. LabRecorderCLI 1.19.0 was the actual Windows program. Local synthetic publishers supplied simulated board data and cue times. No cap, participant, boards, serial links or physical light sensors were used. The display and operator confirmations were simulated for this software test.

The Public build checked the 45-second recording made with the development build. The development build checked the six-minute recording made with the Public build. Each saved XDF was reopened without clock synchronization or timestamp smoothing for the source comparison. Seven continuous streams were also checked against their simulated sample grids to a tolerance of one microsecond. The eighth stream carried irregular events. The optical comparison used synchronized clocks with timestamp smoothing disabled.

| Evidence | 45-second check | 360-second plan |
| --- | ---: | ---: |
| Expected streams recorded | 8 of 8 | 8 of 8 |
| Common interval after edge trimming | 45.056 s | 360.096 s |
| Cerelog frames checked against decoded channels | 45,057 | 360,097 |
| Cyton rows checked | 5,632 | 45,012 |
| Cyton light equals saved D12/A6 | Yes | Yes |

The software paired 22 of 22 simulated codes, using 11 to fit the clock mapping and 11 to test it. Across 44 held-out edges, the 95th-percentile absolute midpoint difference was 3.592 ms. The largest difference with sample brackets was 8.094 ms across all nine threshold combinations. These values reflect simulated signals. They do not estimate physical synchronization, absolute screen latency or the performance of a longer run. The second software check matched the timing report. Both builds share the analysis code.

The first long rehearsal was rejected after a test label changed the frozen plan. The harness now marks the run separately. A fresh run passed the unchanged identity check. No failed acquisition was promoted. The software result is `SYNTHETIC_WORKFLOW_PASSED`. A new physical off-body check is required for equipment evidence.

## Other checks

- The recorder baseline supplied with setup covers 12 synthetic GUI and command-line trials, including a two-millisecond interval, duplicates, gaps, irregular markers, mixed rates and both shutdown orders. The retained records report zero sample or timestamp mismatches.
- Setup was tested with an empty destination, a verified upstream archive, reuse of an existing installation and refusal to overwrite a damaged copy. Setup requires the official recorder ZIP or a working download when a verified installation is absent.
- The targeted suites recorded 370 passes and one skip for a Windows symbolic-link test. The broader suites recorded 885 passes and three skips after retries. The suites overlap. Counts describe test executions. One interface timer test missed its target under simultaneous load. The unchanged evidence suite passed 62 of 62 on its own. Performance under heavy load remains a limitation.
- Both native panels changed from the 45-second action to a new six-minute plan, with recording confirmations left clear. The test supplied an empty port list and never requested physical acquisition.
- Publication checks repeated the 370 focused passes and one Windows skip. An additional historical title assertion imported the 11.10.0 launcher and compared it with the current release identity. It failed that cross-version comparison. An external copy targeting the actual 11.18.2 launcher passed all 88 public-edition and update checks. The original historical fixture remains version-specific.
- Astra 6.3 selection, saving, exact request identity and unavailable-model handling were checked with simulated responses. No provider request or billing occurred.
- The functional pilot and the standalone local writer have separate recorder requirements. No on-body timing or physiological test was performed.

[Machine-readable checks](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/RELEASE_VALIDATION.json) · [Bench procedure](cerelog-bench.md#run-a-fresh-off-body-check)
