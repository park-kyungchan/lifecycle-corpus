---
title: "Documentation | Capabilities > Use actions in Workshop"
source_url: "https://www.palantir.com/docs/foundry/workshop/actions-use/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Use actions in Workshop

Actions in Foundry allow users to edit, create, delete, and link object data based on defined rule sets (known as action types). For example, an action might allow a user to do one or more of the following:

* Create a new `Flight` object and fill in its `Flight Number`, `Time of Departure`, `Origin`, and `Destination` properties.
* Modify an existing `Flight` object to change the `Destination` property.
* Link a specific `Flight` object to a specific `Passenger` object.
* Delete a `Flight` object that was created by mistake.
* Apply custom logic to modify `Origin` for multiple `Flight` objects at once.

By creating a user-friendly wrapper for complex object data edits, actions enable application creators to use meaningful and secure building blocks for user writeback to object data. These building blocks can then be:

* Used in multiple applications (such as Workshop or Object Views) to support business process workflows.
  * A Form component is automatically generated based on the action definition, so writeback to object data and the user interface associated with it are not defined separately. The core interactions of Workshop and actions are detailed below.
* Granularly permissioned to support different writeback permissions for different users and conditions.
  * For example, an analyst may be allowed to start a new investigation, but the ability to close investigations may be restricted to members of the manager user group.

## Prerequisites

This example uses a **Modify Flight Destination** action to update the `Destination` and `Comment` properties of a `Flight` object. Before you begin, prepare the following:

