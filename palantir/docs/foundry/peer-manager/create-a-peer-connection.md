---
title: "Documentation | Create and update a peer connection > Create a peer connection"
source_url: "https://www.palantir.com/docs/foundry/peer-manager/create-a-peer-connection/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Create a peer connection

You can create and delete peer connections from Peer Manager.

## Prerequisites

You must complete the steps below before you create a peer connection:

* Use the [network ingress](/docs/foundry/administration/configure-ingress/) and [network egress](/docs/foundry/administration/configure-egress/) extensions in Control Panel to configure ingress and egress policies for the [enrollments](/docs/foundry/administration/enrollments-and-organizations/) you will peer between.

  To establish a peer connection that exports data from your enrollment, your local enrollment must permit egress to the remote enrollment. Additionally, the remote enrollment must permit ingress from your local enrollment. The opposite is true if you are establishing a peer connection that imports data into your local enrollment from a remote enrollment. Your local enrollment must permit ingress from the remote enrollment, and the remote enrollment must permit egress to your local enrollment.

* Establish a connection between your enrollment and the remote enrollment directly from Peer Manager. If a network connection is available between the two enrollments, [establish a Multipass exchanger (MPX) connection](/docs/foundry/peer-manager/establish-mpx-connection/). If no network connection is available, [establish a data relay connection](/docs/foundry/peer-manager/establish-data-relay-connection/) over your enrollment's existing cross-domain solution.

* Ensure that you are a manager of the local [space](/docs/foundry/security/orgs-and-spaces/#spaces) you wish to create a connection for.

* Set a [platform title](/docs/foundry/administration/configure-platform-experience/#configure-the-platform-title) for your enrollment so remote peers can [identify your enrollment](/docs/foundry/peer-manager/core-concepts/#how-your-enrollment-appears-to-remote-peers).

## Initiate the peer connection

To initiate a peer connection:

1. Select **Create a peer request** from the top right of Peer Manager to launch the **Create a peering request** dialog.
2. Identify your enrollment's space in the **Select a space to peer** dropdown menu.
3. Choose the data types to export, import, or both.
4. Select **Copy invite code**.
5. Share the invite code with an administrator on the peer enrollment, who will import the peer connection.

![Peering connections' create a request dialog.](/docs/resources/foundry/peer-manager/create_new_request.png)

## Import the peer connection

To import a peer connection after you receive an invite code:

1. Select **Enter invite** code to launch the **Importing peer request** popup window.

2. Paste the invite code in the empty text box to render the **Connection details** panel of the popup window. <br><br>
   ![Peering connections import code dialog.](/docs/resources/foundry/peer-manager/enter_invite_code.png) <br><br>

3. Identify the space on your enrollment to which you will accept peered objects or Artifacts from the **Select a space to peer** dropdown menu.

4. Select **Set security** to optionally set the [security of the connection](/docs/foundry/peer-manager/core-concepts/#connection-security).

5. Select **Approve request**.

![Peering connections' imported code dialog.](/docs/resources/foundry/peer-manager/approve.png)

## Activate the peer connection

After a peer request is accepted, the originator of the request must **Activate** the connection in the lower right corner of its right-hand panel.

![Peering connections' activate dialog.](/docs/resources/foundry/peer-manager/activate.png)
