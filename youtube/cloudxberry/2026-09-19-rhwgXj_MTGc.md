---
title: "OpenTelemetry Finally Makes Sense After This Video"
channel: "Cloud X Berry"
video_id: "rhwgXj_MTGc"
url: "https://www.youtube.com/watch?v=rhwgXj_MTGc"
upload_date: "2026-09-19"
duration: "4:42"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# OpenTelemetry Finally Makes Sense After This Video

[00:00] When you build an application, you usually need some way to understand what is happening inside it. You might want to track errors, monitor performance, collect logs, or follow a request as it moves through multiple services. All of that information is called telemetry data. And when we talk about observability, the three main types of telemetry data are metrics, logs, and traces. Metrics are numerical measurements collected over time. They can tell you things like CPU usage, memory usage, request rate, error rate,

[00:30] or how long your API is taking to respond. Logs give you more detailed information about specific events. For example, a log might tell you that a database connection timed out, or that a service failed while processing a request. And traces show you the journey of a request through your application. If one request passes through an API gateway, a catalog service, a cart service, and finally a database, a trace can help you follow that entire path and see how long each step took. Together,

[01:01] metrics, logs, and traces help you understand how your application is behaving. But this raises an important question. How do we actually collect all of this data from our applications and send it to the tools where we want to analyze it? And that's where OpenTelemetry comes in. OpenTelemetry, often called OTEL, is an open source observability framework that provides a standard way to generate, collect, and export telemetry data. That telemetry data includes traces, metrics, and logs. But to understand why OpenTelemetry is useful, let's look at a common problem.

[01:33] Suppose you have a retail application made up of multiple microservices. You have a catalog service, a cart service, a checkout service, and an order service. You want to collect metrics from all of these services, capture their logs, and trace requests as they move from one service to another. One approach would be to use a specific observability vendor's SDK or client library directly inside each application. That works perfectly fine at first. But now, suppose that a year later your organization decides to move

[02:04] to a different observability platform. Maybe the new platform is cheaper. Maybe it provides better features. Or maybe your organization has decided to standardize on a different vendor. Now you have a problem. If all of your applications are using the original vendor's SDK, moving to another platform could mean changing code across every service. If you have a few applications, that's manageable. But what if you have 50 microservices or 100? Now, switching observability platforms could mean changing, testing, and redeploying a

[02:35] large number of applications. Your application has become tightly connected to a particular observability vendor. This is called vendor lock-in. And this is one of the important problems Open Telemetry helps solve. Instead of instrumenting your application specifically for one observability platform, you can use Open Telemetry APIs and SDKs. Your applications then generate telemetry data using a common standard rather than being tightly coupled to one particular vendor. But generating the data is only the first step. You still need to collect it and send it

[03:06] somewhere. And this is where the Open Telemetry Collector comes in. Think of the Collector as a component that sits between your applications and your observability platforms. Your applications generate telemetry data, and the Collector receives that data. It can then process the data and send it to one or more destinations. The component responsible for sending the data to a particular destination is called an exporter. For example, your application might generate telemetry using Open Telemetry. The Collector

[03:36] receives that telemetry, and an exporter sends it to your chosen observability platform. You can also configure Open Telemetry to send telemetry data to multiple destinations. This can be useful when you're migrating from one platform to another. You could temporarily send the same telemetry data to both platforms, verify everything is working correctly, and then eventually move completely to the new one. The basic flow is simple. Your application generates telemetry data using the OpenTelemetry SDK. That data can be sent to the OpenTelemetry

[04:07] Collector, which then uses exporters to send it to your chosen observability platforms. Depending on your architecture, the exact setup can be different, and you may not always need every component in exactly the same way. But, this is the core mental model. So, that's really the simplest way to think about OpenTelemetry. It provides a common standard for generating, collecting, and exporting telemetry data, such as traces, metrics, and logs. This allows your applications to remain less tightly coupled to a specific observability vendor, while giving you

[04:39] the flexibility to choose where that data goes.
