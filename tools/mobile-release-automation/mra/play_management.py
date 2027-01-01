"""Google Play listing, tester, review, image, and diagnostics operations.

These endpoints complement the release/monetization operations in ``play.py``.
They use the same Android Publisher authorized session and edit lifecycle.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any
import hashlib
import json
import mimetypes
import struct

from . import play as play_module

# A listing commit must not cancel an unrelated submission already in review,
# which is what Play's default (CANCEL_IN_REVIEW_AND_SUBMIT) does.
LISTING_REVIEW_BEHAVIOR = "ERROR_IF_IN_REVIEW"

# Play's text limits; None means no length check.
LISTING_LIMITS = {"title": 30, "shortDescription": 80, "fullDescription": 4000, "video": None}
RELEASE_NOTES_LIMIT = 500

# Play screenshot rules: JPEG or 24-bit PNG without alpha, 320-3840 px, long
# side at most twice the short side, up to 8 per device type; Wear OS is 1:1
# and at least 384 px. https://support.google.com/googleplay/android-developer/answer/9866151
# API list/upload supports the documented AppImageType enum, except the
# unspecified sentinel. Atomic replacement is limited to MRA-validated sets.
SCREENSHOT_TYPES = ("phoneScreenshots", "sevenInchScreenshots", "tenInchScreenshots", "wearScreenshots")
IMAGE_TYPES = (*SCREENSHOT_TYPES, "tvScreenshots", "icon", "featureGraphic", "tvBanner")
IMAGE_TYPE_REFERENCE = "https://developers.google.com/android-publisher/api-ref/rest/v3/AppImageType"
FOLDABLE_DETAIL = (
    "Google Play's public Android Publisher API has no foldable screenshot image type. "
    "MRA cannot list, upload, replace, dry-run, or verify the dedicated foldable Console section. "
    "Phone and tablet screenshots do not populate it."
)
FOLDABLE_NEXT_ACTION = (
    "Capture native screenshots with tools/android-foldable-capture/capture.py, "
    "review the assets and provenance, then use authorized browser automation in the "
    "dedicated Google Play Console foldable section to upload and verify them. "
    "If browser access, exact target identity, or authorization is unavailable, stop "
    "and hand off to the operator. Do not use private endpoints or substitute image types."
)
MAX_SCREENSHOTS = 8


def foldable_fallback() -> dict[str, Any]:
    """A narrow, authorized browser route outside the API-only MRA server."""
    return {
        "execution_surface": "browser_automation",
        "target": "google_play_console",
        "scope": "dedicated_foldable_screenshots",
        "authorization_required": True,
        "verification": "console_ui_readback_after_save",
        "if_unavailable": "manual_operator_handoff",
    }


def image_capabilities() -> dict[str, Any]:
    """Documented, credential-independent capabilities (not live account access)."""
    return {
        "source": IMAGE_TYPE_REFERENCE,
        "basis": "documented_api_and_mra_implementation",
        "list_image_types": list(IMAGE_TYPES),
        "upload_image_types": list(IMAGE_TYPES),
        "replace_image_set_types": list(SCREENSHOT_TYPES),
        "foldable_screenshots": {
            "status": "unsupported_by_api",
            "api_backend": False,
            "list": False,
            "upload": False,
            "replace": False,
            "dry_run": False,
            "read_back": False,
            "retryable": False,
            "detail": FOLDABLE_DETAIL,
            "next_action": FOLDABLE_NEXT_ACTION,
            "fallback": foldable_fallback(),
        },
    }


class ImageTypeError(play_module.PlayError):
    """Local capability/argument refusal; no vendor request was attempted."""

    def __init__(self, image_type: str, *, screenshot_set: bool = False) -> None:
        self.supported_types = SCREENSHOT_TYPES if screenshot_set else IMAGE_TYPES
        # Recognize common agent guesses and the local capture posture names.
        # Do not convert them into a different Play image type.
        normalized = image_type.casefold()
        foldable = "fold" in normalized or normalized in (
            "inner-1x1", "inner-4x3", "outer-10x16",
        )
        self.classification = "unsupported_by_api" if foldable else "unsupported_image_type"
        kind = "screenshot type" if screenshot_set else "image type"
        detail = FOLDABLE_DETAIL if foldable else (
            f"unsupported {kind} {image_type!r}; "
            f"supported types: {', '.join(self.supported_types)}"
        )
        super().__init__(detail)


def require_image_type(image_type: str, *, screenshot_set: bool = False) -> None:
    """Fail closed before local file access, edit creation or vendor requests."""
    supported = SCREENSHOT_TYPES if screenshot_set else IMAGE_TYPES
    if image_type not in supported:
        raise ImageTypeError(image_type, screenshot_set=screenshot_set)


def _image_info(data: bytes) -> tuple[str, int, int]:
    """Return (format, width, height) from a PNG or JPEG header."""
    if len(data) >= 26 and data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
        bit_depth, color_type = data[24], data[25]
        if (bit_depth, color_type) != (8, 2) or b"tRNS" in data[: data.find(b"IDAT")]:
            raise play_module.PlayError("PNG must be 24-bit RGB without alpha or transparency")
        return "png", width, height
    if data[:2] == b"\xff\xd8":
        index = 2
        while index + 9 < len(data) and data[index] == 0xFF:
            marker = data[index + 1]
            length = struct.unpack(">H", data[index + 2 : index + 4])[0]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", data[index + 5 : index + 9])
                return "jpeg", width, height
            index += 2 + length
    raise play_module.PlayError("image is not a readable PNG or JPEG")


def local_screenshot_set(image_type: str, image_paths: list[Path]) -> list[dict]:
    """Validate an ordered screenshot set against Play's rules and hash it."""
    require_image_type(image_type, screenshot_set=True)
    paths = [Path(path).expanduser().resolve() for path in image_paths]
    if not 1 <= len(paths) <= MAX_SCREENSHOTS:
        raise play_module.PlayError(f"a screenshot set needs 1-{MAX_SCREENSHOTS} images")
    if [path.name for path in paths] != sorted(path.name for path in paths):
        raise play_module.PlayError("screenshots must be given in filename order")
    items = []
    for path in paths:
        if not path.is_file():
            raise play_module.PlayError(f"image not found: {path}")
        data = path.read_bytes()
        try:
            kind, width, height = _image_info(data)
        except play_module.PlayError as error:
            raise play_module.PlayError(f"{path.name}: {error}") from None
        short, long = sorted((width, height))
        # Play Console Help answer 9866151 (read 2027-01-01): 320-3840 px, long side at most 2.3x.
        if short < 320 or long > 3840 or 10 * long > 23 * short:
            raise play_module.PlayError(f"{path.name}: {width}x{height} is outside Play limits")
        if image_type == "wearScreenshots" and (width != height or width < 384):
            raise play_module.PlayError(f"{path.name}: Wear OS needs square images of at least 384 px")
        items.append({"name": path.name, "path": str(path), "format": kind,
                      "width": width, "height": height,
                      "sha256": hashlib.sha256(data).hexdigest()})
    if len({item["sha256"] for item in items}) != len(items):
        raise play_module.PlayError("screenshot set contains duplicate images")
    return items


