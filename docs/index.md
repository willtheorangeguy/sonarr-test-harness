# Sonarr Test Harness

Unmonitor the missing episode in Sonarr using an isolated Docker project.

## Key features

- Exercise Sonarr 4.0.20.3014 against one season with two episodes and a video for episode one.
- Run your own adapter with the same disposable credentials and fixture manifest.
- Inspect the result after Docker removes the test volumes.

## Quick start

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface. From a [checkout or extracted release](installation.md), run the baseline.

```sh
python harness.py test
```

The second episode becomes unmonitored. The first stays monitored with its original file ID.

## Where to next

- [Follow the first run](getting-started.md) to locate the result.
- [Replace the reference extension](api.md) to test your integration.
- [Investigate a failure](troubleshooting.md) before resetting the project.

## Support

[File an issue](https://github.com/willtheorangeguy/sonarr-test-harness/issues/new) with the runtime version and a redacted error.
