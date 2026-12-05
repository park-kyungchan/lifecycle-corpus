Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/analytics-connectivity

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/analytics-connectivity/architecture.md · Documentation | Connectivity: SQL & BI > Architecture · copied 2026-12-05 · 45 lines
  - 17 Supported SQL Dialects · 21 Execution Engines · 25 › Spark Engine · 29 › Direct Read Engine · 42 Caveats
- palantir/docs/foundry/analytics-connectivity/downloads.md · Documentation | Connectivity: SQL & BI > Downloads · copied 2026-12-05 · 55 lines
  - 13 › Downloads Available · 19 › Foundry Datasets ODBC driver · 29 › Foundry Datasets JDBC driver · 39 › Foundry Datasets Tableau Connector (2021.1+) · 49 › Foundry Datasets Tableau Connector
- palantir/docs/foundry/analytics-connectivity/excel.md · Documentation | Connectivity: SQL & BI > Excel · copied 2026-12-05 · 53 lines
  - 13 Configure a Foundry Connection · 24 Import data via SQL · 39 Import data via the table browser · 43 Import data into Microsoft Access
- palantir/docs/foundry/analytics-connectivity/identify-dataset-rid.md · Documentation | Guides > Identify a dataset's RID or filepath · copied 2026-12-05 · 20 lines
- palantir/docs/foundry/analytics-connectivity/microstrategy.md · Documentation | Connectivity: SQL & BI > MicroStrategy · copied 2026-12-05 · 105 lines
  - 13 › Supported products · 19 › Authentication methods · 23 Installation · 25 › Part 1: Verify connector is installed in MicroStrategy · 41 › Part 2: Install Palantir Foundry JDBC driver · 51 Usage · 55 › Part 1: Create Foundry data source · 89 › Part 2: Configure Foundry connection settings · 99 › Part 3: Connect to Foundry and select dataset
- palantir/docs/foundry/analytics-connectivity/msft-report-builder-getting-started.md · Documentation | Microsoft Report Builder > Getting started · copied 2026-12-05 · 41 lines
  - 13 › Add Foundry as your data source in Report Builder · 21 › Build your connection string · 34 › Connect to Foundry and query your dataset
- palantir/docs/foundry/analytics-connectivity/msft-report-builder-overview.md · Documentation | Microsoft Report Builder > Overview · copied 2026-12-05 · 26 lines
  - 17 Supported Report Builder products · 21 Getting started
- palantir/docs/foundry/analytics-connectivity/msft-report-builder-setup.md · Documentation | Microsoft Report Builder > Setup · copied 2026-12-05 · 21 lines
  - 13 › Step 1: Install the ODBC Driver · 19 › Step 2: Get Started Building Reports
- palantir/docs/foundry/analytics-connectivity/odbc-jdbc-drivers.md · Documentation | Connectivity: SQL & BI > ODBC & JDBC drivers for Foundry datasets · copied 2026-12-05 · 378 lines
  - 13 › JDBC or ODBC? · 17 › Foundry SQL Server · 21 System requirements · 23 › ODBC · 50 › JDBC · 80 Setup guide · 82 › ODBC · 121 › JDBC · 152 Reference · 154 › Configuration parameters · 183 › Type handling · 205 › SQL dialects · 217 Usage guides · 219 › Use SQL to query Foundry datasets · 259 › Use OAuth to authenticate · 315 › Enable logging in the ODBC driver
  - 330 › Enable logging in the JDBC driver · 345 › Configure the JDBC driver using a `foundry.ini` config file · 362 › Use the JDBC driver with Java 16 and above
- palantir/docs/foundry/analytics-connectivity/overview.md · Documentation | Connectivity: SQL & BI > Overview · copied 2026-12-05 · 35 lines
- palantir/docs/foundry/analytics-connectivity/power-bi-faqs.md · Documentation | Power BI® > FAQs · copied 2026-12-05 · 182 lines
  - 15 General usage tips and guidance · 24 › Is there a size limit on how much data I can transmit? · 33 › How do I optimize usage of the connector across Import and DirectQuery modes? · 58 › How do access controls work across Foundry and Power BI®? · 67 › How do I use the Foundry integration with the Power BI® service?
  - 79 › How do I use the Foundry integration to create Dataflows in the Power BI® service? · 110 › How do I configure additional ODBC driver settings with the Power BI® connector? · 116 Authentication FAQs · 124 › What is a token, and why do I need one for token-based authentication? · 130 › Why is OAuth authentication not working?
  - 138 › How do I switch from token-based to OAuth-based authentication? · 144 › Unable to connect · 152 › Blank report after downloading from Power BI® Server · 156 Dataset FAQs · 162 › Why is my table not visible in the table navigator? · 170 › Slow import or import failure due to table size · 176 › Data refresh is no longer working for a dataset
