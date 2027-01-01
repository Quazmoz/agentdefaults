"""Google Play mutation tools for the local risk-gated MCP server."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from . import config, human_approval, redaction
from . import mcp_play_management, mcp_play_monetization, mcp_reconcile
from . import play as play_module


def _package(profile: str) -> str:
    package_name = config.load_profile(profile).package_name
    if not package_name:
        raise ValueError(f"profile {profile!r} has no package_name")
    return package_name


def _is_internal(track: str) -> bool:
    normalized = track.strip().lower()
    return normalized == "internal" or normalized.endswith(":internal")


def _tag(result: dict, risk: str, approved: bool = False) -> dict:
    return redaction.redact({**result, "_mra": {"risk": risk, "human_approved": approved}})


def _gate(title: str, detail: str) -> tuple[bool, dict[str, Any]]:
    decision = human_approval.request(title, detail)
    if decision.get("approved"):
        return True, decision
    return False, {
        "status": "human_approval_required",
        "risk": "high",
        "approval": decision,
        "detail": "High-risk action was not executed.",
    }


def _notes(release_notes: dict[str, str] | None, en_us: str | None) -> dict[str, str] | None:
    """Merge the en-US shorthand into the per-locale notes."""
    return {**({"en-US": en_us} if en_us else {}), **(release_notes or {})} or None


def play_publish_bundles(
    profile: str,
    aab_paths: list[str],
    track: str = "internal",
    release_notes_en_us: str | None = None,
    release_notes: dict[str, str] | None = None,
    status: str = "completed",
    dry_run: bool = True,
) -> dict:
    """Publish an atomic AAB set; non-internal real releases require approval."""
    package_name = _package(profile)
    paths = [str(Path(path).expanduser()) for path in aab_paths]
    if not paths:
        return {
            "status": "error",
            "detail": "at least one AAB path is required",
            "_mra": {
                "risk": "observe" if dry_run else "contained",
                "human_approved": False,
            },
        }

    approved = False
    risk = "observe" if dry_run else "contained"
    if not dry_run and not _is_internal(track):
        risk = "high"
        approved, refusal = _gate(
            "Approve Google Play release",
            f"Profile: {profile}\nPackage: {package_name}\nTrack: {track}\n"
            f"Status: {status}\nAABs:\n" + "\n".join(paths),
        )
        if not approved:
            return refusal

    try:
        result = play_module.publish_bundles(
            package_name,
            [Path(path) for path in paths],
            track=track,
            status=status,
            release_notes=_notes(release_notes, release_notes_en_us),
            dry_run=dry_run,
        )
    except play_module.PlayError as error:
        return mcp_play_monetization._failure(error, risk, approved)
    return _tag(result, risk, approved)


def play_publish_track_set(
    profile: str,
    track_aab_paths: dict[str, list[str]],
    release_notes_en_us: str | None = None,
    release_notes: dict[str, str] | None = None,
    status: str = "completed",
    dry_run: bool = True,
) -> dict:
    """Publish phone/Wear form-factor tracks atomically in one Play edit."""
    package_name = _package(profile)
    normalized = {
        track: [str(Path(path).expanduser()) for path in paths]
        for track, paths in track_aab_paths.items()
    }
    if not normalized or any(not paths for paths in normalized.values()):
        return {
            "status": "error",
            "detail": "each track requires at least one AAB path",
            "_mra": {
                "risk": "observe" if dry_run else "contained",
                "human_approved": False,
            },
        }

    approved = False
    all_internal = all(_is_internal(track) for track in normalized)
    risk = "observe" if dry_run else ("contained" if all_internal else "high")
    if not dry_run and not all_internal:
        approved, refusal = _gate(
            "Approve Google Play form-factor release set",
            f"Profile: {profile}\nPackage: {package_name}\nStatus: {status}\n"
            + "\n".join(
                f"{track}: " + ", ".join(paths)
                for track, paths in normalized.items()
            ),
        )
        if not approved:
            return refusal

    try:
        result = play_module.publish_track_bundles(
            package_name,
            {
                track: [Path(path) for path in paths]
                for track, paths in normalized.items()
            },
            status=status,
            release_notes=_notes(release_notes, release_notes_en_us),
            dry_run=dry_run,
        )
    except play_module.PlayError as error:
        return mcp_play_monetization._failure(error, risk, approved)
    return _tag(result, risk, approved)


def play_publish_bundle(
    profile: str,
    aab_path: str,
    track: str = "internal",
    release_notes_en_us: str | None = None,
    release_notes: dict[str, str] | None = None,
    status: str = "completed",
    dry_run: bool = True,
) -> dict:
    """Backward-compatible single-AAB publish surface."""
    package_name = _package(profile)
    approved = False
    risk = "observe" if dry_run else "contained"
    if not dry_run and not _is_internal(track):
        risk = "high"
        approved, refusal = _gate(
            "Approve Google Play release",
            f"Profile: {profile}\nPackage: {package_name}\nTrack: {track}\n"
            f"Status: {status}\nAAB: {Path(aab_path).expanduser()}",
        )
        if not approved:
            return refusal

    try:
        result = play_module.publish_bundle(
            package_name,
            Path(aab_path).expanduser(),
            track=track,
            status=status,
            release_notes=_notes(release_notes, release_notes_en_us),
            dry_run=dry_run,
        )
    except play_module.PlayError as error:
        return mcp_play_monetization._failure(error, risk, approved)
    return _tag(result, risk, approved)


def play_promote(
    profile: str,
    source_track: str,
    target_track: str,
    status: str = "completed",
    user_fraction: float | None = None,
    release_notes: dict[str, str] | None = None,
    dry_run: bool = True,
    version_codes: list[int] | None = None,
) -> dict:
    """Promote a release; non-internal real targets require human approval.

    Pass the dry run's ``version_codes`` to the real call so the approved build is
    the one that ships. Without them, the newest non-draft source release moves.
    ``release_notes`` maps locales to text. Without it the target release has none.
    """
    package_name = _package(profile)
    approved = False
    risk = "observe" if dry_run else "contained"
    if not dry_run and not _is_internal(target_track):
        risk = "high"
        approved, refusal = _gate(
            "Approve Google Play promotion",
            f"Profile: {profile}\nPackage: {package_name}\nFrom: {source_track}\nTo: {target_track}\nVersion codes: {version_codes or 'newest non-draft release on the source track (not pinned)'}\nStatus: {status}\nUser fraction: {user_fraction}",
        )
        if not approved:
            return refusal

    try:
        result = play_module.promote(
            package_name,
            from_track=source_track,
            to_track=target_track,
            version_codes=version_codes,
            status=status,
            user_fraction=user_fraction,
            release_notes=release_notes,
            dry_run=dry_run,
        )
    except play_module.PlayError as error:
        return mcp_play_monetization._failure(error, risk, approved)
    return _tag(result, risk, approved)


def register(server) -> None:
    server.tool()(play_publish_bundle)
    server.tool()(play_publish_bundles)
    server.tool()(play_publish_track_set)
    server.tool()(play_promote)
    mcp_play_management.register(server)
    mcp_reconcile.register(server)
