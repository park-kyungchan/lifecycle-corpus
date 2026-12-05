Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/peer-manager

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/peer-manager/configure-file-peering.md · Documentation | Peer Manager > Configure file peering · copied 2026-12-05 · 34 lines
  - 20 Enable file peering for each file type
- palantir/docs/foundry/peer-manager/configure-ontology-peering.md · Documentation | Peer objects and links between enrollments > Configure Ontology peering · copied 2026-12-05 · 47 lines
  - 18 Make the object type available to peer · 31 Create the object type mapping
- palantir/docs/foundry/peer-manager/core-concepts.md · Documentation | Peer Manager > Core concepts · copied 2026-12-05 · 58 lines
  - 13 Peer connections · 17 › Data types · 25 › Connection security · 42 › Peer connection management permissions · 46 How your enrollment appears to remote peers · 54 Peering jobs
- palantir/docs/foundry/peer-manager/create-a-peer-connection.md · Documentation | Create and update a peer connection > Create a peer connection · copied 2026-12-05 · 60 lines
  - 13 Prerequisites · 27 Initiate the peer connection · 39 Import the peer connection · 56 Activate the peer connection
- palantir/docs/foundry/peer-manager/establish-data-relay-connection.md · Documentation | Create and update a peer connection > Establish a data relay connection · copied 2026-12-05 · 57 lines
  - 17 Coordinate CDS channel details with the remote administrator · 30 Create a CDS channel · 55 Next steps
- palantir/docs/foundry/peer-manager/establish-mpx-connection.md · Documentation | Create and update a peer connection > Establish a Multipass exchanger connection · copied 2026-12-05 · 50 lines
  - 17 Coordinate the connection direction · 28 Create a new MPX invite code · 40 Enter an MPX invite code
- palantir/docs/foundry/peer-manager/faq.md · Documentation | Peer Manager > FAQ · copied 2026-12-05 · 21 lines
  - 13 Why am I unable to see the markings on a peer connection?
- palantir/docs/foundry/peer-manager/ontology-peering-overview.md · Documentation | Peer objects and links between enrollments > Ontology peering · copied 2026-12-05 · 72 lines
  - 13 Key concepts · 15 › Object references and mappings · 21 › Types of ontology data peering · 54 › Link type peering · 64 Peering and automations · 70 Configure ontology peering
- palantir/docs/foundry/peer-manager/overview.md · Documentation | Peer Manager > Overview · copied 2026-12-05 · 24 lines
  - 15 Features
- palantir/docs/foundry/peer-manager/peer-connection-settings.md · Documentation | Create and update a peer connection > Update a peer connection's settings · copied 2026-12-05 · 29 lines
  - 15 Modify a peer connection's status · 23 Modify a peer connection's security
- palantir/docs/foundry/peer-manager/peer-profiles.md · Documentation | Peer Manager > Peer profiles · copied 2026-12-05 · 169 lines
  - 19 Use peer profiles to streamline authorized data sharing across peer connections · 32 Key concepts · 34 › Mesh · 42 › Profile pairs · 53 › Remote strategy · 62 Peer profile configurations · 66 › Peer connections · 73 › Ontology peering · 85 › File peering · 95 How to create and use peer profiles · 97 › Step 1: Create a peer profile pair · 127 › Step 2: Publish to Marketplace
  - 135 › Step 3: Install on target enrollments · 150 › Step 4: Monitor and manage your peer profiles · 157 FAQs · 159 › What happens when I install a peer profile? · 163 › Do peer profiles handle new enrollments that join the mesh later? · 167 › What if the remote side of a peer connection has not installed its peer profile yet?
- palantir/docs/foundry/peer-manager/peering-jobs.md · Documentation | Peer Manager > Peering jobs · copied 2026-12-05 · 94 lines
  - 13 How a peering job works · 24 Job types · 28 › Concurrent · 36 › Sequential · 40 Job statuses · 56 › Time spent collecting data · 66 Empty jobs · 72 Filter the jobs table · 86 Interpret connection health
