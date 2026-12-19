---
title: "Documentation | Java > Java OSDK migration guide"
source_url: "https://www.palantir.com/docs/foundry/ontology-sdk/java-osdk-migration/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Java OSDK migration guide (1.x to 2.x)

This guide helps you migrate applications from Java OSDK 1.x to Java OSDK 2.x. It covers SDK generation, Java requirements, and changes to client configuration, authentication, response types, and deprecated APIs.

:::callout{theme="warning"}
Java OSDK 2.x requires Java 21. Update your build, local development, CI, and deployment environments before upgrading.
:::

## Generate a Java OSDK 2.x package

Generate a new SDK for your [Developer Console application](/docs/foundry/developer-console/create-application/) with the 2.x generator. The new package declares the matching runtime dependencies.

1. Open the application in **Developer Console** and switch to the **Main** branch.
2. To use a 2.x release candidate, open **SDK settings**, turn on **Java** under **Enable beta features**, and save.
3. Open **SDK versions** and select **Generate new version**.
4. Under **Select package generator versions**, choose a 2.x Maven generator and generate a new SDK version. If you use a release candidate, choose the latest version that is available and has not been recalled.
5. Follow the instructions in **Start developing** to update the generated SDK dependency in your build configuration, such as `pom.xml` or `build.gradle`.
6. Build and run your application with Java 21.

## Why upgrade from Java OSDK 1.x to 2.x

Java OSDK 2.x reduces coupling to underlying API types and expands support for Ontology capabilities.

* Property selection to load only the properties your application needs.
* Typed views that apply array reducers and extract struct main values (beta).
* Interface object sets, including subscriptions and narrowing to an implementing object type.
* Encrypted properties and decryption.
* Media query inputs and outputs, media transformations, and namespace-based media APIs.
* Struct and struct-array filters and typed struct-array query results.
* Filtering on primary key and title properties where supported.

Available APIs depend on the types and features included in your Developer Console application.

## Syntax and type changes

After regenerating your SDK, update imports and usages of the following APIs. Replace the object, interface, and query types in the examples with those generated for your application.

### Authentication interfaces

The `Auth` and `Token` interfaces move to the Java Platform SDK. Concrete helpers such as `UserTokenAuth` and `ConfidentialClientAuth` remain in their existing OSDK packages.

#### Java OSDK 1.x

```java
import com.palantir.osdk.api.Auth;
import com.palantir.osdk.api.Token;
import com.palantir.osdk.api.UserTokenAuth;
```

#### Java OSDK 2.x

```java
import com.palantir.javaplatformsdk.core.api.Auth;
import com.palantir.javaplatformsdk.core.api.Token;
import com.palantir.osdk.api.UserTokenAuth;
```

You can continue to construct `UserTokenAuth` as follows:

```java
Auth auth = UserTokenAuth.builder()
        .token("<token>")
        .build();
```

Java OSDK 2.x uses the Java Platform SDK transport internally. Use a separate Java Platform SDK client to call Platform SDK APIs. After you upgrade, test any custom transport or connection configuration, confidential-client authentication, and subscriptions that your application uses.

### Ontology identifiers at runtime

The generated `FoundryClient` and `BetaFoundryClient` use the Ontology resource identifier (RID) recorded during SDK generation. If you previously called `.ontologyApiName(...)` to select the same Ontology you generated the SDK for, remove the override.

If you use the generated SDK with another Ontology, including an Ontology on a different Foundry instance, replace `.ontologyApiName(...)` with `.ontologyRid(...)` and supply the target Ontology's RID.

```java
FoundryClient client = FoundryClient.builder()
        .auth(auth)
        .connectionConfig(connectionConfig)
        .ontologyRid("ri.ontology.main.ontology.<uuid>")
        .build();
```

To find the RID, select the target Ontology in Ontology Manager, then open **Ontology configuration** and copy the RID from **Ontology metadata**. For SDK generation, the `javaOsdk.ontologyIdentifier` build setting and CLI `--ontology` option still accept an API name or RID.

### Configure a custom trust manager

If your JVM application calls `FoundryConnectionConfig.builder().trustStore(path)`, load the same trust-store file into an `X509TrustManager` and pass it to `.trustManager(...)`. Add `com.palantir.conjure.java.runtime:keystores` as a compile dependency to use the helper in this example.

