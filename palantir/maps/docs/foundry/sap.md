Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/sap

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/sap/addon-parameters.md · Documentation | SAP Add-on > Add-on parameters · copied 2026-12-05 · 231 lines
  - 11 Connector parameters
- palantir/docs/foundry/sap/architecture.md · Documentation | SAP > Architecture · copied 2026-12-05 · 31 lines
  - 15 Connecting directly to an SAP ERP or BW system · 21 Connecting to an SAP ERP system via an SAP SLT Replication Server · 27 Connecting to a remote SAP ERP system via a gateway
- palantir/docs/foundry/sap/authorization-roles.md · Documentation | SAP Add-on > Add-on authorization roles · copied 2026-12-05 · 126 lines
  - 11 Summary · 36 Service roles · 61 Content roles · 65 › Roles for Connector · 97 Writeback roles · 105 Roles for monitoring and debugging · 110 Remote Agent roles · 114 › Roles for SAP\_BASIS 7.0 and above · 123 › Roles for basis releases 46C, 620 or 640
- palantir/docs/foundry/sap/backup-restore.md · Documentation | SAP Add-on > Add-on backup and restore · copied 2026-12-05 · 39 lines
  - 13 Prerequisites · 17 Back up important tables · 34 Restore important Connector tables
- palantir/docs/foundry/sap/configure-custom-authorizations.md · Documentation | How-Tos > Configure custom authorizations and role management · copied 2026-12-05 · 44 lines
- palantir/docs/foundry/sap/configure-extractors.md · Documentation | How-Tos > Configure extractors · copied 2026-12-05 · 74 lines
  - 31 Configuration of extractors · 33 › From a single source system (Connector releases older than v2.20.0 (< SP20)) · 46 › From multiple source systems (Connector releases v2.20.0 or newer (>= SP20)) · 70 Using extractors
- palantir/docs/foundry/sap/configure-sap-slt.md · Documentation | SAP Add-on > Configure SAP SLT · copied 2026-12-05 · 197 lines
  - 23 Prerequisites · 27 › Use ODP directly (Connector version 2.33 (SP33) and below) · 48 › Use ODP via OData (Connector version 2.34 (SP34) and above) · 72 › Resource sizing · 79 SLT configuration · 89 › 1. Create an RFC destination connection to the source system · 93 › 2a. Create an SLT configuration for the source system using the Post-Installation Wizard
  - 109 › 2b. Create an SLT configuration for the source system using the SLT tools · 134 › 3. Create an RFC destination connection to the Connector (remote SLT scenario) · 140 › 4. Configure the Connector to use SAP SLT (remote SLT scenario) · 156 Performance considerations for large table syncs · 162 Parameters used to address known SAP issues
  - 166 › Issue: The SAP SLT server does not provide the exact field length of date/time fields · 183 › Issue: SAP QUAN data types that do not have 3 decimal places
- palantir/docs/foundry/sap/create-sap-rfc-connection.md · Documentation | SAP Add-on > Create an RFC connection · copied 2026-12-05 · 18 lines
- palantir/docs/foundry/sap/data-accelerator.md · Documentation | SAP > SAP Data Accelerator · copied 2026-12-05 · 91 lines
  - 13 SAP Data Accelerator proxy architecture · 23 Usage costs · 27 Before you begin · 35 SAP setup · 49 Configure the Foundry source · 55 › 1. Assign certificates · 63 › 2. Set the host and port to the Cloud Connector virtual host · 67 › 3. Enable the SAP Data Accelerator option · 76 › 4. Configure egress · 89 User-attributed writeback
- palantir/docs/foundry/sap/download-sap-addon.md · Documentation | SAP > Download · copied 2026-12-05 · 40 lines
- palantir/docs/foundry/sap/extract-long-text.md · Documentation | How-Tos > Extract long text from SAP · copied 2026-12-05 · 58 lines
  - 15 Prerequisites · 19 Extracting long text
- palantir/docs/foundry/sap/faq.md · Documentation | SAP > FAQ · copied 2026-12-05 · 362 lines
  - 65 Getting connected · 67 › General · 79 › Systems & versions · 107 › Certification · 115 › Uninstallation · 121 › Load & Performance · 131 › Licensing · 143 › Security · 180 › Data integration approach · 188 Data extraction · 190 › General · 245 › Technical details · 267 › Change data capture · 287 › Resource checks · 303 › SAP business warehouse (BW) features · 312 › Sensitive data
  - 328 Writeback · 330 › Technical details · 338 › Named user attribution · 346 Connector maintenance · 348 › Upgrades · 358 › Housekeeping
