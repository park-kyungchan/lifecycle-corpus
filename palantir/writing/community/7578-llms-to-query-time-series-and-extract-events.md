---
title: "LLMs to query time-series and extract Events"
source_url: "https://community.palantir.com/t/7578"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-11-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fa81e7558e7c6a89bb13cf2a0dd5891128b1f5420d636b18637bb268e7cf98f9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# LLMs to query time-series and extract Events

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-11-26T15:30:29.562Z updated=2026-11-26T15:30:29.562Z -->

I have time-series data coming from Sensors. I want to be able to extract and explain “events” in those time-series.

Simple events could be explained by more static approaches (sensor down, etc.) but some are pretty tricky to identify. LLMs could be a way to identify more tricky patterns (low increase/decrease, sudden variability, etc.)

How can I apply LLMs on time-series data and detect/extract events from it ?

I know AIP Analyst is able to do it very well, but I want to be able to programmatically trigger the evaluation.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-11-26T15:30:33.335Z updated=2026-11-26T15:37:04.732Z -->

This is possible and needs to give one Python or TS v2 function to the AIP tooling of your choice to be able to query the time-series.

For instance, we can create 2 tools:

- summarize_series: to give an overview of a bounded time-window, with full-window statistics and bucketed summaries.

- detect_intervals: to locate when a threshold condition holds, with minimum duration and optional trailing smoothing.

Below are code samples in Python and TSv2 (LLM-generated, but tested).

Those tools can be provided to an AIP Logic to let it query the time-series.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/9f2031054de0d1426e330165b15dfd2d416d6ee5_2_690x120.png)image1021×178 6.43 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/9f2031054de0d1426e330165b15dfd2d416d6ee5.png)

