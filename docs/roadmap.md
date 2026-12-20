# Roadmap

## Coverage limits

The verified target is Sonarr 4.0.20.3014 on Linux amd64. Other versions require a new schema and behavior check. The fixture bypasses public metadata services. Manual import exercises an explicit selection. Automatic download and matching remain outside this test.

## Evaluate a future pin

Review the upstream schema and update the runtime expectation together with the image digest in a separate checkout. Run `python harness.py test` against fresh volumes and inspect the [test results](testing.md) before proposing the change.