```java
import com.palantir.conjure.java.api.config.ssl.SslConfiguration;
import com.palantir.conjure.java.config.ssl.SslSocketFactories;
import com.palantir.osdk.api.FoundryConnectionConfig;
import java.nio.file.Path;
import javax.net.ssl.X509TrustManager;

Path trustStorePath = Path.of("path/to/trust-store.pem");
X509TrustManager trustManager =
        SslSocketFactories.createX509TrustManager(SslConfiguration.of(trustStorePath));

FoundryConnectionConfig connectionConfig = FoundryConnectionConfig.builder()
        .foundryUri("https://example.palantirfoundry.com")
        .trustManager(trustManager)
        .build();
```

The supplied manager determines which server certificates the OSDK trusts for HTTPS requests, including OAuth, and for WebSocket subscriptions. Omit `.trustManager(...)` to use the default JVM trust configuration. If you also migrate a separate Java Platform SDK client from `.trustStore(...)`, set the manager on that client's own connection configuration.

For SDK generation, continue passing the trust-store path through the `javaOsdk.truststorePath` build setting or CLI `--trust-store-path` option.

### Filter, order, and aggregate by property

Java OSDK 2.x generates `FilterableProperty`, `OrderableProperty`, and `AggregatableProperty` on the object or interface type. Migrate references to standalone filter and ordering classes and to the generated `Property` class used in aggregations.

#### Java OSDK 1.x

```java
var filter = AircraftFilter.manufactureDate().lt(date);
var ordering = AircraftOrdering.AIRCRAFT_ID_DESC;
var aggregationProperty = Aircraft.Property.aircraftId();
```

#### Java OSDK 2.x

```java
var filter = Aircraft.FilterableProperty.manufactureDate().lt(date);
var ordering = Aircraft.OrderableProperty.aircraftId().desc();
var aggregationProperty = Aircraft.AggregatableProperty.aircraftId();
```

Use `.asc()` or `.desc()` to set the sort direction. Aggregations still use specialized types such as `NumericProperty`, `DateProperty`, and `TimestampProperty`.

### Ontology-defined derived properties

Java OSDK 1.x explicitly requests ontology-defined derived properties. In 2.x, the server determines whether to load them when you omit the option. To preserve the 1.x behavior, set `loadOntologyDefinedDerivedProperties(true)` on your fetch request.

```java
FetchRequest request = FetchRequest.builder()
        .loadOntologyDefinedDerivedProperties(true)
        .build();

Aircraft aircraft = client.ontology().objects().Aircraft().fetch(aircraftId, request).orElseThrow();
```

Set the option to `false` to skip loading these properties. The option is available on `FetchRequest` and `FetchPageRequest` for object and interface reads, including paged, streamed, and load-level reads.

### Public response types

Java OSDK 2.x replaces underlying API model types with OSDK types, reducing the coupling between your application and the underlying transport. Code that only calls OSDK accessors may continue to compile after regeneration.

Update explicit type declarations, imports, mocks, and fixtures to use the Java OSDK 2.x types:

| Value | Java OSDK 1.x | Java OSDK 2.x |
| --- | --- | --- |
| Aggregation accuracy | `com.palantir.foundry.api.ontologies.AggregationAccuracy` | `com.palantir.osdk.api.aggregations.AggregationAccuracy` |
| Aggregation item | `AggregateObjectsResponseItemV2` | `AggregationResponseItem` |
| Aggregation compute usage | `Optional<ComputeSeconds>` | `Optional<Double>` |
| Object set RID | `com.palantir.foundry.api.ontologies.ObjectSetRid` | `com.palantir.osdk.api.objectset.ObjectSetRid` |
| Media read token | `com.palantir.foundry.api.core.MediaItemReadToken` | `com.palantir.osdk.api.media.MediaReadToken` |

### Removed deprecated APIs

Java OSDK 2.x removes APIs deprecated in 1.x. Replace the following usages when migrating:

| Java OSDK 1.x | Java OSDK 2.x | Required change |
| --- | --- | --- |
| `hydrateFromRid()` | `hydrateFromObjectRids()` | Rename the method; input and output types are unchanged. |
| Property-specific upload methods, such as `uploadMovie()` | `client.ontology().media().uploadMedia()` | Associate the uploaded media with an object through an action before it expires. |
| `getActionEdits()` on batch action responses | `getBatchActionEdits()` | Update code that inspects the result and nested edit types. |

### Media uploads

Replace generated property-specific upload methods with the Ontology media namespace.

#### Java OSDK 1.x

```java
Media media = client.ontology()
        .objects()
        .Aircraft()
        .uploadMovie(request);
```

#### Java OSDK 2.x

```java
Media media = client.ontology()
        .media()
        .uploadMedia(request);
```