* A `Flight` object type with `Destination` and `Comment` string properties, [object edits enabled](/docs/foundry/object-link-types/allow-editing/#set-up-the-prerequisites), and at least one example object to modify.
* Access to create and edit an action type in Ontology Manager. Users applying the action must also meet the [action permissions](/docs/foundry/action-types/permissions/#apply-action) and submission criteria.
* A Workshop module you can edit, containing an [Object Table widget](/docs/foundry/workshop-widgets/object-table/) that displays your flights. You will use its **Active object** output variable to identify the selected flight.

Your Ontology may use different object types or properties. Adapt the example to your data, or follow [Getting started with actions](/docs/foundry/action-types/getting-started/) to create a similar action using sample ticket data. For an introduction to building Workshop modules, see [Getting started with Workshop](/docs/foundry/workshop/getting-started/).

## Define an action in the Ontology Manager

1. In Ontology Manager, select **Action types**, then **New action type**.
2. On the **Action type** step, open the **Object** tab, select the `Flight` object type, and choose **Modify object(s)**.
3. On the **Mapping** step, add the `Destination` and `Comment` properties.
4. On the **Metadata** step, enter `Modify Flight Destination` as the action type name.
5. On the **Submission criteria** step, choose who can submit the action. For a test action, select **User** and choose yourself.
6. On the **Save location** step, select a location you can edit and select **Create**.

For more detail about the creation wizard, see [Create a new action type](/docs/foundry/action-types/getting-started/#create-a-new-action-type).

Open the **Rules** tab and confirm that the action modifies the `Destination` and `Comment` properties of the selected `Flight` object.

![The Rules tab of an action type definition, showing the modification rule and its added properties.](/docs/resources/foundry/workshop/capabilities-action_rules.png)

The **Parameters** tab lists the inputs created for the rule: a flight object reference, a destination string, and a comment string. The following screenshot shows these parameters before their display names are customized.

![The action parameters identify the flight to modify and its new destination and comment.](/docs/resources/foundry/workshop/capabilities-action_form.png)

Set the parameter display names to **Selected Flight**, **Modified Destination**, and **Comment(s)**, respectively, to match the Workshop screenshots below. These are action parameter labels; the underlying properties remain `Destination` and `Comment`.

The wizard creates defaults that populate the destination and comment parameters from the selected flight's current properties. To start these fields empty in this example, open each string parameter, select the **Value** tab, and turn off **Default value**. Leaving a Workshop parameter default unset does not remove a default defined on the action type.

Next, open **Security & Submission Criteria** and add a **Parameter** condition that requires the destination parameter to match the regular expression `^[A-Z]{3}$`. This checks for exactly three uppercase letters, such as `EWR`; it does not verify that the airport code exists. Add a failure message, such as `Please enter a valid 3-character airport code`, so users can understand why validation failed. See [submission criteria](/docs/foundry/action-types/submission-criteria/) for configuration details.

![A submission criterion checks the destination parameter against a three-letter pattern.](/docs/resources/foundry/workshop/capabilities-configure_submission_criteria.png)

Save the action type and review the proposed changes. Then use a [test run](/docs/foundry/action-types/test-run/) to verify its behavior before configuring Workshop. In the action form's **Preview** tab, use the **Form** layout:

* Select an example flight, enter `EWR` as the destination, and add a comment. Select **Submit** and confirm that the **Test run** results propose changes to that flight's `Destination` and `Comment` properties.
* Return to **Preview**, enter `EW` as the destination, and confirm that the submission criterion rejects it.

For this property-edit action, a test run previews the edits without applying them to your Ontology. Submitting the action from Workshop later will apply the edits.

## Use an action within Workshop

Within Workshop, actions can be exposed through widgets such as [Button Group](/docs/foundry/workshop-widgets/button-group/) and [Inline Action](/docs/foundry/workshop-widgets/inline-action-form/). This example uses a Button Group in a Flight Inbox module.

![The Flight Inbox module displays flights in an object table.](/docs/resources/foundry/workshop/flight_inbox.png)

<a id="button-groups"></a> <a id="configuring-an-action-in-a-button-group"></a>

### Configure an action in a Button Group

1. In edit mode, add or select a **Button Group** widget and open the configuration for one of its buttons.
2. Set the button text to `Modify Destination`. The button label can differ from the action type name.
3. Under **On click**, choose **Action**, then select the **Modify Flight Destination** action type created above.

![The button is configured to run Modify Flight Destination with three action parameters.](/docs/resources/foundry/workshop/on_click.png)

Under **Parameter defaults**, select **Add all parameters** if the parameters are not already listed. Configure them as follows:

| Parameter | Default value | Display |
| --- | --- | --- |
| **Selected Flight** | The flight table's **Active object** output variable, shown as **Object table 1 Active object** in this example | **Visible** |
| **Modified Destination** | No default | **Visible** |
| **Comment(s)** | No default | **Visible** |

The **Selected Flight** default connects the selected table row to the action's flight object reference. Make sure the table displays the same object type that the action modifies.

For a parameter with a default, **Visible** lets the user change the value, **Hidden** removes the field from the form, and **Disabled** shows the field as read-only. Keep **Visible** for this example. The destination and comment fields will start empty for the user to fill in.

![Selected Flight defaults to the object table's active object, while the other parameters have no defaults.](/docs/resources/foundry/workshop/on_click_2.png)

<a id="applying-an-action-from-a-button-group"></a>

### Apply an action from a Button Group

Switch to view mode, select an example flight in the table, and select **Modify Destination**. The action form opens with **Selected Flight** populated from the selected row. **Modified Destination** and **Comment(s)** are empty.

![The action form contains the selected flight and empty destination and comment fields.](/docs/resources/foundry/workshop/modify_flight.png)

Leave the destination empty or enter `EW`. The form reports a validation issue. Hover over **1 issue** to see the failure message configured in the submission criterion.

![The validation message asks for a valid three-character airport code.](/docs/resources/foundry/workshop/validation.png)

Enter `EWR` as the destination and add a comment. Once all parameters pass validation, select **Submit** to apply the changes.

![The completed action form is ready to submit the new destination and comment.](/docs/resources/foundry/workshop/action_submit.png)

A success notification confirms that the action completed. Check the selected flight's `Destination` and `Comment` properties to verify the changes.

![A success notification confirms that the action was applied.](/docs/resources/foundry/workshop/capabilities-action_complete.png)

#### Chaining an event with an action

To run a Workshop event at a specific point in an action's lifecycle, select one of these event triggers at the bottom of the widget configuration:

* **On start of Action submission:** Runs the event when the action submission begins.
* **On successful completion of Action submission:** Runs the event after the action submission succeeds.

Use these triggers to refresh data, navigate to another page, or update variables during an action workflow.

### Trigger actions from the Media Uploader widget

Actions can also be triggered when users upload files via the Media Uploader widget. This is useful for workflows that depend on newly uploaded media, such as processing, enrichment, or linking workflows.

The Media Uploader widget is labeled **Media uploader (Legacy)** in the widget picker, and the media set destination is hidden when you configure a new one. To upload to media sets, use a Button Group to open an action form, or use the [Inline Action widget](/docs/foundry/workshop-widgets/inline-action-form/). Dataset and folder destinations remain available.

When configuring the Media Uploader to trigger an action on upload, you can reference the uploaded file in the action's parameter configuration using the special file identifier value:

* For uploads to datasets, the file identifier is the uploaded filename.
* For uploads to Compass folders, the file identifier is the uploaded file's RID.
* For uploads to media sets, the file identifier is the uploaded file's media reference.

If multi-file upload is enabled, the configured action triggers once for each uploaded file, with the file identifier corresponding to the specific file being processed.

For setup details including button configuration, upload destination, allowed file extensions, dynamic destinations, and multi-file options, see the [Media Uploader widget documentation](/docs/foundry/workshop-widgets/media-uploader/).