- palantir/docs/foundry/sap/housekeeping.md · Documentation | SAP Add-on > Add-on housekeeping · copied 2026-12-05 · 46 lines
  - 15 Deleting Log Tables · 24 Closing SLT Request for Canceled SLT Syncs · 32 Resetting SLT Pointer for Unused Subscription · 40 Deleting LOG\_01 Table with INIT Requests
- palantir/docs/foundry/sap/ingest-hana-views.md · Documentation | How-Tos > Ingest HANA views from SAP · copied 2026-12-05 · 52 lines
  - 13 Prerequisites · 20 External views · 43 › Creating external view on top of SAP HANA view · 50 › Ingesting HANA views in Foundry
- palantir/docs/foundry/sap/install-sap-connector.md · Documentation | SAP Add-on > Install the Connector · copied 2026-12-05 · 235 lines
  - 33 Prerequisites · 47 Install the Connector add-on · 72 Run the Post Installation Wizard · 76 › Wizard steps · 182 › Security and authorization roles · 186 › Performance parameters
- palantir/docs/foundry/sap/install-sap-fixpack.md · Documentation | SAP Add-on > Install a Fix Pack · copied 2026-12-05 · 43 lines
  - 15 Installation
- palantir/docs/foundry/sap/install-sap-remote-agent-620.md · Documentation | SAP Add-on > Install a Remote Agent for 4.6C/620/640 · copied 2026-12-05 · 95 lines
  - 13 Installation steps · 44 Configuration · 48 › RFC configuration · 57 › Create an RFC destination connection to the source/target system · 89 Limitations
- palantir/docs/foundry/sap/install-sap-remote-agent.md · Documentation | SAP Add-on > Install a Remote Agent · copied 2026-12-05 · 84 lines
  - 43 Configuration · 47 › RFC configuration
- palantir/docs/foundry/sap/install-sap-support-package.md · Documentation | SAP Add-on > Install a Support Package · copied 2026-12-05 · 41 lines
- palantir/docs/foundry/sap/install-sap.md · Documentation | SAP Add-on > Installation overview · copied 2026-12-05 · 88 lines
  - 28 Installation scenarios · 80 Support Packages and Fix Packs
- palantir/docs/foundry/sap/migrate-slt-to-odata.md · Documentation | How-Tos > Use OData for SAP SLT syncs · copied 2026-12-05 · 329 lines
  - 13 Background · 24 › Migration criteria · 36 › Differences between the OData and ODP APIs · 44 Compatibility and prerequisites · 55 › SAP prerequisites · 83 › Check Foundry support · 89 Batch syncs · 100 › Create a new batch sync using OData · 124 › Migrate an existing batch sync from ODP to OData · 181 Streaming syncs · 200 › Streaming configuration reference
  - 227 › Create a new streaming sync using OData · 238 › Migrate an existing streaming sync from ODP to OData · 275 Subscription conflicts · 292 Troubleshooting · 294 › The API version card does not appear · 300 › The add-on version is not supported · 304 › The OData service is unavailable · 313 › A run reports an active subscription for the table · 317 › Every run reloads the full table
  - 327 › The dataset is partial or empty after a SNAPSHOT run
- palantir/docs/foundry/sap/oauth2-writeback.md · Documentation | How-Tos > User-attributed SAP writeback with OAuth 2.0 · copied 2026-12-05 · 328 lines
  - 13 Setting up the OAuth 2.0 server in SAP · 15 › Prerequisites · 27 › Reference · 32 › OAuth 2.0 configuration · 46 › OData configuration · 68 Setting up the OAuth 2.0 client in Foundry · 77 › Outbound application setup · 104 › Outbound application setup with SAP Data Accelerator · 212 › (Legacy) Webhook-based OAuth 2.0 configuration
- palantir/docs/foundry/sap/overview.md · Documentation | SAP > Overview · copied 2026-12-05 · 109 lines
  - 43 Supported capabilities · 53 › Supported SAP object types and systems · 65 Setup guide · 67 › Prerequisites · 78 › Getting started · 97 › Connections without SAP Data Accelerator
- palantir/docs/foundry/sap/sap-cockpit.md · Documentation | SAP Add-on > Add-on Cockpit · copied 2026-12-05 · 116 lines
  - 13 Administration · 17 › Maintain configuration table · 23 › Set default configuration parameters · 36 › User authorization check · 40 Data transfer monitor · 44 › Adjust log tables · 48 › Foundry sync log report · 52 Clear logs · 56 › Schedule Job · 67 Sensitive data · 71 › Encryption and data masking configurations · 112 Prefilters
- palantir/docs/foundry/sap/uninstall-sap.md · Documentation | SAP Add-on > Uninstall the Connector or Remote Agent · copied 2026-12-05 · 17 lines
