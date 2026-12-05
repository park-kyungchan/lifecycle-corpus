---
title: "Documentation | Sensor object types use case > Overview"
source_url: "https://www.palantir.com/docs/foundry/time-series/sensor-object-end-to-end/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Sensor object types use case

[Sensor object types](/docs/foundry/time-series/time-series-concepts-glossary/#sensor-object-type) are a more advanced configuration of time series data where the sensor object holds the sensor data for its linked parent (also referred to as a root object). Review the time series [documentation](/docs/foundry/time-series/time-series-overview/#store-time-series-in-the-ontology) to decide if a time series property set up or sensor object type configuration is right for your use case.

This documentation will walk through the various steps to write a pipeline in Pipeline Builder, set up sensor object types in Ontology Manager, and create a Quiver dashboard and Workshop module using an example aviation ontology and the power of time series in Foundry.

The aviation ontology is made up of example `Flight`, `Carrier`, `Route`, `Airport`, and `Flight Sensor` object types. A `Flight` is linked to `Aircraft`, `Flight Sensor`, `Route`, `Airport`, and `Carrier` objects through the `flight_id` foreign key on those objects.

![Aviation ontology links](/docs/resources/foundry/time-series/time-series-properties-flight-ontology.png)

The aviation ontology comes from a reference ontology of notional data, and it may not be available for your enrollment. Regardless of the availability for your enrollment, these examples built using this reference ontology will serve as a reference as you create your own pipelines, object types, and Workshop modules using sensor object types.

The Workshop module that you will produce using the guide will allow you to view and interact with flight sensor time series data for a selected flight.

![An example sensor object workflow module](/docs/resources/foundry/time-series/sensor-object-workshop-module.png)

The following guides will lead you through the steps to create and support this Workshop module:

1. [Create sensor object type data in Pipeline Builder](/docs/foundry/time-series/sensor-object-end-to-end-pipeline/)
2. [Create sensor object types with Ontology Manager](/docs/foundry/time-series/sensor-object-end-to-end-ontology/)
3. [Use sensor object type time series data in Workshop and Quiver](/docs/foundry/time-series/sensor-object-end-to-end-operational/)
