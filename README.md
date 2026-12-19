# Hik Monitor

A Linux desktop app for viewing and recording Hikvision, Safire and ONVIF NVR cameras.
I wrote it for my own NVR because iVMS-4200 has no proper Linux build.

![Hik Monitor](flatpak/screenshots/1.png)

## Features

- Live view with 1×1, 2×2, 3×3, 4×4, 1+3 and 1+7 grid layouts
- Recording playback with timeline scrubbing and 0.25×–8× speed
- Multiple NVRs, drag any camera into any grid cell
- Native Hikvision/Safire (HCNetSDK), generic ONVIF, and manual RTSP
- Hik-Connect cloud: sign in with your Hik-Connect account and watch live view
  and recordings from anywhere — no port forwarding, no SDK
- GPU-accelerated decoding via VAAPI when available
- Dark theme

ONVIF and RTSP cameras work without any SDK. For native Hikvision/Safire devices
the app uses the Hikvision HCNetSDK, which it offers to download on first use.

## Install

### Flatpak (any distro)

Grab `Hik-monitor-x86_64.flatpak` from the [latest release](https://github.com/manutdsnake/Hik-monitor/releases/latest):

```bash
flatpak remote-add --if-not-exists --user flathub https://flathub.org/repo/flathub.flatpakrepo
flatpak install --user ./Hik-monitor-x86_64.flatpak
flatpak run io.github.manutdsnake.Hik-monitor
```

### Debian / Ubuntu

```bash
curl -fsSL https://raw.githubusercontent.com/manutdsnake/Hik-monitor/main/install.sh | bash
```

### From source

```bash
sudo apt install ffmpeg python3 python3-pip python3-venv
git clone https://github.com/manutdsnake/Hik-monitor.git
cd Hik-monitor
pip install PyQt5 requests opencv-python numpy pycryptodome
pip install pyezvizapi   # Hik-Connect cloud streaming (Python 3.12+)
python3 hik_monitor2.py
```

## Usage

Click **+** in the sidebar to add a device:

- **NVR (Hikvision / Safire)** — IP, port, username, password
- **Scan ONVIF network** — auto-discover ONVIF cameras
- **Manual RTSP URL** — anything else
- **Hik-Connect account (cloud)** — the email/phone and password you use in the
  Hik-Connect mobile app

Click **Save**, then **Connect All**. Cameras appear in the sidebar. By default,
streams in the visible grid start automatically; cameras can also be clicked or
dragged into grid cells.

## Application settings

The app reads optional preferences from the `settings` object in its config file.
The defaults are tuned for a standard four-channel DVR: show four cameras in a
2×2 grid, start their live streams automatically, and use the main (HD) stream.
Change these settings for DVRs with a different number of channels or for lower
bandwidth use.

| Setting | Default | Description |
| --- | --- | --- |
| `max_cameras_per_device` | `4` | Maximum cameras shown per device; `0` means unlimited. |
| `default_layout` | `2x2` | Initial live-view grid layout. |
| `auto_start_live` | `true` | Start visible streams when a device connects. |
| `stream_quality` | `main` | Use the main HD stream; `sub` selects lower bandwidth. |
| `display_scale` | `1.3` | Qt display scale; `null` uses the platform default. |

Native installs use `~/.hikvision_monitor.json`; Flatpak installs use
`$XDG_CONFIG_HOME/hik-monitor/devices.json` (normally
`~/.config/hik-monitor/devices.json`). Existing config files without a `settings`
object continue to work. The app preserves these preferences when it saves
device changes.

```json
{
  "settings": {
    "max_cameras_per_device": 4,
    "default_layout": "2x2",
    "auto_start_live": true,
    "stream_quality": "main",
    "display_scale": 1.3
  },
  "devices": []
}
```

- `max_cameras_per_device`: show at most this many cameras per device; use `0`
  to show all discovered cameras.
- `default_layout`: one of `1x1`, `2x2`, `3x3`, `4x4`, `1+3`, or `1+7`.
- `auto_start_live`: start visible grid streams when a device connects.
- `stream_quality`: `main` for HD streams or `sub` for lower bandwidth.
- `display_scale`: a number from `0.5` to `3.0` (for example, `1.3`); `null`
  keeps Qt's platform default. The default is `1.3`. An explicitly set
  `QT_SCALE_FACTOR` environment variable takes precedence over this setting.

Missing or invalid values fall back to the defaults shown above. Restart the app
after changing `display_scale`.

## App icon

The app icon uses an outdoor bullet-camera SVG from
[SVG Repo](https://www.svgrepo.com/svg/490031/bullet-camera), marked CC0. The
repository keeps the downloaded source at `icons/bullet-camera-source.svg`
and the adapted app icon at `icons/hik-monitor-bullet-camera.svg`.

## Hik-Connect cloud

Devices on your Hik-Connect account can be viewed through the Hikvision cloud
relay, the same way the mobile app does it: live view (main and sub stream,
H.264/H.265), recording search and playback from the NVR's disk, and cloud
snapshots. Useful for an NVR at another location without a VPN or open ports.

- It uses the unofficial Hik-Connect API — it may break if Hikvision changes it.
  Use it with your own account and devices.
- Only an MD5 hash of the password is stored (that is all the API ever receives).
- If sign-in asks for a CAPTCHA, log in once in the official app, then retry.
- Devices with video encryption turned on (the "Stream Encryption" / verification
  code setting) are supported: the first time you open one, the app asks for its
  verification code — the one printed on the device label, or the one you set in
  the Hik-Connect app. It is stored per device (in the same config file as your
  login, readable only by you) and works for live view, playback and previews.
  Tested with an H.265 NVR; H.264 devices use the same scheme but are untested.

The cloud stream transport comes from [pyezvizapi](https://pypi.org/project/pyezvizapi/)
(Apache-2.0); parts of the REST and RTP handling are adapted from
[hikcloudstream](https://pypi.org/project/hikcloudstream/) (Apache-2.0).

## Hikvision SDK

Native Hikvision/Safire live view and playback use the Hikvision HCNetSDK
(proprietary, owned by Hikvision). It isn't bundled — when you add such a device,
the app downloads and installs it into `~/.local/share/hik-monitor/sdk`. ONVIF and
RTSP cameras don't need it.

The app looks for the SDK at `HIKVISION_SDK_PATH`, then `~/Desktop/sdk/lib`, then
the auto-install location.

## Tested on

| Device | Status |
|---|---|
| DS-7604NI-K1/4P | Working (LAN + Hik-Connect) |
| DS-7608NI-Q1 | Working (LAN + Hik-Connect) |
| Safire SF-NVR3104-W (Hikvision-OEM) | Playback |
| O-KAM / generic ONVIF | Working |

Runs on Ubuntu/Kubuntu with AMD and NVIDIA GPUs.

## Notes

This is a personal project. It works for my setup; if something's broken for yours,
open an issue with your NVR model and firmware, or send a PR.

## License

MIT — see [LICENSE](LICENSE). The Hikvision SDK libraries are owned by Hikvision
and remain subject to their own terms.
