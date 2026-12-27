"""Listing text and track releases must reach Play in one guarded commit."""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mra import mcp_play_management, mcp_play_mutations, play, play_management  # noqa: E402
from tests.fakes import FakeResponse, FakeSession, ok  # noqa: E402

PACKAGE = "com.example.app"
VIDEO = "https://youtu.be/abc"
TRACK = "wear:production"


class FakePlay:
    """Keeps listings and tracks per edit, and publishes them only on commit."""

    def __init__(self) -> None:
        self.listings = {
            "en-US": {"language": "en-US", "title": "App", "shortDescription": "Short",
                      "fullDescription": "Old", "video": VIDEO},
            "de-DE": {"language": "de-DE", "title": "App", "shortDescription": "Kurz",
                      "fullDescription": "Alt"},
        }
        self.tracks = {
            TRACK: {"track": TRACK, "releases": [{"versionCodes": ["28"], "status": "completed"}]},
            "internal": {"track": "internal", "releases": [{"versionCodes": ["4"], "status": "draft"}]},
        }
        self.held = False  # Play refuses to send changes for review automatically
        self.drop_notes = False
        self.edits = 0
        self.session = FakeSession({
            ("POST", "/edits"): self.create,
            ("GET", "/listings"): lambda **_: self.reply({"listings": list(self.draft[0].values())}),
            ("GET", "/listings/"): self.get_listing,
            ("PUT", "/listings/"): self.put_listing,
            ("GET", "/tracks"): lambda **_: self.reply({"tracks": list(self.draft[1].values())}),
            ("PUT", "/tracks/"): self.put_track,
            ("POST", ":validate"): self.validate,
            ("POST", ":commit"): self.commit,
            ("DELETE", "/edits/"): ok({}),
        })
        self.client = play_management.PlayManagementClient(
            PACKAGE, client=play.PlayClient(PACKAGE, session=self.session))

    @staticmethod
    def reply(payload) -> FakeResponse:
        return FakeResponse(200, deepcopy(payload))

    def create(self, **_) -> FakeResponse:
        self.edits += 1
        self.draft = deepcopy((self.listings, self.tracks))
        return self.reply({"id": f"edit-{self.edits}"})

    def get_listing(self, url, **_) -> FakeResponse:
        listing = self.draft[0].get(url.rsplit("/", 1)[1])
        return self.reply(listing) if listing else FakeResponse(404, {"error": {"message": "absent"}})

    def put_listing(self, url, json, **_) -> FakeResponse:
        self.draft[0][url.rsplit("/", 1)[1]] = json
        return self.reply(json)

    def put_track(self, url, json, **_) -> FakeResponse:
        if self.drop_notes:
            json["releases"][0].pop("releaseNotes", None)
        self.draft[1][url.rsplit("/", 1)[1]] = json
        return self.reply(json)

    def validate(self, **_) -> FakeResponse:
        if self.held:
            return FakeResponse(400, {"error": {
                "message": "Changes cannot be sent for review automatically. Please set the "
                           "query parameter changesNotSentForReview to true."}})
        return self.reply({})

    def commit(self, **_) -> FakeResponse:
        self.listings, self.tracks = self.draft
        return self.reply({})

    def commits(self) -> list[dict]:
        return [c["params"] for c in self.session.calls if c["url"].endswith(":commit")]


REQUEST = {
    "tracks": {TRACK: [30]},
    "release_notes": {"en-US": "New", "de-DE": "Neu"},
    "listings": {"en-US": {"fullDescription": "New text"}, "de-DE": {"fullDescription": "Neuer Text"}},
}


