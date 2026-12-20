# Quick start

From the extracted [release](https://github.com/willtheorangeguy/sonarr-test-harness/releases/tag/v1.0.0), use the following command. Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface.

```sh
python harness.py test
```

Exit code zero means the assertions passed. The second episode becomes unmonitored. The first stays monitored with its original file ID. [Read the report](testing.md) for the assigned identifiers.