- palantir/docs/foundry/analytics-connectivity/power-bi-getting-started.md · Documentation | Power BI® > Getting started · copied 2026-12-05 · 76 lines
  - 17 › Select Foundry as your data source in Power BI® · 25 › Configure your connection settings · 37 › Authenticate with Foundry · 69 › Connect to Foundry and select your dataset
- palantir/docs/foundry/analytics-connectivity/power-bi-overview.md · Documentation | Power BI® > Overview · copied 2026-12-05 · 47 lines
  - 15 What is the Foundry integration for Power BI®? · 22 Supported Power BI® products · 29 Power Query compatibility · 39 Getting started
- palantir/docs/foundry/analytics-connectivity/power-bi-rest.md · Documentation | Power BI® > REST Connector setup · copied 2026-12-05 · 31 lines
  - 17 › Step 1: Install the Connector in the Custom Connectors Directory · 25 › Step 2: Configure Power BI® to use Custom Connectors · 29 › Step 3: Ingest data
- palantir/docs/foundry/analytics-connectivity/power-bi-setup.md · Documentation | Power BI® > Setup · copied 2026-12-05 · 37 lines
  - 17 › Step 1: Verify that the Connector is already installed · 25 › Step 2: Install the Palantir Foundry ODBC driver · 33 › Step 3: Get Started Building Reports
- palantir/docs/foundry/analytics-connectivity/qlik-sense-getting-started.md · Documentation | Qlik Sense > Getting started · copied 2026-12-05 · 54 lines
  - 13 › Connect to Foundry · 32 › Loading datasets · 40 › Writing SQL queries
- palantir/docs/foundry/analytics-connectivity/qlik-sense-overview.md · Documentation | Qlik Sense > Overview · copied 2026-12-05 · 21 lines
  - 16 Getting started
- palantir/docs/foundry/analytics-connectivity/qlik-sense-setup.md · Documentation | Qlik Sense > Server setup · copied 2026-12-05 · 36 lines
  - 15 › Step 1: Install the ODBC Driver · 19 › Step 2: Configure the Foundry DSNs · 34 › (Optional) Step 3: Pre-configure Qlik Sense connections
- palantir/docs/foundry/analytics-connectivity/tableau-getting-started.md · Documentation | Tableau > Getting started · copied 2026-12-05 · 79 lines
  - 13 Select Foundry as your data source in Tableau · 21 › Enter your Foundry URL · 27 Authenticate with Foundry · 35 › Foundry OAuth authentication · 51 › Foundry token authentication · 57 › Foundry third-party application client credentials (available since Tableau connector version 2.6.0) · 69 Select your dataset · 77 High data scale and Tableau Data Extracts
- palantir/docs/foundry/analytics-connectivity/tableau-oauth-setup.md · Documentation | Tableau > OAuth setup · copied 2026-12-05 · 73 lines
  - 19 Part 1: Enable the OAuth client for Tableau Desktop · 31 Part 2: Configure an OAuth client for Tableau Server · 35 › Step 1: Register a third-party application for Tableau Server · 45 › Step 2: Configure Tableau Server · 53 › Step 3: Restart Tableau Server · 63 Usage · 65 › Tableau Desktop · 69 › Tableau Server
- palantir/docs/foundry/analytics-connectivity/tableau-overview.md · Documentation | Tableau > Overview · copied 2026-12-05 · 31 lines
  - 17 Supported Tableau products · 26 Getting started
- palantir/docs/foundry/analytics-connectivity/tableau-server-setup.md · Documentation | Tableau > Tableau Server setup · copied 2026-12-05 · 29 lines
  - 13 Step 1: Install Foundry Datasets JDBC Driver · 17 Step 2: Install the Tableau Connector File · 23 › (Optional) Step 3: Setup OAuth for Desktop and Server · 27 › Step 4: Restart Tableau Server
- palantir/docs/foundry/analytics-connectivity/tableau-setup.md · Documentation | Tableau > Setup · copied 2026-12-05 · 33 lines
  - 15 Step 1: Install the JDBC driver for Foundry datasets · 22 Step 2: Install the Tableau connector file · 31 Step 3: Get started building interactive dashboards
- palantir/docs/foundry/analytics-connectivity/troubleshooting-odbc-jdbc.md · Documentation | Guides > Troubleshooting issues · copied 2026-12-05 · 91 lines
  - 11 "ODBC ERROR \[IM003] Specified driver could not be loaded" · 13 › Problem · 19 › Solution · 23 "FoundrySqlServer\:InvalidDatasetCannotAccess" · 25 › Problem · 31 › Solution · 40 "FoundrySqlServer\:TooManyRows" · 42 › Problem · 48 › Solution · 52 Connection errors with custom SSL certificates · 54 › Problem · 67 › Solution
