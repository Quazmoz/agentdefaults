"""Google Play listing, tester, review, image, and diagnostics MCP tools."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from typing import Any

from . import config, human_approval, redaction
from . import play as play_module
from . import play_management
from .mcp_play_monetization import _failure


def _package(profile: str) -> str:
    package_name = config.load_profile(profile).package_name
    if not package_name:
        raise ValueError(f"profile {profile!r} has no package_name")
    return package_name


def _client(profile: str) -> play_management.PlayManagementClient:
    return play_management.PlayManagementClient(_package(profile))


def _tag(result: dict, risk: str, approved: bool = False) -> dict:
    return redaction.redact({**result, "_mra": {"risk": risk, "human_approved": approved}})


def _read(action: Callable[[], Any]) -> Any:
    """Run a Play read, returning the redacted vendor failure instead of raising.

    An escaping PlayError reaches the MCP host only as "Error executing tool",
    which hides Play's actionable message.
    """
    try:
        return redaction.redact(action())
    except play_module.PlayError as error:
        return _failure(error, "observe", False)


def _gate(title: str, detail: str) -> tuple[bool, dict[str, Any]]:
    decision = human_approval.request(title, detail)
    if decision.get("approved"):
        return True, decision
    return False, {
        "status": "human_approval_required",
        "risk": "high",
        "approval": decision,
        "detail": "High-risk Google Play action was not executed.",
    }


def play_list_listings(profile: str) -> list[dict]:
    """List every localized Play Store listing for a profile."""
    return _read(lambda: _client(profile).list_listings())


def play_get_listing(profile: str, language: str = "en-US") -> dict:
    """Read one localized Play Store listing."""
    return _read(lambda: _client(profile).get_listing(language))


def play_image_capabilities() -> dict:
    """Discover API image types and the browser fallback for foldables without credentials."""
    return play_management.image_capabilities()


def _image_refusal(error: play_management.ImageTypeError, image_type: str, risk: str) -> dict:
    foldable = error.classification == "unsupported_by_api"
    result = {
        "status": "unsupported_by_api" if foldable else "refused",
        "platform": "play",
        "classification": error.classification,
        "image_type": image_type,
        "detail": str(error),
        "supported_types": list(error.supported_types),
        "retryable": False,
        "executed": False,
        "committed": False,
    }
    if foldable:
        result.update(
            api_backend=False,
            read_back="unsupported_by_api",
            next_action=play_management.FOLDABLE_NEXT_ACTION,
            fallback=play_management.foldable_fallback(),
        )
    return _tag(result, risk)


def play_list_images(profile: str, language: str, image_type: str) -> Any:
    """List one locale's documented API image type. Foldable screenshots are Console-only.

    Use play_image_capabilities first if uncertain. An unsupported type returns
    a structured refusal, not an empty image inventory. For foldables inspect
    the dedicated Play Console section via authorized browser automation.
    """
    try:
        play_management.require_image_type(image_type)
    except play_management.ImageTypeError as error:
        return _image_refusal(error, image_type, "observe")
    return _read(lambda: _client(profile).list_images(language, image_type))

def play_get_testers(profile: str, track: str = "internal") -> dict:
    """Read Google Groups configured as testers for a Play track."""
    return _read(lambda: _client(profile).get_testers(track))


def play_country_availability(profile: str, track: str = "production") -> dict:
    """Read country availability for a Play track."""
    return _read(lambda: _client(profile).get_country_availability(track))


def play_list_reviews(
    profile: str,
    max_results: int = 100,
    translation_language: str | None = None,
) -> list[dict]:
    """List Play reviews with rating, app version, language and device metadata."""
    return _read(
        lambda: _client(profile).list_reviews(
            max_results=max_results,
            translation_language=translation_language,
        )
    )


def play_update_listing(
    profile: str,
    language: str,
    title: str,
    short_description: str,
    full_description: str,
    video: str | None = None,
    dry_run: bool = True,
) -> dict:
    """Create/update one locale's store copy; a real public change requires approval.

    Omitting ``video`` keeps the live promo video; an empty string removes it.
    For several locales, or copy plus a release, use ``play_submit_release``.
    """
    if not dry_run:
        approved, refusal = _gate(
            "Approve Google Play listing update",
            f"Profile: {profile}\nLanguage: {language}\nTitle: {title}\n"
            "This changes public Play Store metadata.",
        )
        if not approved:
            return refusal
    else:
        approved = False
    try:
        result = _client(profile).update_listing(
            language,
            title=title,
            short_description=short_description,
            full_description=full_description,
            video=video,
            dry_run=dry_run,
        )
    except play_module.PlayError as error:
        return _failure(error, "observe" if dry_run else "high", approved)
    return _tag(result, "observe" if dry_run else "high", approved)


def play_submit_release(
    profile: str,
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
    """Commit listing text and track releases together in one Play edit.

    ``tracks`` maps track ids to version codes already on Play; nothing is
    uploaded. ``release_notes`` maps locales to text. ``listings`` maps locales
    to any of title, shortDescription, fullDescription and video; omitted fields
    keep their live value. Dry-run first, then pass its ``state`` as
    ``expected_state``. ``send_for_review=false`` commits without review: the
    operator must then use Send for review in Publishing overview.
    """
    risk = "observe" if dry_run else "high"
    approved = False
    try:
        play_management.check_release_request(tracks or {}, release_notes or {}, listings or {})
        if not dry_run:
            if not expected_state:
                raise play_module.PlayError("a commit needs expected_state from a dry run")
            approved, refusal = _gate(
                "Approve Google Play submission",
                f"Profile: {profile}\nPackage: {_package(profile)}\n"
                + "".join(f"Track {track}: {codes}\n" for track, codes in (tracks or {}).items())
                + f"Status: {status}\nUser fraction: {user_fraction}\n"
                f"Release notes: {', '.join(sorted(release_notes or {})) or 'none'}\n"
                f"Listings: {', '.join(sorted(listings or {})) or 'none'}\n"
                + ("Sent to Google for review." if send_for_review
                   else "NOT sent for review: you must send it from Publishing overview."),
            )
            if not approved:
                return refusal
        result = _client(profile).submit_release(
            tracks=tracks,
            release_notes=release_notes,
            listings=listings,
            status=status,
            user_fraction=user_fraction,
            release_name=release_name,
            send_for_review=send_for_review,
            expected_state=expected_state,
            dry_run=dry_run,
        )
    except play_module.PlayError as error:
        return _failure(error, risk, approved)
    return _tag(result, risk, approved)


def play_upload_image(
    profile: str,
    language: str,
    image_type: str,
    image_path: str,
    dry_run: bool = True,
) -> dict:
    """Upload one supported Play API image; committed writes require approval.

    Foldable screenshots have no public API backend; use authorized browser
    automation in the dedicated Play Console section instead. Do not substitute
    phone/tablet types.
    """
    try:
        play_management.require_image_type(image_type)
    except play_management.ImageTypeError as error:
        return _image_refusal(error, image_type, "observe" if dry_run else "high")
    if not dry_run:
        approved, refusal = _gate(
            "Approve Google Play image update",
            f"Profile: {profile}\nLanguage: {language}\nType: {image_type}\n"
            f"Path: {Path(image_path).expanduser()}",
        )
        if not approved:
            return refusal
    else:
        approved = False
    try:
        result = _client(profile).upload_image(
            language,
            image_type,
            Path(image_path),
            dry_run=dry_run,
        )
    except play_module.PlayError as error:
        return _failure(error, "observe" if dry_run else "high", approved)
    return _tag(result, "observe" if dry_run else "high", approved)


def play_replace_image_set(
    profile: str,
    package_name: str,
    language: str,
    image_type: str,
    image_paths: list[str],
    expected_current: list[str] | None = None,
    dry_run: bool = True,
) -> dict:
    """Atomically replace one locale's screenshot set in one Play edit.

    Run with dry_run first; pass its ``before`` sha256 list as
    ``expected_current`` for the approval-gated commit. Supported sets: phone,
    seven-inch tablet, ten-inch tablet, Wear. Foldable uses the authorized
    Console browser automation fallback, not this API.
    """
    try:
        play_management.require_image_type(image_type, screenshot_set=True)
    except play_management.ImageTypeError as error:
        return _image_refusal(error, image_type, "observe" if dry_run else "high")
    try:
        if _package(profile) != package_name:
            raise play_module.PlayError(
                f"profile {profile!r} is not package {package_name!r}; refusing"
            )
        if not dry_run and expected_current is None:
            raise play_module.PlayError("a committed image-set replacement requires expected_current")
        desired = play_management.local_screenshot_set(image_type, [Path(p) for p in image_paths])
    except (play_module.PlayError, config.ConfigError, ValueError, OSError) as error:
        return _tag({"status": "refused", "detail": str(error), "committed": False},
                    "observe" if dry_run else "high")
    if not dry_run:
        approved, refusal = _gate(
            "Approve Google Play screenshot set replacement",
            f"Package: {package_name}\nLanguage: {language}\nType: {image_type}\n"
            f"Replace {len(expected_current or [])} live image(s) with {len(desired)}:\n"
            + "\n".join(f"{item['name']}  {item['sha256'][:12]}" for item in desired)
            + "\nThis changes public Play Store screenshots.",
        )
        if not approved:
            return refusal
    else:
        approved = False
    try:
        result = _client(profile).replace_image_set(
            language,
            image_type,
            [Path(p) for p in image_paths],
            expected_current=expected_current,
            expected_desired=[item["sha256"] for item in desired],
            dry_run=dry_run,
        )
    except (play_module.PlayError, OSError) as error:
        return _failure(error, "observe" if dry_run else "high", approved)
    return _tag(result, "observe" if dry_run else "high", approved)


def play_update_testers(
    profile: str,
    track: str,
    google_groups: list[str],
    dry_run: bool = True,
) -> dict:
    """Update track testers. API supports Google Groups, not Console email lists."""
    if not dry_run:
        approved, refusal = _gate(
            "Approve Google Play tester update",
            f"Profile: {profile}\nTrack: {track}\nGoogle Groups: {', '.join(google_groups)}",
        )
        if not approved:
            return refusal
    else:
        approved = False
    try:
        result = _client(profile).update_testers(track, google_groups, dry_run=dry_run)
    except play_module.PlayError as error:
        return _failure(error, "observe" if dry_run else "high", approved)
    return _tag(result, "observe" if dry_run else "high", approved)


def play_set_data_safety_labels(
    profile: str,
    csv_path: str,
    dry_run: bool = True,
) -> dict:
    """Write the Play Data safety declaration from a CSV; no API read-back exists."""
    text = Path(csv_path).read_text(encoding="utf-8")
    if not dry_run:
        approved, refusal = _gate(
            "Approve Google Play Data safety declaration",
            f"Profile: {profile}\nPackage: {_package(profile)}\n"
            f"CSV: {csv_path}\nBytes: {len(text.encode('utf-8'))}\n"
            "This replaces the app's public Data safety declaration. Google "
            "publishes no read method for safety labels, so this cannot be "
            "verified by reading it back.",
        )
        if not approved:
            return refusal
    else:
        approved = False
    try:
        result = _client(profile).set_data_safety_labels(text, dry_run=dry_run)
    except play_module.PlayError as error:
        return _failure(error, "observe" if dry_run else "high", approved)
    return _tag(result, "observe" if dry_run else "high", approved)


def play_reply_review(profile: str, review_id: str, reply_text: str) -> dict:
    """Reply publicly to a Play review after local human approval."""
    approved, refusal = _gate(
        "Approve Google Play review reply",
        f"Profile: {profile}\nReview: {review_id}\nReply:\n{reply_text}",
    )
    if not approved:
        return refusal
    try:
        result = _client(profile).reply_review(review_id, reply_text)
    except play_module.PlayError as error:
        return _failure(error, "high", True)
    return _tag(result, "high", True)


def play_upload_deobfuscation_file(
    profile: str,
    version_code: int,
    file_type: str,
    file_path: str,
    dry_run: bool = True,
) -> dict:
    """Attach ProGuard/R8 mapping or native symbols to a Play artifact."""
    try:
        result = _client(profile).upload_deobfuscation_file(
            version_code,
            file_type,
            Path(file_path),
            dry_run=dry_run,
        )
    except play_module.PlayError as error:
        return _failure(error, "observe" if dry_run else "contained", False)
    return _tag(result, "observe" if dry_run else "contained")


def register(server) -> None:
    for tool in (
        play_image_capabilities,
        play_list_listings,
        play_get_listing,
        play_list_images,
        play_get_testers,
        play_country_availability,
        play_list_reviews,
        play_update_listing,
        play_submit_release,
        play_upload_image,
        play_replace_image_set,
        play_update_testers,
        play_reply_review,
        play_upload_deobfuscation_file,
        play_set_data_safety_labels,
    ):
        server.tool()(tool)