def _hashes(images: list[dict]) -> list[str | None]:
    return [image.get("sha256") for image in images]


def _brief(images: list[dict]) -> list[dict]:
    return [{"id": image.get("id"), "sha256": image.get("sha256")} for image in images]


def _units(text: str) -> int:
    return len(text.encode("utf-16-le")) // 2


def check_release_request(
    tracks: dict[str, list[int]], release_notes: dict[str, str], listings: dict[str, dict[str, str]]
) -> None:
    """Reject a bad request before the operator is asked to approve it."""
    if not tracks and not listings:
        raise play_module.PlayError("nothing to submit: pass tracks, listings, or both")
    if release_notes and not tracks:
        raise play_module.PlayError("release notes need a track")
    for track, version_codes in tracks.items():
        if not version_codes:
            raise play_module.PlayError(f"track {track!r} needs at least one version code")
    for language, text in release_notes.items():
        if not text.strip() or _units(text) > RELEASE_NOTES_LIMIT:
            raise play_module.PlayError(
                f"release notes {language}: {_units(text)} characters (must be 1..{RELEASE_NOTES_LIMIT})"
            )
    for language, fields in listings.items():
        unknown = sorted(set(fields) - set(LISTING_LIMITS))
        if unknown or not fields:
            raise play_module.PlayError(
                f"listing {language}: use only {', '.join(LISTING_LIMITS)}; got {unknown or 'nothing'}"
            )
        for field, text in fields.items():
            limit = LISTING_LIMITS[field]
            if not isinstance(text, str) or (limit and _units(text) > limit):
                raise play_module.PlayError(f"listing {language}: {field} must be text up to {limit} characters")


