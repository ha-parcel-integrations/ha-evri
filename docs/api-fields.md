# API fields

> The `extra` attribute is not in the integration yet. This list shows what it
> will hold.

Every field we know of in the carrier's tracking response, what the integration
uses it for, and whether it is in a parcel's `extra` attribute.

`extra` holds useful details that have no attribute of their own, exactly as the
carrier sends them. A field the carrier leaves empty is not there. The other
fields are left out because the parcel's own attributes already carry them,
because they are personal or secret, or because they only matter to the carrier
itself.

A field the carrier adds later is left out too, and its name is logged once per
restart so it can be given a place here. Missing a field? Open an issue and say
what you want to use it for.

A type is *not confirmed* until we have seen the field in a real response.

## Top level

| Field | Type | In `extra` as | Used by the integration for | Why |
|---|---|---|---|---|
| `_configuredTrackingCode` | string | no | `barcode`, `url` | Added by the integration: the code you typed |
| `uniqueId` | string | no | – | An internal id |
| `discriminator` | string, such as `REDACTED` | no | – | Says whether the carrier hid details |
| `creationDate` | string | `creation_date` | – | When the carrier first registered the parcel |
| `serviceType` | not confirmed | `service_type` | – | Kind of service used |
| `returnParcel` | boolean | `return_parcel` | `status` | Whether this is a return to the sender |
| `parcelShopDelivery` | boolean | no | `pickup` | Already in `pickup` |
| `collectionParcel` | boolean | no | – | What it marks has not been established |
| `recipient` | object | no | – | Personal |

## `sender`

An object: the sender.

| Field | Type | In `extra` as | Used by the integration for | Why |
|---|---|---|---|---|
| `sender.displayName` | string | no | `sender` | Already in `sender` |
| `sender.clientId` | not confirmed | no | – | An internal id |

## `parcelIdentifiers`

A list of objects: the codes of the parcel. `parcelIdentifiers.value` means
`value` on every entry.

| Field | Type | In `extra` as | Used by the integration for | Why |
|---|---|---|---|---|
| `parcelIdentifiers.value` | not confirmed | no | – | Opens something or gives access |
| `parcelIdentifiers.barcode` | not confirmed | no | – | The code you already typed |
| `parcelIdentifiers.urn` | string | no | – | An internal id |

## `trackingEvents`

A list of objects: every scan so far. `trackingEvents.dateTime` means `dateTime`
on every entry. Turn on the parcel history option to get these as the `history`
attribute.

| Field | Type | In `extra` as | Used by the integration for | Why |
|---|---|---|---|---|
| `trackingEvents.dateTime` | string | no | `delivered_at`, `history` | Already in `delivered_at` |

## `trackingEvents.eta`

An object: the expected delivery window of a scan. Most scans leave it empty.

| Field | Type | In `extra` as | Used by the integration for | Why |
|---|---|---|---|---|
| `trackingEvents.eta.start` | string | no | `planned_from` | Already in `planned_from` |
| `trackingEvents.eta.end` | string | no | `planned_to` | Already in `planned_to` |

## `trackingEvents.trackingStage`

An object: the stage of a scan.

| Field | Type | In `extra` as | Used by the integration for | Why |
|---|---|---|---|---|
| `trackingEvents.trackingStage.trackingStageCode` | string, such as `4_COURIER` | no | `status`, `raw_status`, `delivered`, `pickup`, `history` | Already in `status` |

## `trackingEvents.trackingPoint`

An object: the kind of scan.

| Field | Type | In `extra` as | Used by the integration for | Why |
|---|---|---|---|---|
| `trackingEvents.trackingPoint.trackingPointCode` | string, such as `COURIER_DELIVERY` | no | – | An internal code for the kind of scan |
| `trackingEvents.trackingPoint.description` | string | no | – | Free text that can name a person or a place |