```
"""Bounded, read-only TSP tools. JSON output schema matches the TSv2 tools."""
import json
import math
from collections import deque
from datetime import datetime, timedelta, timezone
from functions.api import Double, Integer, UserFacingError, function
from ontology_sdk.ontology.objects import MyObjectWithTSP

MAX_POINTS = 5000
MAX_BUCKETS = 200
MAX_INTERVALS = 200
STEP = 300

def _iso(t: float) -> str:
    return datetime.fromtimestamp(t, timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")

def _validate(sensor, start, end, smoothing_seconds):
    if start.tzinfo is None or end.tzinfo is None:
        raise UserFacingError("start and end must include a timezone")
    a, b = start.timestamp(), end.timestamp()
    if not 0 < b - a <= 14 * 86400:
        raise UserFacingError("Window must be positive and at most 14 days")
    if sensor.sample_interval_seconds != STEP:
        raise UserFacingError("This tool supports only the demo's 300-second sampling")
    if not isinstance(smoothing_seconds, int) or not 0 <= smoothing_seconds <= 3600:
        raise UserFacingError("smoothing_seconds must be an integer from 0 to 3600")
    if sensor.readings is None:
        raise UserFacingError("Sensor has no readings TSP configured")
    return a, b

def _load(sensor, start, end, smoothing_seconds):
    a, b = _validate(sensor, start, end, smoothing_seconds)
    # Range filtering is pushed to the TSP backend. At this cadence, 14 days is 4032 points.
    loaded = sensor.readings.query(start=start, end=end).all()
    if len(loaded) > MAX_POINTS:
        raise UserFacingError("Point cap exceeded; narrow the window")
    points = sorted((p.time.timestamp(), float(p.value)) for p in loaded
                    if a <= p.time.timestamp() < b and p.value is not None and math.isfinite(float(p.value)))
    if len({t for t, _ in points}) != len(points):
        raise UserFacingError("Duplicate timestamps in series")
    history = deque()
    result = []
    previous = None
    for t, value in points:
        if previous is not None and t - previous > STEP * 1.5:
            history.clear()
        history.append((t, value))
        if smoothing_seconds:
            while history and history[0][0] <= t - smoothing_seconds:
                history.popleft()
            value = sum(v for _, v in history) / len(history)
        else:
            history.clear()
        result.append((t, value))
        previous = t
    return a, b, result

def _context(sensor, a, b, count):
    expected = math.ceil(b / STEP) - math.ceil(a / STEP)
    return {"sensor_id": sensor.sensor_id, "asset_id": sensor.asset_id, "metric": sensor.metric,
            "unit": sensor.unit, "reference_normal_low": sensor.reference_normal_low,
            "reference_normal_high": sensor.reference_normal_high,
            "start": _iso(a), "end": _iso(b), "sample_interval_seconds": STEP,
            "count": count, "expected_count": expected, "missing_count": max(0, expected - count),
            "semantics": "[start,end); sample held for at most 300s; gaps break runs; bands are illustrative"}

@function(api_name="pythonSummarizeSensorSeries")
def summarize_series(sensor: MyObjectWithTSP, start: datetime, end: datetime,
                     bucket_count: Integer = 50, smoothing_seconds: Integer = 0) -> str:
    """Read this sensor's readings TSP; return exact statistics, missingness and equal-width buckets as JSON.
    Start with 50 buckets. Never estimate statistics from bucket means. Maximum window: 14 days.
    Smoothing is a trailing (t-window,t] mean, reset after gaps; 0 disables it.
    """
    if not isinstance(bucket_count, int) or not 1 <= bucket_count <= MAX_BUCKETS:
        raise UserFacingError("bucket_count must be an integer from 1 to 200")
    a, b, points = _load(sensor, start, end, smoothing_seconds)
    result = _context(sensor, a, b, len(points))
    values = [v for _, v in points]
    mean = sum(values) / len(values) if values else None
    longest = run = 0.0
    previous = None
    for t, v in points:
        if previous is not None and t - previous[0] <= STEP * 1.5 and v == previous[1]:
            run += min(STEP, b - t)
        else:
            run = min(STEP, b - t)
        longest = max(longest, run)
        previous = (t, v)
    result.update({"mean": mean, "min": min(values) if values else None,
                   "max": max(values) if values else None,
                   "std": math.sqrt(sum((v - mean) ** 2 for v in values) / len(values)) if values else None,
                   "first": values[0] if values else None, "last": values[-1] if values else None,
                   "longest_constant_run_seconds": longest, "smoothing_seconds": smoothing_seconds})
    grouped = [[] for _ in range(bucket_count)]
    for t, v in points:
        index = min(bucket_count - 1, int((t - a) * bucket_count / (b - a)))
        grouped[index].append(v)
    result["buckets"] = [{"start": _iso(a + i * (b - a) / bucket_count),
                          "end": _iso(a + (i + 1) * (b - a) / bucket_count),
                          "count": len(vs), "mean": sum(vs) / len(vs) if vs else None,
                          "min": min(vs) if vs else None, "max": max(vs) if vs else None}
                         for i, vs in enumerate(grouped)]
    return json.dumps(result, allow_nan=False, separators=(",", ":"))

@function(api_name="pythonDetectSensorIntervals")
def detect_intervals(sensor: MyObjectWithTSP, start: datetime, end: datetime,
                     operator: str, threshold: Double, min_duration_seconds: Integer = 0,
                     smoothing_seconds: Integer = 0) -> str:
    """Return threshold intervals as JSON; operators >, >=, <, <=. Includes exact start/end, peak and mean.
    Five-minute samples support [timestamp,timestamp+300s); gaps break intervals. End is exclusive.
    Uses at most 200 intervals and explicitly reports truncation. Durations use seconds.
    """
    ops = {">": lambda x: x > threshold, ">=": lambda x: x >= threshold,
           "<": lambda x: x < threshold, "<=": lambda x: x <= threshold}
    if operator not in ops or not math.isfinite(threshold):
        raise UserFacingError("Use operator >, >=, <, <= and a finite threshold")
    if not isinstance(min_duration_seconds, int) or not 0 <= min_duration_seconds <= 14 * 86400:
        raise UserFacingError("min_duration_seconds must be an integer from 0 to 1209600")
    a, b, points = _load(sensor, start, end, smoothing_seconds)
    intervals, run = [], []

    def flush():
        if not run:
            return
        finish = min(b, run[-1][0] + STEP)
        duration = finish - run[0][0]
        if duration >= min_duration_seconds:
            vs = [v for _, v in run]
            intervals.append({"start": _iso(run[0][0]), "end": _iso(finish),
                              "duration_seconds": duration,
                              "peak": max(vs) if operator.startswith(">") else min(vs),
                              "mean": sum(vs) / len(vs), "count": len(vs)})
        run.clear()

    for t, v in points:
        if run and t - run[-1][0] > STEP * 1.5:
            flush()
        if ops[operator](v):
            run.append((t, v))
        else:
            flush()
    flush()
    result = _context(sensor, a, b, len(points))
    result.update({"operator": operator, "threshold": threshold,
                   "smoothing_seconds": smoothing_seconds,
                   "min_duration_seconds": min_duration_seconds,
                   "total_interval_count": len(intervals), "truncated": len(intervals) > MAX_INTERVALS,
                   "intervals": intervals[:MAX_INTERVALS]})
    return json.dumps(result, allow_nan=False, separators=(",", ":"))

```

Equivalent in TSv2

