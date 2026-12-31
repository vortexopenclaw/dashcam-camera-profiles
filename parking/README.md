# Parking-mode power comparison

Browse the [public comparison](https://vortexopenclaw.github.io/dashcam-camera-profiles/parking-mode.html). Download the [JSON](../docs/data/parking-measurements.json) or [CSV](../docs/data/parking-measurements.csv) for independent analysis.

## What one row means

A row is one reported measurement for a specific camera, firmware, connected/active camera configuration, parking mode, and operating state. It is not a universal product specification. Testers remain separate: Vortex Radar, rcg530, and manufacturer VIOFO-Support are not interchangeable sources. Firmware left blank by the tester remains unknown. Older firmware is not discarded simply because newer firmware exists.

The comparison records source-reported watts and milliamps separately. It never overwrites a reported watt figure with a recomputation. If only current and an explicitly stated supply voltage are available, a derived watt figure is labeled in the notes. Unknown voltage is not assumed to be 12 V or 12.6 V. Current alone cannot establish which camera consumes less power when measurement voltages differ.

Vortex Radar's sheet has a column named **Parking Voltage**. Its meaning as test-supply voltage versus a parking-related setting isn't established for every row. Values stay in `reported_parking_voltage_v` rather than being silently used for conversions. The user-provided idle-current comparison chart independently confirms **12.4 V** for eight matching low-power measurements, recorded in `voltage_v` with `voltage_source`. Its accompanying wakeup chart describes seven timings as **impact detection to start of recording**. Those retain `reported_startup_seconds`, with `reported_startup_method` and `reported_startup_source`. This wording doesn't establish physical-impact-to-first-saved-frame timing or camera scope, so those values aren't moved into `wake_seconds`. Other rows keep their original unknown voltage and timing context.

Reported minimum/maximum values stay together as one range, with `current_ma_min`/`current_ma_max` or `power_w_min`/`power_w_max`. In the chart builder, filled bars extend from zero to the upper endpoint, with a lighter minimum–maximum band and exact endcaps. The range label retains both endpoints; neither endpoint nor an invented midpoint is presented as an average. Zero results use a dot at the baseline rather than a fabricated positive bar. When a source supplies both an average and extrema, `measurement_statistic: average` retains the average in the scalar field and the full observed range in the endpoint fields.

The [owner-confirmed rcg530 T340 1.0_261023T2 chart evidence](../docs/data/t340-1.0_261023T2-rcg530-evidence.json) retains all 12 source rows, video observations and distinct cold-start, ACC, LPID and mode-transition timings. Only its six active parking rows enter the comparison. Its four driving/Wi-Fi rows and two shutdown/accessory baselines remain evidence, not parking modes. The source's T140 shutdown label is retained literally with an owner-confirmed T340 correction. No public original post URL or test date is established; the sanitized evidence dossier is the citation, not an unrelated forum post. Trusted source-reported recording start 1.76–1.85 seconds after impact event is included in the canonical `reported_startup_seconds_min`/`reported_startup_seconds_max` fields and low-power wakeup-time (`delay`) charts. The scalar remains null: no measured average was supplied. `reported_startup_method` preserves the source-reported impact-event endpoint; `wake_seconds` stays null because independently verified physical-impact-to-first-saved-frame timing is not established. Both day/night LPID monitoring power rows reference one `reported_startup_timing_group` and the same range, not independently timed day/night tests. Lack of independent method reconstruction does not exclude trusted source-reported timing. ACC-on 8.17–8.20 seconds remains separate evidence.

The 2026-11-24 rcg530 refresh adds separate cohorts from public posts: T330 3CH and T340 4CH on unreleased firmware v1.0_261030 (32 rows each: eight modes, all cameras versus interior Only On While Driving, day and night), a limited A229 Ultra suite on production V1.2_260813 / 4K_V1.1_260126 (eight low-bitrate and 10 fps time-lapse rows), and the E1 Pro S AOV Collision Detection 2 SPF row. T330/T340 values come from the average-power column of the tester's runtime-estimate charts; runtime estimates are excluded. Night rows keep IR unknown because the charts do not label IR per row. A900 Ultra and E1 Pro S chart links now point to the refreshed attachments; their values are unchanged. Video bitrate charts for the A900 Ultra (FW v1.3.88ww, later than its power tests), T330, T340 and A229 Ultra are transcribed in [rcg530-20261124-video-evidence.json](../docs/data/rcg530-20261124-video-evidence.json).

The [owner Z100 Master power evidence](../docs/data/ddpai-z100-master-power-evidence.json) retains four owner-chat current readings at 12.6 V, no cloud, through the DC009 hardwire cable. Driving is explicitly 2CH front/telephoto and stays outside parking comparisons; the three parking readings retain ongoing timelapse, collision monitoring, and triggered event recording separately. Watts are derived from the stated voltage and current, not independently reported. Collision idle is 52 mA / 0.6552 W, not the earlier relayed 135 mW / 0.135 W claim, whose equivalent test conditions are unknown. No wake/start timing, firmware, HDR, capture FPS/SPF, lighting, or exact meter hardware is inferred. Historical client-only custom claim links are unchanged.

The [separate owner 4CH Z100 Master power evidence](../docs/data/ddpai-z100-master-4ch-power-evidence.json) records installed front/telephoto/rear/cabin, 12.6 V, cloud off and the same DC009 cable: driving 964 mA / 12.1464 W derived (evidence only), timelapse 632 mA / 7.9632 W derived (one parking row). Both collision states were explicitly pending/null in that earlier test, not zero. Rear firmware 9.0.0.17 applies only to rear; other component and main-unit firmware remain unknown. Rear 4K and cabin 3K are owner-declared; promised card scans have not yet arrived for this cohort. No earlier 2CH data or video measurements are relabeled.

The [later post-update owner 4CH collision evidence](../docs/data/ddpai-z100-master-4ch-post-update-power-evidence.json) separately adds **44 mA / 0.5544 W derived idle monitoring** and **935 mA / 11.781 W derived event recording**, at 12.6 V with MINI3X connected and the same DC009 cable. Main firmware **8.0.0.23** is established by the same owner unit’s UI-log observation plus owner confirmation of no intervening updates, not a version read from these clips or power measurements. Component firmware remains unknown for this cohort. Cloud off is prior setup context, not verified current state. Installed front/telephoto/4K rear/3K cabin does not establish active views per parking state. Startup/wake timings remain null and chart-ineligible. Earlier 964/632 mA 4CH, 2CH, video evidence, and historical custom 135 mW claim remain unchanged; these different cohorts do not establish firmware power reduction or isolated accessory consumption.

The [owner Thinkware U3000 Pro power evidence](../docs/data/thinkware-u3000-pro-power-evidence.json) retains eight bench current readings on firmware 1.00.06 at 12.6 V through the 3-wire hardwire cable: Energy Saving 8 mA idle / 294 mA recording and Radar 13 mA idle / 296 mA recording, Motion & Impact Detection 274 mA idle / 275 mA recording, and Time Lapse 249 mA both idle and after impact. Watts are derived from the stated voltage and current. The setup is 2CH front and rear, with no cabin camera or LTE module connected. rcg530's separate U3000 Pro readings are unchanged.

[Safe Drive Solutions (@SafeDriveSolutions)](https://safedrivesolutions.com/blogs/resources/thinkware-u3000-pro-vs-vueroid-s1-4k-comparison) is credited for 26 current readings from eight of its articles. Two articles establish about 12.5 V: the U3000 Pro and S1-4K comparison states it, and the A329S review's own driving mA and watt pairs work out to it. Watts for those rows are derived. Other rows state no voltage, so watts stay blank unless the source printed a usable figure. Firmware isn't stated. The 70mai 4K A810 reading is marked for review because the same 121 mA figure appears elsewhere for the Vantrue N4 Pro. Its Vueroid S1 review repeats rcg530's measurements, so those aren't added twice.

## Functional categories

Brand names remain visible alongside these cross-brand categories:

- **Impact-triggered standby (`impact-sleep`):** Waits for an impact with reduced camera activity. Includes differing quick-start versus minimum-power options; read the source mode and notes. This does not imply the same wake time or pre-event coverage across products.
- **Buffered event monitoring (`buffered-event`):** Monitors for events while retaining video from before a trigger. Often higher power because imaging/encoding remains active. Buffer duration is separate and may be unknown.
- **Unbuffered event monitoring (`unbuffered-event`):** Event monitoring without an established pre-event buffer. Not automatically equivalent to impact-only sleep.
- **Time-lapse (`time-lapse`):** Ongoing low-frame-rate recording, not idle waiting for an event. Capture frame rate can differ from playback frame rate.
- **Low-bitrate recording (`low-bitrate`):** Ongoing recording with reduced bitrate, not event-only standby.
- **Radar-assisted (`radar`):** Radar-assisted detection/wake behavior. Hardware coverage and buffer behavior vary; power alone cannot establish equivalence.
- **Hybrid (`hybrid`):** Concurrent or staged functions that cannot be represented faithfully by one of the above. Source notes explain the combination.
- **Unclassified (`unknown`):** Available evidence is insufficient to establish functional equivalence. A similar marketing name is not enough.

These are comparison aids, not claims of identical functionality. Impact sensitivity, motion detection coverage, night vision, pre-buffer length, wake latency, active cameras, cellular connectivity, and post-event time awake can all differ.

## Operating state is independent of mode

- `monitoring`: waiting for an event in the stated mode; use a settled standby figure when the source identifies one.
- `event-recording`: after a trigger; secondary to the primary monitoring comparison.
- `time-lapse`: actively recording time-lapse.
- `continuous`: ongoing recording, including low-bitrate parking recording.

Normal driving and powered-off figures are not included. A dormant interior IR emitter is not the same as an unplugged or disabled interior camera. Installed camera count and identified active views are recorded separately; unspecified views are not guessed.

## Evidence and revisions

Every measurement retains its credited source. Public test posts and available full-size charts are linked. Vortex Radar's spreadsheet is private and is credited without publishing its URL. Original test charts remain hosted by their publisher. Preview product photos are manufacturer-owned editorial reference images, with origin URLs in `docs/assets/parking-preview/photos.json`. They aren't included in the measurement data's CC BY 4.0 license, and no image license grant is implied. Extracted factual measurements are shared under this repository's CC BY 4.0 terms with attribution. rcg530 data is included with permission reported by Vortex Radar.

Historical/prototype results remain labeled. Explicit corrections are retained as superseded or explained in source-review notes. Tentative values flagged by the tester remain provisional, excluded from the default comparison. A chart or source that could not be transcribed confidently remains in the source index instead of being filled with guessed data.

Historical discovery covered all discovered pages of 51 rcg530-authored threads and indexed 1,313 unique posts. It is **not an exhaustive search of his account**: member/author history endpoints require login or return access errors, so undiscovered threads and replies may remain.

## Runtime estimates

A low idle power figure is not a measured battery runtime. A calculation using usable watt-hours divided by watts would assume a constant load. Impact-only modes can spend appreciable time awake after triggers; actual runtime also depends on activity, voltage cutoff, battery condition, temperature, and conversion losses. The comparison therefore does not turn idle power into an unconditional runtime promise.

## Maintenance

Canonical files:

- `measurements.json`: source-supported numeric rows.
- `sources.json`: reviewed source index, including duplicates and unresolved charts.
- `metadata.json`: discovery coverage boundary and dataset update date.

Run `python3 scripts/build-parking-data.py` to validate and regenerate the public JSON/CSV, then `python3 scripts/verify-parking.py` and `node scripts/verify-parking-frontend.js`. The Google Sheet is an input, not overwritten by this build. Add new tests as separate rows, preserve attribution and firmware, and use null for unknown values.

For chart renderer changes, run `node scripts/verify-parking-charts.js --browser`, `python3 scripts/verify-parking-picker.py`, and `python3 scripts/verify-parking-bar-rendering.py` (requires Playwright and Chrome). Add `--browser webkit` for WebKit, or `--url https://vortexopenclaw.github.io/dashcam-camera-profiles/parking-charts.html` for live acceptance. The bar-rendering checks cover every eligible metric row, range/zero/invalid browser-only fixtures, exact geometry and highlighting, downloaded SVG/PNG pixels, and mobile scroll reachability. Charts default to full-width auto-height exports; explicit `format=video` links retain 16:9 framing. Mobile previews intentionally scroll horizontally rather than shrinking essential labels to illegible text.