def _state_digest(listings: dict, tracks: dict) -> str:
    return hashlib.sha256(json.dumps([listings, tracks], sort_keys=True).encode()).hexdigest()


def _release_matches(
    track: dict, version_codes: list[int], status: str, notes: dict[str, str],
    user_fraction: float | None,
) -> bool:
    """Match one release only: Play may keep the previous one beside a draft or rollout."""
    return any(
        {int(code) for code in release.get("versionCodes", [])} == set(version_codes)
        and release.get("status") == status
        and release.get("userFraction") == user_fraction
        and {n["language"]: n["text"] for n in release.get("releaseNotes", [])} == notes
        for release in track.get("releases", [])
    )


class PlayManagementClient:
    def __init__(self, package_name: str, client: play_module.PlayClient | None = None) -> None:
        self.client = client or play_module.PlayClient(package_name)
        self.package_name = package_name

    # ---- store listings ----------------------------------------------------

    def list_listings(self) -> list[dict]:
        with self.client.edit(commit=False, validate=False) as edit_id:
            payload = self.client._request(  # noqa: SLF001 - shared package client plumbing
                "GET", f"/edits/{edit_id}/listings", "list store listings"
            )
            return payload.get("listings", [])

    def get_listing(self, language: str) -> dict:
        with self.client.edit(commit=False, validate=False) as edit_id:
            return self.client._request(  # noqa: SLF001
                "GET", f"/edits/{edit_id}/listings/{language}", f"get listing {language}"
            )

    def update_listing(
        self,
        language: str,
        *,
        title: str,
        short_description: str,
        full_description: str,
        video: str | None = None,
        dry_run: bool = True,
        expected_current: dict[str, Any] | None = None,
    ) -> dict:
        """Write one locale. ``video=None`` keeps the live video; ``""`` removes it."""
        body: dict[str, Any] = {
            "language": language,
            "title": title,
            "shortDescription": short_description,
            "fullDescription": full_description,
        }
        with self.client.edit(
            commit=not dry_run, validate=True, changes_in_review_behavior=LISTING_REVIEW_BEHAVIOR
        ) as edit_id:
            current: dict[str, Any] = {}
            if expected_current is not None or video is None:
                try:
                    current = self.client._request(  # noqa: SLF001
                        "GET", f"/edits/{edit_id}/listings/{language}",
                        f"compare listing {language}",
                    )
                except play_module.PlayError as error:
                    # A locale that does not exist yet has no video to keep.
                    if expected_current is not None or getattr(error, "status_code", None) != 404:
                        raise
            if expected_current is not None:
                fields = ("title", "shortDescription", "fullDescription")
                if any(current.get(field) != expected_current.get(field) for field in fields):
                    raise play_module.PlayError(f"listing {language} drifted before update")
                # Fail closed if an unrecorded promo video would be cleared.
                if current.get("video") != expected_current.get("video"):
                    raise play_module.PlayError(f"listing {language} video drifted before update")
            # PUT replaces the whole listing, so an omitted video would be deleted.
            kept_video = current.get("video") if video is None else video
            if kept_video:
                body["video"] = kept_video
            result = self.client._request(  # noqa: SLF001
                "PUT",
                f"/edits/{edit_id}/listings/{language}",
                f"update listing {language}",
                json=body,
            )
        return {"listing": result, "dry_run": dry_run, "committed": not dry_run}

    def create_listing(
        self,
        language: str,
        *,
        title: str,
        short_description: str,
        full_description: str,
        dry_run: bool = True,
    ) -> dict:
        """Create a missing locale only; never replace existing localized copy.

        The absence check and PUT share a Play edit. Concurrent external edits
        are still governed by Play's commit conflict handling; a failed or
        uncertain commit must be reconciled by reading the locale before retry.
        """
        body = {
            "language": language,
            "title": title,
            "shortDescription": short_description,
            "fullDescription": full_description,
        }
        with self.client.edit(
            commit=not dry_run, validate=True, changes_in_review_behavior=LISTING_REVIEW_BEHAVIOR
        ) as edit_id:
            existing = self.client._request(  # noqa: SLF001
                "GET", f"/edits/{edit_id}/listings", "check existing listing locales"
            ).get("listings")
            if not isinstance(existing, list) or any(
                not isinstance(item, dict) or not isinstance(item.get("language"), str)
                for item in existing
            ):
                raise play_module.PlayError("Play returned an invalid locale inventory; refusing create")
            if any(item["language"] == language for item in existing):
                raise play_module.PlayError(
                    f"listing {language!r} already exists; use drift-protected listing-update"
                )
            result = self.client._request(  # noqa: SLF001
                "PUT",
                f"/edits/{edit_id}/listings/{language}",
                f"create listing {language}",
                json=body,
            )
        return {"listing": result, "dry_run": dry_run, "committed": not dry_run}

    # ---- listings and tracks in one edit -----------------------------------

    def _release_state(self, edit_id: str) -> tuple[dict[str, dict], dict[str, dict]]:
        payload = self.client._request(  # noqa: SLF001
            "GET", f"/edits/{edit_id}/listings", "read store listings"
        )
        listings = {
            item["language"]: {field: item.get(field) or "" for field in LISTING_LIMITS}
            for item in payload.get("listings", [])
        }
        tracks = {item["track"]: item for item in self.client.list_tracks(edit_id)}
        return listings, tracks

    def submit_release(
        self,
        *,
        tracks: dict[str, list[int]] | None = None,
        release_notes: dict[str, str] | None = None,
        listings: dict[str, dict[str, str]] | None = None,
        status: str = "completed",
        user_fraction: float | None = None,
        release_name: str | None = None,
        send_for_review: bool = True,
        expected_state: str | None = None,
        dry_run: bool = True,
    ) -> dict:
        """Write listing text and track releases in one edit with one commit.

        Separate commits cannot be chained: the first starts a review and Play
        then refuses the rest. Listings are partial, so an omitted field keeps
        its live value. A commit needs the ``state`` a dry run returned, and is
        refused when live listings or tracks changed since.
        """
        tracks, release_notes, listings = tracks or {}, release_notes or {}, listings or {}
        check_release_request(tracks, release_notes, listings)
        if not dry_run and not expected_state:
            raise play_module.PlayError("a commit needs expected_state from a dry run")

        result: dict[str, Any] = {
            "package_name": self.package_name, "dry_run": dry_run, "committed": False,
            "sent_for_review": False,
        }
        with self.client.edit(
            commit=not dry_run,
            changes_not_sent_for_review=not send_for_review,
            validate=False,  # validated below, because commit mode skips it
            changes_in_review_behavior=LISTING_REVIEW_BEHAVIOR if send_for_review else None,
        ) as edit_id:
            live_listings, live_tracks = self._release_state(edit_id)
            state = _state_digest(live_listings, live_tracks)
            if expected_state and expected_state != state:
                raise play_module.PlayError(
                    "live listings or tracks changed since the dry run; nothing was committed"
                )
            unknown = sorted(set(tracks) - set(live_tracks))
            if unknown:
                raise play_module.PlayError(f"unknown Play tracks: {', '.join(unknown)}")

            wanted = dict(live_listings)
            for language, fields in listings.items():
                merged = {field: "" for field in LISTING_LIMITS}
                merged.update(live_listings.get(language, {}))
                merged.update(fields)
                missing = [f for f in LISTING_LIMITS if f != "video" and not merged[f].strip()]
                if missing:
                    raise play_module.PlayError(f"listing {language} needs {', '.join(missing)}")
                wanted[language] = merged
                self.client._request(  # noqa: SLF001
                    "PUT", f"/edits/{edit_id}/listings/{language}", f"update listing {language}",
                    json={"language": language, **{k: v for k, v in merged.items() if v}},
                )
            for track, version_codes in tracks.items():
                self.client.set_track_release(
                    edit_id, track, version_codes, status=status, release_notes=release_notes,
                    user_fraction=user_fraction, release_name=release_name,
                )

            def differences(found_listings: dict, found_tracks: dict) -> list[str]:
                found = [f"listing {language}" for language in sorted(set(wanted) | set(found_listings))
                         if wanted.get(language) != found_listings.get(language)]
                for track in sorted(set(live_tracks) | set(found_tracks)):
                    if track not in tracks:
                        same = live_tracks.get(track) == found_tracks.get(track)
                    else:
                        same = _release_matches(
                            found_tracks.get(track, {}), tracks[track], status, release_notes,
                            user_fraction,
                        )
                    if not same:
                        found.append(f"track {track}")
                return found

            wrong = differences(*self._release_state(edit_id))
            if wrong:
                raise play_module.PlayError(
                    "read-back inside the edit differs; nothing was committed: " + ", ".join(wrong)
                )
            # Validation has no "not sent for review" option, so Play rejects an
            # unsent edit there even though its commit is allowed.
            if send_for_review:
                self.client._request(  # noqa: SLF001
                    "POST", f"/edits/{edit_id}:validate", "validate edit"
                )
            result.update(
                state=state,
                validated=send_for_review,
                changed_listings=sorted(k for k in listings if wanted[k] != live_listings.get(k)),
                tracks=tracks,
            )
        if dry_run:
            return result

        result.update(committed=True, sent_for_review=send_for_review)
        try:
            with self.client.edit(commit=False, validate=False) as edit_id:
                wrong = differences(*self._release_state(edit_id))
            result["read_back"] = {"matches": not wrong, "differences": wrong}
        except Exception as error:  # noqa: BLE001 - the commit already happened
            result["read_back"] = {"matches": None, "error": str(error)}
        return result

    # ---- images ------------------------------------------------------------

    def list_images(self, language: str, image_type: str) -> list[dict]:
        require_image_type(image_type)
        with self.client.edit(commit=False, validate=False) as edit_id:
            payload = self.client._request(  # noqa: SLF001
                "GET",
                f"/edits/{edit_id}/listings/{language}/{image_type}",
                f"list {image_type} images for {language}",
            )
            return payload.get("images", [])

    def _upload(self, edit_id: str, language: str, image_type: str, path: Path) -> dict:
        require_image_type(image_type)
        content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        upload_url = self.client._url(  # noqa: SLF001
            f"/edits/{edit_id}/listings/{language}/{image_type}",
            base=play_module.UPLOAD_BASE,
        )
        with path.open("rb") as handle:
            response = self.client._send(  # noqa: SLF001
                "POST",
                upload_url,
                f"upload {image_type} image {path.name}",
                params={"uploadType": "media"},
                headers={"Content-Type": content_type},
                data=handle,
                timeout=play_module.UPLOAD_TIMEOUT_SECONDS,
            )
        result = response.json() if response.content else {}
        return result.get("image", result)

    def upload_image(
        self,
        language: str,
        image_type: str,
        image_path: Path,
        *,
        dry_run: bool = True,
    ) -> dict:
        require_image_type(image_type)
        path = image_path.expanduser()
        if not path.is_file():
            raise play_module.PlayError(f"image not found: {path}")
        with self.client.edit(
            commit=not dry_run, validate=True, changes_in_review_behavior=LISTING_REVIEW_BEHAVIOR
        ) as edit_id:
            image = self._upload(edit_id, language, image_type, path)
        return {
            "image": image,
            "path": str(path),
            "language": language,
            "image_type": image_type,
            "dry_run": dry_run,
            "committed": not dry_run,
        }

    def replace_image_set(
        self,
        language: str,
        image_type: str,
        image_paths: list[Path],
        *,
        expected_current: list[str] | None = None,
        expected_desired: list[str] | None = None,
        dry_run: bool = True,
    ) -> dict:
        """Replace one locale's screenshot carousel in a single Play edit.

        ``expected_current`` is the ordered sha256 list of the live set the
        caller reviewed; a commit requires it so a set changed by someone else
        is never overwritten. The MCP wrapper also supplies
        ``expected_desired`` so local file changes after approval cannot replace
        the approved hashes. The edit is deleted unless the final commit
        succeeds; Play never sees a partial set. An identical set is skipped.
        """
        desired = local_screenshot_set(image_type, image_paths)
        want = [item["sha256"] for item in desired]
        if expected_desired is not None and want != expected_desired:
            raise play_module.PlayError(
                "local screenshot files changed after preflight; inspect them and obtain fresh approval"
            )
        if not dry_run and expected_current is None:
            raise play_module.PlayError(
                "a committed image-set replacement requires expected_current"
            )
        summary = {
            "package_name": self.package_name,
            "language": language,
            "image_type": image_type,
            "desired": desired,
            "dry_run": dry_run,
        }

        before = self.list_images(language, image_type)
        if _hashes(before) == want:
            return {**summary, "status": "skipped_identical", "committed": False,
                    "before": _brief(before)}

        with self.client.edit(
            commit=not dry_run, validate=False, changes_in_review_behavior=LISTING_REVIEW_BEHAVIOR
        ) as edit_id:
            listings = self.client._request(  # noqa: SLF001
                "GET", f"/edits/{edit_id}/listings", "check listing locales"
            ).get("listings")
            if not isinstance(listings, list) or language not in {
                item.get("language") for item in listings if isinstance(item, dict)
            }:
                raise play_module.PlayError(
                    f"listing {language!r} does not exist; refusing to create it through images"
                )
            images_path = f"/edits/{edit_id}/listings/{language}/{image_type}"
            current = self.client._request(  # noqa: SLF001
                "GET", images_path, f"read {image_type} for {language}"
            ).get("images", [])
            current_hashes = _hashes(current)
            if expected_current is not None and current_hashes != list(expected_current):
                raise play_module.PlayError(
                    f"{language} {image_type} drifted from expected_current; re-read before retrying"
                )
            deleted = self.client._request(  # noqa: SLF001
                "DELETE", images_path, f"clear {image_type} for {language}"
            ).get("deleted", [])
            if sorted(i.get("id") for i in deleted) != sorted(i.get("id") for i in current):
                raise play_module.PlayError(
                    f"Play deleted a different {image_type} set than was read for {language}"
                )
            for item in desired:
                uploaded = self._upload(edit_id, language, image_type, Path(item["path"]))
                if uploaded.get("sha256") != item["sha256"]:
                    raise play_module.PlayError(f"Play stored a different hash for {item['name']}")
            in_edit = self.client._request(  # noqa: SLF001
                "GET", images_path, f"verify {image_type} for {language}"
            ).get("images", [])
            if _hashes(in_edit) != want:
                raise play_module.PlayError(
                    f"in-edit {image_type} for {language} do not match the desired set and order"
                )
            self.client._request(  # noqa: SLF001
                "POST", f"/edits/{edit_id}:validate", "validate edit"
            )

        result = {**summary, "before": _brief(before), "in_edit": _brief(in_edit),
                  "committed": not dry_run}
        if dry_run:
            return {**result, "status": "validated_dry_run"}
        try:
            after = self.list_images(language, image_type)
        except Exception as error:  # noqa: BLE001 - the commit already happened
            return {**result, "status": "committed_readback_unavailable",
                    "read_back_matches": None, "read_back_error": str(error)}
        matches = _hashes(after) == want
        return {
            **result,
            "read_back": _brief(after),
            "read_back_matches": matches,
            "status": "committed_verified" if matches else "committed_readback_mismatch",
        }

    # ---- testers and availability -----------------------------------------

    def set_data_safety_labels(self, csv_text: str, *, dry_run: bool = True) -> dict:
        """Submit a Data safety CSV declaration.

        Unlike every other write here, this one has no corresponding read, so a
        dry run can only validate locally and the result never claims the state
        was verified.
        """
        if not csv_text.strip():
            raise play_module.PlayError("data safety CSV content is empty")
        summary = {
            "bytes": len(csv_text.encode("utf-8")),
            "rows": csv_text.strip().count("\n") + 1,
            "dry_run": dry_run,
            "read_back": "unsupported_by_api",
        }
        if dry_run:
            return {"submitted": False, **summary}
        self.client.set_data_safety_labels(csv_text)
        return {"submitted": True, **summary}

    def get_testers(self, track: str) -> dict:
        with self.client.edit(commit=False, validate=False) as edit_id:
            return self.client._request(  # noqa: SLF001
                "GET", f"/edits/{edit_id}/testers/{track}", f"get testers for {track}"
            )

    def update_testers(
        self, track: str, google_groups: list[str], *, dry_run: bool = True
    ) -> dict:
        groups = sorted({group.strip() for group in google_groups if group.strip()})
        with self.client.edit(commit=not dry_run, validate=True) as edit_id:
            result = self.client._request(  # noqa: SLF001
                "PUT",
                f"/edits/{edit_id}/testers/{track}",
                f"update testers for {track}",
                json={"googleGroups": groups},
            )
        return {
            "testers": result,
            "track": track,
            "dry_run": dry_run,
            "committed": not dry_run,
        }

    def get_country_availability(self, track: str) -> dict:
        with self.client.edit(commit=False, validate=False) as edit_id:
            return self.client._request(  # noqa: SLF001
                "GET",
                f"/edits/{edit_id}/countryAvailability/{track}",
                f"get country availability for {track}",
            )

    # ---- reviews -----------------------------------------------------------

    def list_reviews(self, *, max_results: int = 100, translation_language: str | None = None) -> list[dict]:
        if not 1 <= max_results <= 100:
            raise play_module.PlayError("max_results must be between 1 and 100")
        reviews: list[dict] = []
        token: str | None = None
        while True:
            params: dict[str, Any] = {"maxResults": max_results}
            if token:
                params["token"] = token
            if translation_language:
                params["translationLanguage"] = translation_language
            payload = self.client._request("GET", "/reviews", "list reviews", params=params)  # noqa: SLF001
            reviews.extend(payload.get("reviews", []))
            token = payload.get("tokenPagination", {}).get("nextPageToken")
            if not token:
                return reviews

    def reply_review(self, review_id: str, reply_text: str) -> dict:
        text = reply_text.strip()
        if not text:
            raise play_module.PlayError("review reply cannot be blank")
        if len(text) > 350:
            raise play_module.PlayError("review reply must be 350 characters or fewer")
        return self.client._request(  # noqa: SLF001
            "POST",
            f"/reviews/{review_id}:reply",
            f"reply to review {review_id}",
            json={"replyText": text},
        )

    # ---- diagnostics artifacts --------------------------------------------

    def upload_deobfuscation_file(
        self,
        version_code: int,
        file_type: str,
        file_path: Path,
        *,
        dry_run: bool = True,
    ) -> dict:
        if file_type not in ("proguard", "nativeCode"):
            raise play_module.PlayError("file_type must be 'proguard' or 'nativeCode'")
        path = file_path.expanduser()
        if not path.is_file():
            raise play_module.PlayError(f"deobfuscation file not found: {path}")
        with self.client.edit(commit=not dry_run, validate=True) as edit_id:
            upload_url = self.client._url(  # noqa: SLF001
                f"/edits/{edit_id}/apks/{version_code}/deobfuscationFiles/{file_type}",
                base=play_module.UPLOAD_BASE,
            )
            with path.open("rb") as handle:
                response = self.client._send(  # noqa: SLF001
                    "POST",
                    upload_url,
                    f"upload {file_type} symbols for {version_code}",
                    params={"uploadType": "media"},
                    headers={"Content-Type": "application/octet-stream"},
                    data=handle,
                    timeout=play_module.UPLOAD_TIMEOUT_SECONDS,
                )
            result = response.json() if response.content else {}
        return {
            "result": result,
            "version_code": version_code,
            "file_type": file_type,
            "path": str(path),
            "dry_run": dry_run,
            "committed": not dry_run,
        }
