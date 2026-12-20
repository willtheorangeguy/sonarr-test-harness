# Testing

## Baseline

```sh
python harness.py test
```

The runner checks valid and invalid credentials, compares two seed manifests, requires the effect to be absent before starting the extension and then checks the positive result. The second episode becomes unmonitored. The first stays monitored with its original file ID.

## Connect events

Connect Test delivers eventType and instanceName plus series, episodes and applicationUrl.
Run `make test CONNECT_IMPORT=1` for a real ManualImport from /data/staging.
The short clip can be classified as a sample during automatic evaluation, so this
uses explicit manual selection. The receiver checks one Download event during the command
and verifies series and episodes. Other fields include episodeFile, isUpgrade, release and customFormatInfo.

## Diagnostics

Read `artifacts/<project>/result.json` for runtime, image and fixture data. The current source also writes `junit.xml`. Filtered container logs appear in `docker.log`. Review them before posting publicly.
