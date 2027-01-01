# Kaeso benchmarks

Every stable [Kaeso](https://github.com/logicplanes/kaeso) release, benchmarked against the stable release before it on a fresh DigitalOcean droplet. Both releases run in turn on the same droplet, three times each, and the droplet is destroyed afterwards. [How the benchmark works](https://docs.kaeso.app/development/benchmark#release-benchmark).

Each folder holds `benchmark.json`, with every number, run and machine detail, and `benchmark.md`. Absolute numbers depend on the host a droplet lands on: compare the two releases within one row.

From 0.10.7 on, both releases are measured as their published gateway images, driven by one kaeso-bench built from the new release's tag. Earlier runs built both releases from their tags. The built-in rules' number is now measured through the gateway, so it can't be compared with earlier runs.

After 0.11.8, new streams are timed while all the others are open instead of while they all open at once, and a regression must also be larger than either release's runs differ among themselves. Compare the streams' time to first byte with no earlier run.

From 0.12.1 on, the streams also run at 2,500, and each report shows how busy the machine was and how much CPU time each stream took. Where the machine was at least 95 % busy with both releases, the time to first byte is shown but not judged: it then says how long work waits for a processor. The regression named for 0.12.0 led to this, because 22 further rounds didn't confirm it. A release that fills the machine alone is still judged, and earlier results stay as they are.

From 0.6.0 to 0.10.2, Kaeso let apps that stopped reading a stream hold the memory its other answers needed, so beside slow clients and under mixed load requests waited or failed, and one release's mixed requests per second jumped between about 50 and 1,300 from run to run: the regressions 0.9.0 shows there are this fault, which 0.8.1 had too, and not a step between the two; 0.10.3 fixed it ([#2007](https://github.com/logicplanes/kaeso/pull/2007)).

Tests of their own over 20 paired rounds, with other load on other machines. Compare their numbers with none in this table, nor with each other's:

- [0.12.2 against 0.10.7 and 0.8.0](paired/0.12.2/README.md)
- [0.11.1 against 0.10.7 and 0.8.0](paired/0.11.1/README.md)
- [0.10.7 against 0.10.6 and 0.8.0](paired/0.10.7/README.md)

Kaeso beside other gateways on BerriAI's [ai-gateway-bench](https://github.com/BerriAI/ai-gateway-bench), all in the same rounds on one machine. These numbers compare with none in the table either:

- [0.12.7 beside LiteLLM, Agentgateway, GoModel, Bifrost and Portkey](gateways/0.12.7/README.md)
- [0.12.2 beside LiteLLM, Agentgateway, GoModel, Bifrost and Portkey](gateways/0.12.2/README.md)

| Version | Against | Requests/s | Overhead p50 | CPU per request | Agent turn overhead p50 | Regressions | Details |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.12.7 | 0.12.6 | 5,916 (+0.2 %) | 71 µs (+1.4 %) | 393 µs (+0.9 %) | 645 µs (+3.0 %) | 0, 1 not judged | [benchmark.md](0.12.7/benchmark.md) |
| 0.12.6 | 0.12.5 | 5,683 (+2.7 %) | 72 µs (−1.4 %) | 396 µs (−3.4 %) | 648 µs (−2.0 %) | 0, 1 not judged | [benchmark.md](0.12.6/benchmark.md) |
| 0.12.5 | 0.12.4 | 6,218 (−0.2 %) | 71 µs (+1.4 %) | 379 µs (+0.3 %) | 602 µs (+0.5 %) | 0, 1 not judged | [benchmark.md](0.12.5/benchmark.md) |
| 0.12.4 | 0.12.3 | 5,261 (−1.4 %) | 77 µs (±0.0 %) | 432 µs (+0.5 %) | 740 µs (+2.1 %) | 0, 1 not judged | [benchmark.md](0.12.4/benchmark.md) |
| 0.12.3 | 0.12.2 | 5,896 (+5.0 %) | 72 µs (−2.7 %) | 394 µs (−6.3 %) | 614 µs (−2.8 %) | 1, 1 not judged | [benchmark.md](0.12.3/benchmark.md) |
| 0.12.2 | 0.12.1 | 5,719 (+2.5 %) | 74 µs (±0.0 %) | 416 µs (−1.7 %) | 634 µs (−0.5 %) | 0, 1 not judged | [benchmark.md](0.12.2/benchmark.md) |
| 0.12.1 | 0.12.0 | 5,392 (+4.5 %) | 78 µs (−1.3 %) | 446 µs (−5.0 %) | 660 µs (−16.3 %) | 0, 1 not judged | [benchmark.md](0.12.1/benchmark.md) |
| 0.12.0 | 0.11.9 | 4,975 (−1.4 %) | 78 µs (±0.0 %) | 469 µs (+0.4 %) | 872 µs (−0.3 %) | 1 | [benchmark.md](0.12.0/benchmark.md) |
| 0.11.9 | 0.11.8 | 5,484 (+4.4 %) | 76 µs (±0.0 %) | 436 µs (−2.9 %) | 799 µs (+2.8 %) | 0 | [benchmark.md](0.11.9/benchmark.md) |
| 0.11.8 | 0.11.7 | 5,686 (−2.1 %) | 71 µs (±0.0 %) | 415 µs (+1.5 %) | 725 µs (+1.8 %) | 1 | [benchmark.md](0.11.8/benchmark.md) |
| 0.11.7 | 0.11.6 | 5,370 (−3.3 %) | 72 µs (±0.0 %) | 428 µs (+1.5 %) | 756 µs (−2.8 %) | 0 | [benchmark.md](0.11.7/benchmark.md) |
| 0.11.6 | 0.11.5 | 4,844 (−0.7 %) | 81 µs (+1.3 %) | 486 µs (+0.3 %) | 861 µs (−1.0 %) | 2 | [benchmark.md](0.11.6/benchmark.md) |
| 0.11.5 | 0.11.4 | 5,140 (+0.6 %) | 75 µs (−1.3 %) | 447 µs (−2.6 %) | 812 µs (−1.2 %) | 1 | [benchmark.md](0.11.5/benchmark.md) |
| 0.11.4 | 0.11.3 | 5,307 (−0.2 %) | 73 µs (+1.4 %) | 437 µs (+0.5 %) | 772 µs (−1.8 %) | 0 | [benchmark.md](0.11.4/benchmark.md) |
| 0.11.3 | 0.11.2 | 5,149 (−5.6 %) | 75 µs (+4.2 %) | 448 µs (+3.3 %) | 856 µs (±0.0 %) | 0 | [benchmark.md](0.11.3/benchmark.md) |
| 0.11.2 | 0.11.1 | 5,352 (−1.7 %) | 74 µs (±0.0 %) | 440 µs (+1.4 %) | 858 µs (+1.7 %) | 0 | [benchmark.md](0.11.2/benchmark.md) |
| 0.11.1 | 0.10.7 | 5,732 (+3.7 %) | 74 µs (+1.4 %) | 416 µs (+1.6 %) | 725 µs (−3.3 %) | 0 | [benchmark.md](0.11.1/benchmark.md) |
| 0.10.7 | 0.10.6 | 5,021 (+25.2 %) | 77 µs (−37.4 %) | 448 µs (−28.2 %) | 846 µs (−30.9 %) | 0 | [benchmark.md](0.10.7/benchmark.md) |
| 0.10.6 | 0.10.5 | 3,747 (+1.8 %) | 141 µs (+0.0 %) | 686 µs (−0.2 %) | 1.37 ms (−0.2 %) | 0 | [benchmark.md](0.10.6/benchmark.md) |
| 0.10.5 | 0.10.4 | 4,632 (−0.6 %) | 124 µs (−3.9 %) | 572 µs (+0.4 %) | 906 µs (−1.7 %) | 1 | [benchmark.md](0.10.5/benchmark.md) |
| 0.10.4 | 0.10.3 | 4,078 (−3.1 %) | 141 µs (+11.0 %) | 640 µs (+4.3 %) | 1.01 ms (+4.4 %) | 2 | [benchmark.md](0.10.4/benchmark.md) |
| 0.10.3 | 0.10.2 | 4,010 (−2.6 %) | 134 µs (+1.5 %) | 650 µs (+0.5 %) | 1.01 ms (−0.1 %) | 0 | [benchmark.md](0.10.3/benchmark.md) |
| 0.10.2 | 0.10.1 | 4,531 (+0.2 %) | 121 µs (+0.8 %) | 578 µs (+1.0 %) | 896 µs (−1.1 %) | 0 | [benchmark.md](0.10.2/benchmark.md) |
| 0.10.1 | 0.10.0 | 3,751 (+0.9 %) | 140 µs (−0.7 %) | 704 µs (−0.1 %) | 1.27 ms (+0.9 %) | 0 | [benchmark.md](0.10.1/benchmark.md) |
| 0.10.0 | 0.9.0 | 3,715 (−0.5 %) | 144 µs (+2.1 %) | 716 µs (+1.1 %) | 1.12 ms (+2.1 %) | 1 | [benchmark.md](0.10.0/benchmark.md) |
| 0.9.0 | 0.8.1 | 4,780 (−3.3 %) | 114 µs (+0.9 %) | 542 µs (−0.4 %) | 925 µs (+5.5 %) | 2 | [benchmark.md](0.9.0/benchmark.md) |
| 0.8.1 | 0.8.0 | 3,907 (−2.5 %) | 130 µs (+4.0 %) | 654 µs (+2.8 %) | 1.05 ms (+1.0 %) | 0 | [benchmark.md](0.8.1/benchmark.md) |
| 0.8.0 | 0.7.9 | 3,907 (−3.3 %) | 131 µs (+4.0 %) | 651 µs (+4.0 %) | 1.09 ms (+21.0 %) | 4 | [benchmark.md](0.8.0/benchmark.md) |
| 0.7.9 | 0.7.8 | 4,034 (−2.8 %) | 129 µs (+3.2 %) | 634 µs (+2.4 %) | 897 µs (−1.8 %) | 0 | [benchmark.md](0.7.9/benchmark.md) |
| 0.7.8 | 0.7.7 | 3,985 (+4.8 %) | 129 µs (−14.6 %) | 636 µs (−8.9 %) | 931 µs (−9.5 %) | 0 | [benchmark.md](0.7.8/benchmark.md) |
| 0.7.7 | 0.7.6 | 3,604 (−4.2 %) | 153 µs (−3.2 %) | 714 µs (−0.3 %) | 970 µs (−1.4 %) | 0 | [benchmark.md](0.7.7/benchmark.md) |
| 0.7.6 | 0.7.5 | 3,548 (−6.1 %) | 162 µs (+3.5 %) | 730 µs (+2.5 %) | 1.03 ms (+2.3 %) | 1 | [benchmark.md](0.7.6/benchmark.md) |
| 0.7.5 | 0.7.4 | 3,606 (−9.7 %) | 165 µs (+18.7 %) | 748 µs (+14.7 %) | 1.01 ms (+7.1 %) | 12 | [benchmark.md](0.7.5/benchmark.md) |
| 0.7.4 | 0.7.3 | 3,934 (+0.4 %) | 144 µs (+3.6 %) | 674 µs (+2.4 %) | 998 µs (+3.0 %) | 1 | [benchmark.md](0.7.4/benchmark.md) |
| 0.7.3 | 0.7.2 | 4,675 (−2.6 %) | 129 µs (+10.3 %) | 581 µs (+3.3 %) | 800 µs (+3.2 %) | 3 | [benchmark.md](0.7.3/benchmark.md) |
| 0.7.2 | 0.7.1 | 4,661 (−0.4 %) | 122 µs (−3.6 %) | 577 µs (−0.3 %) | 839 µs (+4.9 %) | 2 | [benchmark.md](0.7.2/benchmark.md) |
| 0.7.1 | 0.7.0 | 4,473 (−4.6 %) | 135 µs (+16.4 %) | 607 µs (+5.4 %) | 850 µs (+6.4 %) | 10 | [benchmark.md](0.7.1/benchmark.md) |
| 0.7.0 | 0.6.0 | 4,748 (+8.8 %) | 115 µs (+18.6 %) | 569 µs (−5.1 %) | 769 µs (−10.0 %) | 10 | [benchmark.md](0.7.0/benchmark.md) |
| 0.6.0 | 0.5.6 | 3,661 (−10.7 %) | 110 µs (+20.9 %) | 694 µs (n/a) | 981 µs (n/a) | 15 | [benchmark.md](0.6.0/benchmark.md) |
| 0.5.6 | 0.5.5 | 4,093 (+6.3 %) | 93 µs (−1.1 %) | n/a | n/a | 2 | [benchmark.md](0.5.6/benchmark.md) |
| 0.5.5 | 0.5.4 | 3,845 (−0.6 %) | 93 µs (±0.0 %) | n/a | n/a | 0 | [benchmark.md](0.5.5/benchmark.md) |
| 0.5.4 | 0.5.3 | 3,902 (+0.1 %) | 93 µs (−1.1 %) | n/a | n/a | 1 | [benchmark.md](0.5.4/benchmark.md) |
| 0.5.3 | 0.5.2 | 4,300 (+0.4 %) | 87 µs (±0.0 %) | n/a | n/a | 0 | [benchmark.md](0.5.3/benchmark.md) |
| 0.5.2 | 0.5.1 | 4,325 (−0.1 %) | 88 µs (+1.1 %) | n/a | n/a | 0 | [benchmark.md](0.5.2/benchmark.md) |
| 0.5.1 | 0.5.0 | 4,319 (+3.1 %) | 86 µs (−1.1 %) | n/a | n/a | 0 | [benchmark.md](0.5.1/benchmark.md) |
| 0.5.0 | 0.4.8 | 4,587 (−0.3 %) | 85 µs (+3.7 %) | n/a | n/a | 0 | [benchmark.md](0.5.0/benchmark.md) |
| 0.4.8 | 0.4.7 | 4,521 (−0.5 %) | 82 µs (±0.0 %) | n/a | n/a | 0 | [benchmark.md](0.4.8/benchmark.md) |
| 0.4.7 | 0.4.6 | 4,606 (+0.2 %) | 82 µs (+0.6 %) | n/a | n/a | 2 | [benchmark.md](0.4.7/benchmark.md) |
| 0.4.6 | 0.4.5 | 3,713 (−0.6 %) | 93 µs (−5.1 %) | n/a | n/a | 1 | [benchmark.md](0.4.6/benchmark.md) |
| 0.4.5 | 0.4.4 | 3,693 (+3.7 %) | 96 µs (−2.5 %) | n/a | n/a | 2 | [benchmark.md](0.4.5/benchmark.md) |
| 0.4.4 | 0.4.3 | 3,582 (−1.5 %) | 97 µs (−1.0 %) | n/a | n/a | 0 | [benchmark.md](0.4.4/benchmark.md) |
| 0.4.3 | 0.4.2 | 3,717 (+1.9 %) | 98 µs (+1.0 %) | n/a | n/a | 3 | [benchmark.md](0.4.3/benchmark.md) |
