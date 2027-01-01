# Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog] and this project adheres to [Semantic Versioning].

<!--
GitHub MD Syntax:
https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax

Highlighting:
https://docs.github.com/assets/cb-41128/mw-1440/images/help/writing/alerts-rendered.webp

> [!NOTE]
>
> Highlights information that users should take into account, even when skimming.

> [!TIP]
>
> Optional information to help a user be more successful.

> [!IMPORTANT]
>
> Crucial information necessary for users to succeed.

> [!WARNING]
>
> Urgent info that needs immediate user attention to avoid problems.

> [!CAUTION]
>
> Advised about risks or negative outcomes of certain actions.
-->

## [In Development] - Unreleased

<!--
Section Order:

### Added
### Fixed
### Changed
### Deprecated
### Removed
### Security
### Miscellaneous
-->

<!-- Your changes go here -->

### Changed

- Use AA template tag for Django SRI compatibility

## [2.2.0] - 2026-12-07

### Changed

- Translations updated

### Removed

- Support for Python 3.11

## [2.1.3] - 2026-10-06

### Changed

- Translations updated

## [2.1.2] - 2026-09-08

### Changed

- Properly use Bootstraps gutter system
- Update to modernized Masonry library

## [2.1.1] - 2026-08-03

### Changed

- Translations updated

## [2.1.0] - 2026-07-09

> [!IMPORTANT]
>
> **This version needs Alliance Auth v5.2.0 or newer!**
>
> Please make sure to update your Alliance Auth instance **before** you install this
> version; otherwise, an update to Alliance Auth will be pulled in unsupervised.

### Changed

- Migrated to Alliance Auth proxy models for `Permission`, `User` and `Group`

## [2.0.1] - 2026-07-06

### Added

- Support for Python 3.14

### Changed

- Translations updated

## [2.0.0] - 2026-06-07

> [!IMPORTANT]
>
> **This version needs Alliance Auth v5!**
>
> Please make sure to update your Alliance Auth instance **before** you install this
> version, otherwise an update to Alliance Auth will be pulled in unsupervised.

### Removed

- Support for Alliance Auth v4

## [1.1.3] - 2026-05-05

### Changed

- Translations updated

### Miscellaneous

- Ready for Alliance Auth v5

## [1.1.2] - 2026-02-03

### Changed

- Translations updated

## [1.1.1] - 2026-01-05

### Changed

- Translations updated

## [1.1.0] - 2025-12-02

### Changed

- Translations updated

### Removed

- `allianceauth-app-utils` as dependency

## [1.0.1] - 2025-11-04

### Fixed

- Double translated string
- Django `makemessages` doesn't seem to recognize f-strings anymore

### Changed

- Template tag improved
- Translations updated

## [1.0.0] - 2025-09-21

### Changed

- Use the SVG version of the Mumble logo provided by the Alliance Auth framework
- Minimum requirements
  - Alliance Auth >= 4.10.0

## [0.0.12] - 2025-09-02

### Changed

- Translations updated

## [0.0.11] - 2025-08-05

### Changed

- Translations updated

## [0.0.10] - 2025-07-08

### Changed

- Translations updated

## [0.0.9] - 2025-06-03

### Added

- Install instructions for Docker installations

### Change

- Use `django-sri` for Subresource Integrity (SRI) checks on static files
- Early return for access checks (Improves performance and readability)

## [0.0.8] - 2025-05-05

### Changed

- Translations updated

## [0.0.7] - 2025-04-09

### Changed

- Translations updated

## [0.0.6] - 2025-02-14

### Added

- Scroll to view behavior for the link highlight, if the highlighted section is not in the viewport

## [0.0.5] - 2025-02-14

### Added

- Option to disable link verification (Suggested by @pvyParts)

## [0.0.4] - 2025-02-13

### Changed

- Include section highlight in the link properly, instead of just being an option

## [0.0.3] - 2025-02-13

### Added

- Section highlight via link (Thanks @pvyParts for the idea!)

## [0.0.2] - 2025-02-13

### Changed

- Migrations consolidated

## [0.0.1] - 2025-02-13

### First official release.

<!-- Links to be updated upon release -->

[0.0.1]: https://github.com/ppfeufer/aa-mumble-quick-connect/commits/v0.0.1 "v0.0.1"
[0.0.10]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.9...v0.0.10 "v0.0.10"
[0.0.11]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.10...v0.0.11 "v0.0.11"
[0.0.12]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.11...v0.0.12 "v0.0.12"
[0.0.2]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.1...v0.0.2 "v0.0.2"
[0.0.3]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.2...v0.0.3 "v0.0.3"
[0.0.4]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.3...v0.0.4 "v0.0.4"
[0.0.5]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.4...v0.0.5 "v0.0.5"
[0.0.6]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.5...v0.0.6 "v0.0.6"
[0.0.7]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.6...v0.0.7 "v0.0.7"
[0.0.8]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.7...v0.0.8 "v0.0.8"
[0.0.9]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.8...v0.0.9 "v0.0.9"
[1.0.0]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v0.0.12...v1.0.0 "v1.0.0"
[1.0.1]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v1.0.0...v1.0.1 "v1.0.1"
[1.1.0]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v1.0.1...v1.1.0 "v1.1.0"
[1.1.1]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v1.1.0...v1.1.1 "v1.1.1"
[1.1.2]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v1.1.1...v1.1.2 "v1.1.2"
[1.1.3]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v1.1.2...v1.1.3 "v1.1.3"
[2.0.0]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v1.1.3...v2.0.0 "v2.0.0"
[2.0.1]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v2.0.0...v2.0.1 "v2.0.1"
[2.1.0]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v2.0.1...v2.1.0 "v2.1.0"
[2.1.1]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v2.1.0...v2.1.1 "v2.1.1"
[2.1.2]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v2.1.1...v2.1.2 "v2.1.2"
[2.1.3]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v2.1.2...v2.1.3 "v2.1.3"
[2.2.0]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v2.1.3...v2.2.0 "v2.2.0"
[in development]: https://github.com/ppfeufer/aa-mumble-quick-connect/compare/v2.2.0...HEAD "In Development"
[keep a changelog]: http://keepachangelog.com/ "Keep a Changelog"
[semantic versioning]: http://semver.org/ "Semantic Versioning"
