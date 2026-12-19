---
title: "Documentation | Visual display > Status tracker"
source_url: "https://www.palantir.com/docs/foundry/workshop-widgets/status-tracker/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Status tracker

The **Status tracker** widget displays the states of a process on a timeline for a single object. Define states using date or timestamp properties on that object or on related objects. For example, you can show when a maintenance request was opened, inspected, and completed.

## Configure input data and states

To define the process to display:

1. Under **Input data**, set **Object Set (of a single object)** to an object set variable containing the object to track.
2. Under **States**, add each state of the process. Configure its **Label**, icon, and optional description to display on hover.
3. For each state, choose its source:
   * **Object property:** Select the date or timestamp property on the tracked object that records when the state occurred.
   * **Linked objects:** Select an object set representing related events and the date or timestamp property that records when each event occurred.
4. Configure the properties to display for each state.

The input object set must contain exactly one object. An empty set or a set containing multiple objects cannot display a process timeline.

## Configure paths

Paths define the expected order of states and allow the widget to display future states that have not occurred. Add an ordered list of states under **Paths**. You can define multiple paths for processes with different outcomes.

Starting from the most recent observed state, the widget follows the first configured next state at each step. When paths share a state but specify different next states, place the preferred path first.

## Configure display options

Under **Display Options**, choose the timeline's direction and appearance:

* **Direction:** Display the timeline vertically or horizontally.
* **Horizontal:** Use **Fixed width** to set an **Item width**, or **Full width** to use the available space.
* **Color:** Set the timeline color.
* **Show details on hover:** Display the configured state properties when users hover over a state.
