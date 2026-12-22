---
title: "A first production launch is prepared as API drafts, then saved and submitted in the Play Console"
author: Quinn
date: 2026-12-22
branch: main
cost: { minutes: 30, tokens: 204946 }
id: l-93a43e21
scope: repo
status: active
src: agent
---

## Decided
For an app Play still treats as a draft app, set production and wear:production to draft through the API with notes. Then in the Console open each draft release, go to Preview, and Save. Only after both are saved does Publishing overview offer the Submit button. After submission the API reads both tracks as completed.

## Tried and ruled out
Status completed on production fails validation: "Only releases with status draft may be created on draft app."
Clicking Console buttons that open a dialog or side form from a background Vivaldi tab reports a click but nothing opens. Make the tab active first, then click.

## Watch out
Adding a purchase to an app makes earlier content rating answers wrong. Redo the questionnaire before submitting; it asks for agreement to the IARC terms, so get the operator's OK. Digital goods = Yes raised Brazil to 14+ and left the other ratings unchanged.
The Wear OS form factor row showing "Opt-out" means the app is already opted in. Do not click it.

In the code: PlayClient.set_track_release(status="draft"); Console path tracks/production, menu "Wear OS only" for the watch track.
