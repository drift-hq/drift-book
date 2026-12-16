# Media Keys, Waybar and System Controls

Drift shows up in your computer's built-in media controls. That means:

* the **play/pause, next and previous keys** on your keyboard control Drift;
* the **current song** appears in your desktop's media widget, lock screen or status bar;
* other programs can see and control Drift.

There is **nothing to turn on**. It just works when Drift is running.

| System | What Drift uses | Where you'll see it |
| --- | --- | --- |
| Linux | MPRIS | GNOME and KDE media widgets, `playerctl`, Waybar, Polybar and others |
| macOS | Now Playing | Control Center, media keys |
| Windows | System Media Transport Controls | The volume flyout, media keys |

## Linux: try it with playerctl

`playerctl` is a little program for controlling players from the terminal. Install it from your distro, then with Drift playing:

```console
$ playerctl -p drift status
Playing
$ playerctl -p drift metadata title
Get Lucky
$ playerctl -p drift next
```

> [!NOTE]
> Depending on your setup, Drift's player name may be `drift` or something like `drift.instance12345`. Run `playerctl -l` to see the exact name, and use that after `-p`. The [reference](ref-mpris.md) explains more.

## Media keys on a tiling window manager

Desktop environments such as GNOME, KDE, XFCE and Cinnamon send media keys to Drift automatically. On a standalone window manager, bind the keys yourself:

**Hyprland** (`hyprland.conf`):

```ini
bindl = , XF86AudioPlay, exec, playerctl play-pause
bindl = , XF86AudioNext, exec, playerctl next
bindl = , XF86AudioPrev, exec, playerctl previous
```

**Sway** or **i3**:

```text
bindsym XF86AudioPlay exec playerctl play-pause
bindsym XF86AudioNext exec playerctl next
bindsym XF86AudioPrev exec playerctl previous
```

## Showing the current song in Waybar

Waybar has a built-in `mpris` module. Add `"mpris"` to one of your module lists (`modules-left`, `modules-center` or `modules-right`) in `~/.config/waybar/config.jsonc`, then define it:

```jsonc
"mpris": {
  "player": "drift",
  "format": "{player_icon} {dynamic}",
  "format-paused": "{status_icon} <i>{dynamic}</i>",
  "dynamic-order": ["artist", "title"],
  "title-len": 30,
  "artist-len": 20,
  "player-icons": { "default": "▶", "drift": "♪" },
  "status-icons": { "paused": "⏸" },
  "on-click": "playerctl -p drift play-pause",
  "on-click-right": "playerctl -p drift next"
}
```

Restart Waybar. The [MPRIS and Waybar Reference](ref-mpris.md) has a second way (a custom module), styling, and fixes for common problems.

## If it doesn't work

* On Linux, a **D-Bus session** must be running. Every normal desktop login has one. If you start Drift over plain SSH or in a minimal container, there may be none. Drift still plays fine; it just can't show up in media controls.
* On Wayland tiling setups, make sure your media key daemon is running.
* Check [Troubleshooting](troubleshooting.md).

## Good to know

Pausing from a media key, a widget or `playerctl` is treated exactly like pressing `Space`. That includes your [hooks](hooks.md) (a `pause` hook will fire).
