# Kaeso 0.11.2 to 0.11.7 over ten rounds on one droplet

0.11.5 and 0.11.6 each had the median first byte at 5,000 streams flagged against the release before, from three runs a release. This test measures that number again, with every release from 0.11.2 to 0.11.7 on one machine.

- One c-4 droplet in nyc1 with the published gateway images, driven by the `kaeso-bench` of 0.11.5's tag. Each run has fresh databases and only the baseline and the streams.
- Ten rounds. Each round runs all six releases once, in its own shuffled order.
- The first byte at 5,000 streams was named as the number that decides before the first run. The others go with it.
- All 60 runs passed every check.

Each cell is the mean of ten runs. Below it is the mean change from the release before, paired by round, with its 95 % interval.

| | 0.11.2 | 0.11.3 | 0.11.4 | 0.11.5 | 0.11.6 | 0.11.7 | 0.11.7 against 0.11.2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| First byte at 5,000 streams, median | 13.4 ms | 15.5 ms<br>+16.1 % (−4.2 to +36.4) | 12.3 ms<br>−20.8 % (−42.3 to +0.7) | 15.2 ms<br>+23.7 % (−6.1 to +53.5) | 13.6 ms<br>−10.8 % (−37.6 to +16.0) | 11.9 ms<br>−12.2 % (−28.2 to +3.9) | −10.9 % (−36.2 to +14.4) |
| Requests/s | 5181 | 5090<br>−1.8 % (−3.3 to −0.2) | 5161<br>+1.4 % (−2.0 to +4.8) | 5166<br>+0.1 % (−3.5 to +3.7) | 5189<br>+0.5 % (−2.8 to +3.7) | 5219<br>+0.6 % (−1.7 to +2.9) | +0.7 % (−2.0 to +3.5) |
| CPU per request | 447 µs | 450 µs<br>+0.7 % (−0.6 to +2.0) | 448 µs<br>−0.4 % (−2.6 to +1.8) | 446 µs<br>−0.4 % (−2.7 to +1.9) | 444 µs<br>−0.5 % (−1.9 to +1.0) | 442 µs<br>−0.6 % (−1.1 to −0.1) | −1.2 % (−2.9 to +0.6) |
| Overhead p50 | 74 µs | 74 µs<br>±0.0 % (−1.4 to +1.4) | 75 µs<br>+1.1 % (−1.1 to +3.2) | 74 µs<br>−1.1 % (−3.0 to +0.8) | 75 µs<br>+0.7 % (−1.0 to +2.3) | 74 µs<br>−0.8 % (−1.5 to −0.1) | −0.1 % (−1.9 to +1.6) |
| Overhead p99 | 1.80 ms | 1.82 ms<br>+1.1 % (−5.4 to +7.6) | 1.77 ms<br>−2.9 % (−14.8 to +9.0) | 1.75 ms<br>−1.1 % (−10.7 to +8.5) | 1.74 ms<br>−0.3 % (−13.9 to +13.2) | 1.77 ms<br>+1.5 % (−5.3 to +8.3) | −1.8 % (−7.3 to +3.8) |
| Peak memory at 5,000 streams | 481 MiB | 482 MiB<br>+0.2 % (−1.0 to +1.3) | 482 MiB<br>+0.0 % (−0.7 to +0.8) | 485 MiB<br>+0.5 % (−0.3 to +1.3) | 486 MiB<br>+0.2 % (−0.6 to +1.1) | 485 MiB<br>−0.2 % (−1.3 to +0.8) | +0.7 % (−0.6 to +2.0) |

**No release is shown to be slower at the first byte.** Single runs of one release range from 8 to 22 ms, so the intervals are wide: from 0.11.4 to 0.11.5 a real step isn't ruled out either. Against 0.11.2, 0.11.7 isn't shown to be slower either.

Requests per second and CPU per request stay within 2 % from release to release. Of the 36 intervals above, three leave out zero: requests per second in 0.11.3 (lower), and CPU per request and overhead p50 in 0.11.7 (both lower). About two would by chance.

[runs.json](runs.json) holds these numbers for each run, in the order they ran.