Both methods accept `UploadMediaRequest` and return `Media`. In 2.x, the uploaded media is ephemeral until an action associates it with an object. Apply the action before the media expires.

### Batch action edits

On batch action responses, `getBatchActionEdits()` returns a batch-specific result. Update code that inspects the returned edits, including nested edit types:

```java
response.getBatchActionEdits().ifPresent(result -> {
    result.getObjectEdits().ifPresent(objectEdits -> {
        objectEdits.getEdits();
        objectEdits.getAddedObjectCount();
        objectEdits.getModifiedObjectsCount();
    });

    result.getObjectTypeEdits().ifPresent(objectTypeEdits ->
            objectTypeEdits.getEditedObjectTypes());
});
```

Single-action responses continue to use `getActionEdits()`.

## Use new capabilities

Once you have migrated your application, you can use the following generated APIs where your Ontology supports them.

### Property selection

Use `.select(...)` with the generated `SelectableProperty` references for the object or interface you are querying. Use `FetchRequest` for single-object and streaming reads, and `FetchPageRequest` for paged reads. When migrating an existing `FetchRequest`, remove its type argument from both the declaration and the builder call.

The following example loads an aircraft's manufacture date and flight location.

```java
FetchRequest request = FetchRequest.builder()
        .select(Aircraft.SelectableProperty.manufactureDate(), Aircraft.SelectableProperty.flightLocation())
        .build();

Aircraft aircraft = client.ontology().objects().Aircraft().fetch(aircraftId, request).orElseThrow();
```

The SDK also loads the object's primary key. Getters for other unselected properties return `Optional.empty()`. Omit `.select(...)` to use the default fetch behavior.

### Interface object sets and subscriptions

Access generated interface object sets through `client.ontology().interfaces()`:

```java
client.ontology()
        .interfaces()
        .Vehicle()
        .fetchStream();
```

Object and interface object sets support `narrowToType()` and subscriptions. For example, narrow a `Worker` interface object set to the `Employee` object type and subscribe to changes in that set.

```java
EmployeeObjectSet employees = client.ontology()
        .interfaces()
        .Worker()
        .narrowToType(Employee.class);

ObjectSetSubscription subscription = employees.subscribe(
        ObjectSetSubscribeRequest.<Employee>builder()
                .onChange(update -> handleUpdate(update.getObject()))
                .build());
```

Subscription callbacks run on a background thread. Use thread-safe code in the callback, and call `subscription.unsubscribe()` when your application no longer needs updates.

### Media queries

Java OSDK 2.x generates queries with media inputs and outputs. For example, pass an existing `Media` value to a query and read the returned `Media` value from the response.

```java
MediaInputOutputQueryResponse response = client.ontology()
        .queries()
        .mediaInputOutput()
        .execute(MediaInputOutputQueryRequest.builder()
                .media(media)
                .build());
Media result = response.getReturnValue();
```

### Reducers and load-level views

:::callout{theme="neutral" title="Beta"}
Reducer and load-level views are in the [beta](/docs/foundry/platform-overview/development-life-cycle/#beta) phase. Enable Java beta features in **SDK settings** before generating your SDK to use these views.
:::

Some Ontology array properties define reducers, and some struct properties define a main value. Java OSDK 2.x generates typed object set views that request these transformations and reflect the resulting property shapes in the returned Java type:

| Object set view | Transformation | Returned type in this example |
| --- | --- | --- |
| Default | Arrays and structs retain their declared shapes. | `LoadLevelObject` |
| `.mainValue()` | Extract configured struct main values. | `LoadLevelObject.MainValue` |
| `.reduced()` | Apply configured array reducers. | `LoadLevelObject.Reduced` |
| `.reducedMainValue()` | Apply array reducers, then extract configured struct main values. | `LoadLevelObject.ReducedMainValue` |

For example, the default view returns a reducible array as a list, while the reduced view returns the selected element:

```java
LoadLevelObject raw = client.ontology()
        .objects()
        .LoadLevelObject()
        .fetch(1)
        .orElseThrow();
List<String> values = raw.reducibleStringArray().orElseThrow();

LoadLevelObject.Reduced reduced = client.ontology()
        .objects()
        .LoadLevelObject()
        .reduced()
        .fetch(1)
        .orElseThrow();
String value = reduced.reducibleStringArray().orElseThrow();
```

These views also support paged and streaming reads. They are generated only when an object type has properties whose shapes are affected by the corresponding load level. A view applies its load level to every property for which the Ontology defines the relevant reducer or main value; other properties retain their declared shapes.