class SubmitReleaseTest(unittest.TestCase):
    def setUp(self) -> None:
        self.play = FakePlay()

    def test_dry_run_then_one_commit_for_everything(self) -> None:
        dry = self.play.client.submit_release(**REQUEST)
        self.assertEqual(self.play.commits(), [])
        self.assertTrue(dry["validated"])
        self.assertEqual(self.play.listings["en-US"]["fullDescription"], "Old")

        done = self.play.client.submit_release(**REQUEST, expected_state=dry["state"], dry_run=False)
        self.assertEqual(self.play.commits(), [{"changesInReviewBehavior": "ERROR_IF_IN_REVIEW"}])
        self.assertTrue(done["committed"] and done["sent_for_review"])
        self.assertEqual(done["read_back"], {"matches": True, "differences": []})
        self.assertEqual(self.play.listings["en-US"], {
            "language": "en-US", "title": "App", "shortDescription": "Short",
            "fullDescription": "New text", "video": VIDEO})
        release = self.play.tracks[TRACK]["releases"][0]
        self.assertEqual(release["versionCodes"], ["30"])
        self.assertEqual(len(release["releaseNotes"]), 2)
        self.assertEqual(self.play.tracks["internal"]["releases"][0]["versionCodes"], ["4"])

    def test_held_app_needs_an_explicit_unsent_commit(self) -> None:
        self.play.held = True
        with self.assertRaises(play.PlayError) as caught:
            self.play.client.submit_release(**REQUEST)
        self.assertEqual(caught.exception.classification, "review_submission_blocked")
        dry = self.play.client.submit_release(**REQUEST, send_for_review=False)
        self.assertFalse(dry["validated"])
        done = self.play.client.submit_release(
            **REQUEST, send_for_review=False, expected_state=dry["state"], dry_run=False)
        self.assertEqual(self.play.commits(), [{"changesNotSentForReview": "true"}])
        self.assertFalse(done["sent_for_review"])

    def test_commit_refuses_missing_or_stale_state(self) -> None:
        with self.assertRaisesRegex(play.PlayError, "expected_state"):
            self.play.client.submit_release(**REQUEST, dry_run=False)
        state = self.play.client.submit_release(**REQUEST)["state"]
        self.play.listings["en-US"]["title"] = "Changed in Console"
        with self.assertRaisesRegex(play.PlayError, "changed since the dry run"):
            self.play.client.submit_release(**REQUEST, expected_state=state, dry_run=False)
        self.assertEqual(self.play.commits(), [])

    def test_in_edit_read_back_blocks_the_commit(self) -> None:
        state = self.play.client.submit_release(**REQUEST)["state"]
        self.play.drop_notes = True
        with self.assertRaisesRegex(play.PlayError, f"track {TRACK}"):
            self.play.client.submit_release(**REQUEST, expected_state=state, dry_run=False)
        self.assertEqual(self.play.commits(), [])

    def test_failed_read_back_still_reports_the_commit(self) -> None:
        state = self.play.client.submit_release(**REQUEST)["state"]
        create = self.play.create
        self.play.session.routes[("POST", "/edits")] = lambda **k: (
            FakeResponse(503, {"error": {"message": "unavailable"}}) if self.play.commits() else create(**k))
        done = self.play.client.submit_release(**REQUEST, expected_state=state, dry_run=False)
        self.assertTrue(done["committed"])
        self.assertIsNone(done["read_back"]["matches"])

    def test_bad_requests_never_reach_play(self) -> None:
        bad = (
            {},
            {"tracks": {TRACK: []}},
            {"release_notes": {"en-US": "x"}, "listings": {"en-US": {"title": "x"}}},
            {"tracks": {TRACK: [30]}, "release_notes": {"en-US": "x" * 501}},
            {"listings": {"en-US": {"title": "x" * 31}}},
            {"listings": {"en-US": {"full_description": "x"}}},
        )
        for request in bad:
            with self.subTest(request=str(request)[:60]), self.assertRaises(play.PlayError):
                self.play.client.submit_release(**request)
        self.assertEqual(self.play.session.calls, [])

    def test_new_locale_needs_all_text_and_unknown_track_is_refused(self) -> None:
        with self.assertRaisesRegex(play.PlayError, "fr-FR needs"):
            self.play.client.submit_release(listings={"fr-FR": {"title": "App"}})
        with self.assertRaisesRegex(play.PlayError, "unknown Play tracks"):
            self.play.client.submit_release(tracks={"wear:prod": [30]})


class UpdateListingVideoTest(unittest.TestCase):
    TEXT = {"title": "App", "short_description": "Short", "full_description": "New", "dry_run": False}

    def test_video_is_kept_removed_or_absent(self) -> None:
        for language, extra, expected in (
            ("en-US", {}, VIDEO), ("en-US", {"video": ""}, None), ("fr-FR", {}, None),
        ):
            with self.subTest(language=language, extra=extra):
                fake = FakePlay()
                fake.client.update_listing(language, **self.TEXT, **extra)
                self.assertEqual(fake.listings[language].get("video"), expected)


class McpTest(unittest.TestCase):
    def test_commit_goes_through_the_operator_dialog(self) -> None:
        fake = FakePlay()
        state = fake.client.submit_release(**REQUEST)["state"]
        profile = SimpleNamespace(package_name=PACKAGE)
        for approved in (False, True):
            with patch.object(mcp_play_management.config, "load_profile", return_value=profile), \
                    patch.object(mcp_play_management, "_client", return_value=fake.client), \
                    patch.object(mcp_play_management.human_approval, "request",
                                 return_value={"approved": approved}) as dialog:
                result = mcp_play_management.play_submit_release(
                    "example", **REQUEST, send_for_review=False, expected_state=state, dry_run=False)
            self.assertIn("NOT sent for review", dialog.call_args.args[1])
            self.assertIn("[30]", dialog.call_args.args[1])
            self.assertEqual(len(fake.commits()), int(approved))
        self.assertEqual(result["_mra"], {"risk": "high", "human_approved": True})

    def test_state_survives_redaction(self) -> None:
        fake = FakePlay()
        with patch.object(mcp_play_management, "_client", return_value=fake.client):
            result = mcp_play_management.play_submit_release("example", **REQUEST)
        self.assertRegex(result["state"], r"^[0-9a-f]{64}$")

    def test_localized_notes_reach_publish_and_promote(self) -> None:
        profile = SimpleNamespace(package_name=PACKAGE)
        notes = {"de-DE": "Neu"}
        with patch.object(mcp_play_mutations.config, "load_profile", return_value=profile), \
                patch.object(mcp_play_mutations.play_module, "publish_bundle", return_value={}) as publish, \
                patch.object(mcp_play_mutations.play_module, "promote", return_value={}) as promote:
            mcp_play_mutations.play_publish_bundle(
                "example", "a.aab", release_notes_en_us="New", release_notes=notes)
            mcp_play_mutations.play_promote("example", "internal", "production", release_notes=notes)
        self.assertEqual(publish.call_args.kwargs["release_notes"], {"en-US": "New", "de-DE": "Neu"})
        self.assertEqual(promote.call_args.kwargs["release_notes"], notes)


if __name__ == "__main__":
    unittest.main()
