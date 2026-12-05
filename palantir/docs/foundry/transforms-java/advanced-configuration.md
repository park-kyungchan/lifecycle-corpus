---
title: "Documentation | Basic transforms > Advanced configuration"
source_url: "https://www.palantir.com/docs/foundry/transforms-java/advanced-configuration/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Advanced configuration

This section describes how advanced configuration options can be used in Java transforms.

## Maximum build duration

It may be desirable to limit the run duration of a job to ensure data freshness or to limit costs. For example, if a job is interacting with an external service and becomes unresponsive, it is useful to have a limit on its run duration, as it may not complete.
In Code Repositories, you can limit job duration by using the `MaxAllowedDuration` and `Compute` decorators, as shown below:

```java
package myproject.datasets;

import com.palantir.transforms.lang.java.api.*;
import java.time.Duration;
import org.apache.spark.sql.Dataset;
import org.apache.spark.sql.Row;

public final class FilterTransform {

   @MaxAllowedDuration(value = "PT2H")
   @Compute
   public void myComputeFunction(
           @Input("/examples/students_hair_eye_color") FoundryInput myInput,
           @Output("/examples/students_hair_eye_color_filtered") FoundryOutput myOutput) {
       Dataset<Row> inputDf = myInput.asDataFrame().read();
       myOutput.getDataFrameWriter(inputDf.filter("eye = 'Brown'")).write();
   }
}
```

:::callout{theme="neutral"}
Despite the `MaxAllowedDuration` taking a `Duration` value, the job is polled every 5 minutes, so a value of `PT3M` (in ISO 8601 format) will cancel at 5 minutes, and a value of `PT7M` will cancel at 10 minutes, and so on.
:::
