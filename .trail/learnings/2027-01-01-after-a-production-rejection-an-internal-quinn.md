---
title: "After a production rejection, an internal testing release saved without sending for review still goes live to testers"
author: Quinn
date: 2027-01-01
branch: main
cost: { minutes: 12, tokens: 251611 }
id: l-dc96870d
scope: repo
status: active
src: agent
---

## Decided
When Play refuses an internal testing commit with "Changes cannot be sent for review automatically" after a production rejection, ask the operator, then commit with changes not sent for review. For MedTick 4.2.25 the release lifecycle showed both internal tracks as published right after the commit, with no Send for review step.

## Tried and ruled out
The normal publish path failed with HTTP 400 and committed nothing, although the release touched only internal tracks.

## Watch out
This was seen for internal tracks on one app. Production releases and listing changes saved this way do wait for Send for review in the Console. Read the lifecycle state instead of assuming either outcome. The agent tool has no option for this; only the operator command line does.

In the code: `mra --yes play publish-set --changes-not-sent-for-review`; read back with GET applications/{package}/tracks/{track}/releases and check releaseLifecycleState.
