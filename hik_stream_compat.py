"""Compatibility exports for Hik Monitor and newer pyezvizapi layouts."""

from pyezvizapi.streaming.cloud.protocol import (
    VtmStreamClient,
    VtmChannel,
    StreamTransport,
    build_vtm_url,
    detect_transport,
    rtp_payload,
    decrypt_hikvision_ps_video,
)

__all__ = [
    "VtmStreamClient",
    "VtmChannel",
    "StreamTransport",
    "build_vtm_url",
    "detect_transport",
    "rtp_payload",
    "decrypt_hikvision_ps_video",
]
