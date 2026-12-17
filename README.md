# Dialog NG

**Fedora 44 and 45: there are ready-made packages on COPR**, no building needed:

```
sudo dnf copr enable morzilla/desktop-ng
sudo dnf install dialog-ng
```

Log out and in again to get the new dialog. The same repository has the rest of the NG desktop: `breeze-ng`, `dolphin-ng`, `dialog-ng`, `neoline-icons` ([project page](https://copr.fedorainfracloud.org/coprs/morzilla/desktop-ng/)).

**Kubuntu 26.04: there are packages in a PPA too**:

```
sudo add-apt-repository ppa:mori-daniele/desktop-ng
sudo apt install dialog-ng
```

The same PPA has `breeze-ng`, `dolphin-ng`, `dialog-ng`, `neoline-icons`, `ng-recent` and `ng-fsevents` ([project page](https://launchpad.net/~mori-daniele/+archive/ubuntu/desktop-ng)).

KDE's file dialog — the one every KDE app opens to pick or save a file, and that Firefox, Chrome and
Flatpak apps get through the desktop portal — with:

| Dark | Light |
|---|---|
| <img src="screenshots/dialog-dark.png" width="420" alt="Dialog NG with Breeze NG's Aurora Glass, dark: the strip with the kinds of file, the rows, the glass sidebar"> | <img src="screenshots/dialog-light.png" width="420" alt="Dialog NG with Breeze NG's Aurora Glass, light"> |

It looks and works like [Dolphin NG](https://github.com/Morzilla/dolphin-ng):

- **rows**: every file with Dolphin NG's drawing of its kind (a page, a sheet, lines of code, a waveform, a
  box, a folder with how many items it holds) or its own preview, its name, type and size, and how long ago it
  changed; two lines or compact, and **Ctrl + wheel** makes them larger or smaller. KDE's columns and icons are
  still in the View menu;
- **a quick preview**: rest the pointer on a file and a large picture of it shows beside the list (at once,
  or after the delay you choose; small, medium or large);
- **one strip above the files**: the kinds of file present in the folder as chips, each with its icon and how
  many there are (narrower: only the icons and the numbers; narrower still, a Filters button with a menu); on
  the right the sorting (by name, size, type, date modified or **date created**), the view and the groups;
- **groups**: titles between the rows, following the sort order (Today, Yesterday, This week…);
- **pinned items**: what is pinned in Dolphin NG comes first in its folder, and has its own section in the
  sidebar;
- **a glass sidebar**: the places on a card that shows the desktop blurred behind it (with a compositor that
  blurs; a tinted panel otherwise), titles as pills, the filters with their counts, the disk's usage at the
  foot.

![The quick preview](screenshots/quick-preview.png)

**Recent Files that tell what happened.** With [ng-recent](https://github.com/Morzilla/ng-recent) installed, the
"Recent Files" place is the view Dolphin NG has for it: one card per file under the day it happened, with what
happened to it, the application that did it, its size and the time. Things done in one go (an archive unpacked, a
folder of files saved together) are one card that opens in place on its files. A click on a file names it, a
double click chooses it; a folder or an operation leads to its folder. The strip says what to see: **Created**,
**Modified**, **Opened** (each on or off), **By me** or **By others** (what programs did on their own), then the
kinds of file, and only what the application's own filter lets through is shown. With the
[ng-fsevents](https://github.com/Morzilla/ng-fsevents) service the list also has what programs changed anywhere
in the home, and which program. KDE's own list comes back with `RecentLegacy=true`, and "Recent Locations" with
`RecentLocations=true`, in the `[View]` group of `~/.config/dialog-ngrc`, or without editing the file from
Dolphin NG's settings (NG → Recent Files), which the dialog follows. A dialog that asks for a folder keeps
the plain list. The place is there also in the dialogs that allow only local files (the ones the desktop portal
shows for Flatpak applications, browsers, Telegram): what it lists are local files, and each is given back as one.

![Recent Files in the Open window](screenshots/recent-files.png)

The settings are shared by every application (`~/.config/dialog-ngrc`); Dolphin NG's settings page has them
too (NG → Previews → Open/Save window): the quick preview, its delay and its size (`QuickPreview`, `QuickDelay`,
`QuickSize` in the `[View]` group) and the glass sidebar (`Glass` in the `[Sidebar]` group: `Glass=false` turns
the glass off, for the windows opened from then on).

## Dolphin NG

Dialog NG is the file dialog of [Dolphin NG](https://github.com/Morzilla/dolphin-ng), a fork of KDE's file
manager with cards, drawn rows, quick actions, work in progress shown on the files and a glass sidebar: the same
look, so that picking a file in any application feels like Dolphin NG. Items pinned there come first here, and
Dolphin NG's settings page sets this dialog's quick preview and glass sidebar too.

![Dolphin NG](https://raw.githubusercontent.com/Morzilla/dolphin-ng/ng/ng/screenshots/features/home-cards.png)

The labels come from KDE's own translations (KFileMetaData's file categories, KIO's "All Files"), so they
follow the language of the desktop.

Part of the NG desktop, with [Dolphin NG](https://github.com/Morzilla/dolphin-ng),
[Breeze NG](https://github.com/Morzilla/breeze-ng) and [NeoLine](https://github.com/Morzilla/neoline-icons).
The graphical installer of the NG desktop installs it too: it is the tile **Dialog NG** (part `dialog` in the
terminal installer), built into `~/.local/dialog-ng` and active from the next login. What each page and each part
does: [Breeze NG → The graphical installer](https://github.com/Morzilla/breeze-ng/blob/ng/NG.md#the-graphical-installer).

```sh
bash <(curl -fsSL https://raw.githubusercontent.com/Morzilla/breeze-ng/ng/ng/install-gui.sh)
```

<img src="https://raw.githubusercontent.com/Morzilla/breeze-ng/ng/ng/screenshots/installer-parts.png" width="560" alt="The graphical installer: the parts to install, with the Dialog NG tile">

## How it works

Only one library is replaced, `libKF6KIOFileWidgets`. `dialog-ng build` downloads KIO from invent.kde.org
**at the version installed on your system**, applies `dialog-ng.patch`, builds that library alone and puts it
in `~/.local/dialog-ng`. `dialog-ng on` makes the session load it (through `LD_LIBRARY_PATH`, from a
`~/.config/plasma-workspace/env` file) **only while its version matches the system's**: after an update of
KDE Frameworks the stock dialog comes back by itself until you run `dialog-ng build` again.
Nothing outside your home folder is touched.

## Install

    git clone https://github.com/Morzilla/dialog-ng.git
    cd dialog-ng
    ./dialog-ng deps     # KIO's build dependencies (sudo; dnf, apt or pacman)
    ./dialog-ng build    # a few minutes
    ./dialog-ng on       # then log out and in

Try it first in a single app: `./dialog-ng run kwrite`. Back to the stock dialog: `./dialog-ng off`
(from the next login). `./dialog-ng status` shows the built and the system versions.

## Licence

`dialog-ng.patch` changes KIO and is under KIO's licence, LGPL-2.0-or-later; the reader of the translations (`ngcatalogue.h`) is LGPL-2.1-or-later (the drawings of the kinds of file
come from Dolphin NG, by the same author, and are offered here under the same licence as the rest of the patch). The `dialog-ng` script is MIT.
Made by Morzilla with Claude (Anthropic), on top of KDE software.
