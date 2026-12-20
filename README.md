<h1 align="center">Sonarr Test Harness</h1>
<h4 align="center">Unmonitor the missing episode in Sonarr using an isolated Docker project.</h4>

[![Issues](https://img.shields.io/github/issues/willtheorangeguy/sonarr-test-harness)](https://github.com/willtheorangeguy/sonarr-test-harness/issues)
[![Pull requests](https://img.shields.io/github/issues-pr/willtheorangeguy/sonarr-test-harness)](https://github.com/willtheorangeguy/sonarr-test-harness/pulls)
[![License](https://img.shields.io/github/license/willtheorangeguy/sonarr-test-harness)](LICENSE.md)
[![Release](https://img.shields.io/github/v/release/willtheorangeguy/sonarr-test-harness)](https://github.com/willtheorangeguy/sonarr-test-harness/releases)
[![test](https://github.com/willtheorangeguy/sonarr-test-harness/actions/workflows/test.yml/badge.svg)](https://github.com/willtheorangeguy/sonarr-test-harness/actions/workflows/test.yml)
[![release](https://github.com/willtheorangeguy/sonarr-test-harness/actions/workflows/release.yml/badge.svg)](https://github.com/willtheorangeguy/sonarr-test-harness/actions/workflows/release.yml)
[![docs](https://github.com/willtheorangeguy/sonarr-test-harness/actions/workflows/docs.yml/badge.svg)](https://github.com/willtheorangeguy/sonarr-test-harness/actions/workflows/docs.yml)
[![docs-lint](https://github.com/willtheorangeguy/sonarr-test-harness/actions/workflows/docs-lint.yml/badge.svg)](https://github.com/willtheorangeguy/sonarr-test-harness/actions/workflows/docs-lint.yml)

[Installation](#installation) · [Usage](#usage) · [Documentation](#documentation) · [Support](#support) · [Contributing](#contributing) · [License](#license)

## Key Features

- Run Sonarr 4.0.20.3014 on Linux amd64.
- Seed a fictional catalog with one season with two episodes and a video for episode one.
- Unmonitor the missing episode in Sonarr.
- Check the effect before and after starting the extension.
- Collect test results and filtered logs in `artifacts/`.

## Installation

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface.

```sh
git clone https://github.com/willtheorangeguy/sonarr-test-harness.git
cd sonarr-test-harness
```

## Usage

```sh
python harness.py test
```

The second episode becomes unmonitored. The first stays monitored with its original file ID.

## Documentation

[Documentation site](https://williamvdg.me/sonarr-test-harness/) · [Installation](docs/installation.md) · [Usage](docs/usage.md) · [Configuration](docs/configuration.md) · [Troubleshooting](docs/troubleshooting.md)

## Support

Open a [GitHub Discussion](https://github.com/willtheorangeguy/sonarr-test-harness/discussions/new) or file an [issue](https://github.com/willtheorangeguy/sonarr-test-harness/issues/new/choose).

## Contributing
Contributions welcome. See the org-wide [Contributing Guide](https://github.com/willtheorangeguy/.github/blob/main/CONTRIBUTING.md) and [Code of Conduct](https://github.com/willtheorangeguy/.github/blob/main/CODE_OF_CONDUCT.md).

## License
MIT — see [`LICENSE.md`](LICENSE.md).
