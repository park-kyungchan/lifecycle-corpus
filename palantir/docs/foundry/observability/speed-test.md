---
title: "Documentation | Observability > Speed Test"
source_url: "https://www.palantir.com/docs/foundry/observability/speed-test/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Speed Test

Speed Test helps you check the connection between your browser and your Foundry enrollment as well as test browser performance and WebSocket traffic.

Speed Test may not be available in your enrollment. Contact Palantir Support for more information.

![The Network Speed Test tab shows latency, jitter, download, and upload results for an HTTP/2 connection.](/docs/resources/foundry/observability/speed-test-overview.png)

To open Speed Test, navigate to `https://<FOUNDRY_URL>/speedtest` on your enrollment.

## Run a network speed test

Follow the instructions below to run a network speed test:

1. Select the **Network Speed Test** tab.
2. Select **Start**.
3. Review latency and jitter in milliseconds, and download and upload rates in megabits per second.

**Latency** is the time it takes to receive a response. **Jitter** shows how much latency changes between requests. **Download** and **Upload** show transfer rates between your browser and the enrollment. Additionally, the **Network Speed Test** tab displays the connection protocol.

Select the history icon in the top-right corner of your screen to open the **Test Result History** modal and compare past network results from the same browser. Past results remain in the browser's local storage.

![The Test Result History modal lists past latency, jitter, download, and upload results by time.](/docs/resources/foundry/observability/speed-test-result-history.png)

## Run a browser benchmark test

Select **Browser Benchmarks > Run Benchmarks** to check processor, memory, and graphics performance on your device.

![The Browser Benchmarks tab is shown before and after a run, with an overall performance score and results for each CPU, memory, and graphics benchmark.](/docs/resources/foundry/observability/browser-benchmark-test.png)

## Run a WebSocket test

Select **WebSocket Tests > Run** to check connection capacity, latency, throughput, and response time across message sizes. Set **Max connections** before you start, if needed.

![The WebSocket Tests tab is shown before and after a run, with connection capacity, latency, throughput, and message size ramp results.](/docs/resources/foundry/observability/websocket-tests.png)

Results reflect your browser, device, and current network conditions.