```
import { Osdk } from "@osdk/client";
import { Double, Integer, TimestampISOString, UserFacingError } from "@osdk/functions";
import { MyObjectWithTSP } from "@ontology/sdk";
import { context, findIntervals, loadPoints, MAX_INTERVALS } from "../timeseriesTools.js";

export const config = { apiName: "tsv2DetectSensorIntervals" };

/**
 * Return threshold intervals from the readings TSP as JSON. Operators >, >=, <, <=.
 * Five-minute samples support [timestamp,timestamp+300s); gaps break intervals; end is exclusive.
 * Maximum 14 days, 5000 points, 200 returned intervals (truncation explicitly reported).
 * Smoothing is a trailing (t-window,t] mean reset after gaps, in seconds; 0 disables it.
 */
export default async function detectIntervals(
  sensor: Osdk.Instance<MyObjectWithTSP>, start: TimestampISOString, end: TimestampISOString,
  operator: string, threshold: Double, min_duration_seconds: Integer = 0,
  smoothing_seconds: Integer = 0,
): Promise<string> {
  if (![">", ">=", "<", "<="].includes(operator) || !Number.isFinite(threshold)) {
    throw new UserFacingError("Use operator >, >=, <, <= and a finite threshold");
  }
  if (!Number.isInteger(min_duration_seconds) || min_duration_seconds < 0 || min_duration_seconds > 14 * 86400) {
    throw new UserFacingError("min_duration_seconds must be an integer from 0 to 1209600");
  }
  const { a, b, points } = await loadPoints(sensor, start, end, smoothing_seconds);
  const intervals = findIntervals(points, b, operator, threshold, min_duration_seconds);
  return JSON.stringify({ ...context(sensor, a, b, points.length), operator, threshold,
    smoothing_seconds, min_duration_seconds, total_interval_count: intervals.length,
    truncated: intervals.length > MAX_INTERVALS, intervals: intervals.slice(0, MAX_INTERVALS) });
}

```

```
import { Osdk } from "@osdk/client";
import { Integer, TimestampISOString, UserFacingError } from "@osdk/functions";
import { MyObjectWithTSP } from "@ontology/sdk";
import { context, iso, loadPoints, mean, Point, STEP } from "../timeseriesTools.js";

export const config = { apiName: "tsv2SummarizeSensorSeries" };

/**
 * Read this sensor's readings TSP; return exact statistics, missingness and equal-width buckets as JSON.
 * Start with 50 buckets; never estimate full-window statistics from bucket means.
 * Maximum 14 days, 5000 points, 200 buckets; smoothing is a trailing (t-window,t] mean reset after gaps.
 */
export default async function summarizeSeries(
  sensor: Osdk.Instance<MyObjectWithTSP>, start: TimestampISOString, end: TimestampISOString,
  bucket_count: Integer = 50, smoothing_seconds: Integer = 0,
): Promise<string> {
  if (!Number.isInteger(bucket_count) || bucket_count < 1 || bucket_count > 200) {
    throw new UserFacingError("bucket_count must be an integer from 1 to 200");
  }
  const { a, b, points } = await loadPoints(sensor, start, end, smoothing_seconds);
  const values = points.map((p) => p.value);
  const average = values.length ? mean(values) : null;
  let longest = 0;
  let run = 0;
  let previous: Point | undefined;
  points.forEach((p) => {
    const support = Math.min(STEP, b - p.time);
    if (previous && p.time - previous.time <= STEP * 1.5 && p.value === previous.value) run += support;
    else run = support;
    longest = Math.max(longest, run);
    previous = p;
  });
  const grouped: number[][] = Array.from({ length: bucket_count }, () => []);
  points.forEach((p) => {
    const index = Math.min(bucket_count - 1, Math.floor((p.time - a) * bucket_count / (b - a)));
    grouped[index]?.push(p.value);
  });
  const buckets = grouped.map((vs, i) => ({
    start: iso(a + i * (b - a) / bucket_count), end: iso(a + (i + 1) * (b - a) / bucket_count),
    count: vs.length, mean: vs.length ? mean(vs) : null,
    min: vs.length ? Math.min(...vs) : null, max: vs.length ? Math.max(...vs) : null,
  }));
  return JSON.stringify({ ...context(sensor, a, b, points.length), mean: average,
    min: values.length ? Math.min(...values) : null, max: values.length ? Math.max(...values) : null,
    std: average === null ? null : Math.sqrt(mean(values.map((v) => (v - average) ** 2))),
    first: values[0] ?? null, last: values[values.length - 1] ?? null,
    longest_constant_run_seconds: longest, smoothing_seconds, buckets });
}

```

With additional action/AIP Logic wrapper/Workshop to interact with the time-series stored, it is possible to use the AIP Logics to find events on the time-series and save them in a dedicated object, and so to flag those events on the time-series itself.

  

The overall design can look like this

[![LLM time-series event extraction — linked reference architecture (2)](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/ccb482395b66ad8ed5157714c0f88377a23278d8_2_690x143.jpeg)LLM time-series event extraction — linked reference architecture (2)1920×399 72 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/ccb482395b66ad8ed5157714c0f88377a23278d8.jpeg)
