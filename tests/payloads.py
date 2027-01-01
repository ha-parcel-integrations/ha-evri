"""Synthetic Evri payloads preserving the live-confirmed schema."""

from __future__ import annotations

ACTIVE_CODE = "H00AAA0000000001"
DELIVERED_CODE = "H00AAA0000000002"
POSTCODE = "SW1A1AA"


def event(
    stage: str, timestamp: str, point: str = "HUB", eta: dict | None = None
) -> dict:
    """Build one privacy-safe tracking event."""
    return {
        "dateTime": timestamp,
        "trackingStage": {"trackingStageCode": stage},
        "trackingPoint": {"trackingPointCode": point, "description": "discard me"},
        "eta": eta,
    }


def active_sample(code: str = ACTIVE_CODE, stage: str = "4_COURIER") -> dict:
    """Build an active synthetic parcel response."""
    return {
        "_configuredTrackingCode": code,
        "discriminator": "REDACTED",
        "creationDate": "2026-09-17T10:00:00Z",
        "serviceType": "STANDARD",
        "returnParcel": False,
        "parcelShopDelivery": stage in {"4_SHOP", "4_LOCKER"},
        "collectionParcel": False,
        "sender": {"displayName": "Example Sender", "clientId": 999},
        "recipient": {"name": "Must Not Ship"},
        "trackingEvents": [
            event(stage, "2026-09-18T12:00:00Z", "COURIER_DELIVERY"),
            event("1", "2026-09-17T10:00:00Z", "EXPECTED"),
        ],
    }


def delivered_sample(code: str = DELIVERED_CODE) -> dict:
    """Build a delivered synthetic parcel response."""
    sample = active_sample(code, "5_COURIER")
    sample["trackingEvents"].insert(0, event("4_COURIER", "2026-09-18T08:00:00Z"))
    return sample


def pickup_sample(code: str = ACTIVE_CODE) -> dict:
    """Build a parcel waiting at a pickup point."""
    return active_sample(code, "4_SHOP")


def winter_sample(code: str = ACTIVE_CODE) -> dict:
    """Build a winter (GMT) in-flight parcel with a one-hour eta window.

    Live-confirmed shape, redacted: the eta rides on the ONEHOURDELIVERY
    scan and every other event carries eta=null. In winter 11:00Z is 11:00
    local, so this sample alone cannot distinguish UTC from local time.
    """
    sample = active_sample(code, "4_COURIER")
    sample["creationDate"] = "2026-12-28"
    sample["trackingEvents"] = [
        event(
            "4_COURIER",
            "2026-12-31T11:02:28Z",
            "ONEHOURDELIVERY_1100_1200",
            eta={"start": "2026-12-31T11:00:00Z", "end": "2026-12-31T12:00:00Z"},
        ),
        event("4_COURIER", "2026-12-31T09:44:50Z", "COURIER_DELIVERY"),
        event("3", "2026-12-31T06:24:49Z", "LOCAL_DEPOT"),
        event("1", "2026-12-28T21:11:36Z", "EXPECTED"),
    ]
    return sample


def summer_sample(code: str = ACTIVE_CODE) -> dict:
    """Build a summer (BST) in-flight parcel with a two-hour eta window.

    Live-confirmed shape, redacted: the courier advertises 14:30-16:30 local
    while the eta reads 13:30Z-15:30Z — proof the eta is true UTC (BST is
    UTC+1), not local wall-clock mislabelled as Z.
    """
    sample = active_sample(code, "4_COURIER")
    sample["creationDate"] = "2025-06-30"
    sample["trackingEvents"] = [
        event(
            "4_COURIER",
            "2025-07-05T11:01:36Z",
            "DELIVERY_1430_1630",
            eta={"start": "2025-07-05T13:30:00Z", "end": "2025-07-05T15:30:00Z"},
        ),
        event("4_COURIER", "2025-07-05T10:48:39Z", "COURIER_DELIVERY"),
        event("3", "2025-07-05T02:14:54Z", "LOCAL_DEPOT"),
        event("1", "2025-06-30T10:14:10Z", "EXPECTED"),
    ]
    return sample


def delivered_eta_sample(code: str = ACTIVE_CODE) -> dict:
    """Build the winter eta parcel after its delivery scan arrives.

    Mirrors the live winter response: the 5_COURIER/LEFT_PORCH scan is the
    latest event and carries eta=null, so the window must be blanked.
    """
    sample = winter_sample(code)
    sample["trackingEvents"].insert(
        0, event("5_COURIER", "2026-12-31T11:27:15Z", "LEFT_PORCH")
    )
    return sample
