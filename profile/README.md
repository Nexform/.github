<img width="2704" height="624" alt="nexform-wordmark-dark" src="https://github.com/user-attachments/assets/35686acb-128d-4ab4-8542-628236d98251" />

## What we do

Nexform Consulting helps organisations build, extend, and run SAP systems the right way — clean, upgrade-safe, and grounded. We work close to the code and close to the business.

## Services

- **RAP development** — transactional Fiori apps and OData services with the ABAP RESTful Application Programming Model
- **Interfaces and integrations** — IDocs, OData and SOAP services, BAPIs and file interfaces between SAP and third-party systems
- **Clean Core development** — extensions built with ABAP Cloud and released APIs that survive every upgrade
- **Custom code modernisation** — moving classic ABAP towards released APIs, wrappers and a clean core
- **Classic ABAP** — reports, enhancements and forms on ECC and S/4HANA, written to today's standards

## Products

| Repository | What it is |
|---|---|
| [Clean Core Readiness](https://github.com/Nexform/clean-core-readiness) | Reads the ATC clean core results and the usage data of an S/4HANA system and reports custom code by clean core level (A–D), with a proposal per object: keep, remediate or retire. Tested on S/4HANA 2025 Private Edition. Open source, MIT. *[v0.2.0](https://github.com/Nexform/clean-core-readiness/releases/tag/v0.2.0)* |
| [Bill of Exchange Manager](https://github.com/Nexform/bill-of-exchange-manager) | Migration workbench and register for cheques and bills of exchange (επιταγές, συναλλαγματικές) in S/4HANA Cloud Public Edition, Private Edition and on-premise. One RAP application for every edition. *Pre-release.* |

## Open source

Οpen-source ABAP libraries by Nexform, written and maintained by [George Drakos](https://github.com/greltel). All of them are installed with abapGit and tested off-stack in GitHub Actions.

<!-- OSS:START -->
| Repository | What it is |
|---|---|
| [ABAP Cloud Logger](https://github.com/greltel/abap-cloud-logger) | Fluent, unit-tested application logging library for ABAP Cloud. Clean Core ready for S/4HANA and SAP BTP. |
| [ABAP Test Kit](https://github.com/greltel/abap-test-kit) | Readable stubs, spies and mocks for ABAP Unit. ABAP Cloud, released APIs only. |
| [ABAP Cloud Utilities](https://github.com/greltel/abap-cloud-utilities) | A collection of reusable, Cloud-ready ABAP utility classes for modern SAP development and Clean Core. |
| [SALVage](https://github.com/greltel/salvage) | Fluent, one-chain wrapper around CL_SALV_TABLE for classic ABAP reports |
| [IDoctor](https://github.com/greltel/IDoctor) | ABAP library that turns IDocs into an object tree: build, load, change, validate and save. |
| [ABAP Point Gate](https://github.com/greltel/abap-point-gate) | ABAP Cloud-ready framework for isolating ABAP exit points. |
| [ABAP Form Translator](https://github.com/greltel/abap-form-translator) | ABAP Cloud-ready tool for SAP form translations. |
| [ABAP Dynamic Assignment](https://github.com/greltel/abap-dynamic-assignment) | ABAP Cloud-ready framework for dynamic variant assignment |
<!-- OSS:END -->

## How we work

- Every deliverable comes with ABAP Unit tests
- abaplint and ATC run clean before anything is handed over
- Unit tests also run off-stack in CI, on every pull request
- Clean ABAP: readable names, small methods, no surprises for the next developer
- AI-assisted delivery, guided by our own ABAP rulebook and reviewed by a person

## Contact

Nexform Consulting L.P. — Athens, Greece

- LinkedIn: [George Drakos](https://www.linkedin.com/in/george-drakos/)
- GitHub: [greltel](https://github.com/greltel)
