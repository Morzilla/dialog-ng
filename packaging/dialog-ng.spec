# SPDX-License-Identifier: MIT
%global commit      b60bc6f65cb08b5cb747ea8ed9dab59911a02c47
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global snapdate    202612301425
# built from the KIO release Fedora ships (44 and 45 have the same one): the patched library must match the installed one
%global kio         6.33.0
%global ngprefix    /opt/ng/dialog-ng

Name:           dialog-ng
Version:        %{kio}^%{snapdate}git%{shortcommit}
Release:        1%{?dist}
Summary:        KDE's file dialog with quick filters and Dolphin NG's look
# the library is KIO's, patched: KIO's licences; the packaging is MIT
License:        LGPL-2.0-or-later AND LGPL-2.1-or-later AND LGPL-2.0-only AND LGPL-2.1-only AND LGPL-3.0-only AND (LGPL-2.1-only OR LGPL-3.0-only) AND GPL-2.0-or-later AND BSD-2-Clause AND BSD-3-Clause AND CC0-1.0 AND MIT
URL:            https://github.com/Morzilla/dialog-ng
Source0:        https://download.kde.org/stable/frameworks/6.33/kio-%{kio}.tar.xz
Source1:        https://raw.githubusercontent.com/Morzilla/dialog-ng/%{commit}/dialog-ng.patch

BuildRequires:  cmake
BuildRequires:  extra-cmake-modules >= %{kio}
BuildRequires:  gcc-c++
BuildRequires:  kf6-rpm-macros
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  cmake(Qt6Core5Compat)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6UiPlugin)
BuildRequires:  cmake(KF6Archive)
BuildRequires:  cmake(KF6Bookmarks)
BuildRequires:  cmake(KF6ColorScheme)
BuildRequires:  cmake(KF6Completion)
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6ConfigWidgets)
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(KF6Crash)
BuildRequires:  cmake(KF6DBusAddons)
BuildRequires:  cmake(KF6DocTools)
BuildRequires:  cmake(KF6GuiAddons)
BuildRequires:  cmake(KF6I18n)
BuildRequires:  cmake(KF6IconThemes)
BuildRequires:  cmake(KF6ItemViews)
BuildRequires:  cmake(KF6JobWidgets)
BuildRequires:  cmake(KF6KDED)
BuildRequires:  cmake(KF6Notifications)
BuildRequires:  cmake(KF6Service)
BuildRequires:  cmake(KF6Solid)
BuildRequires:  cmake(KF6Wallet)
BuildRequires:  cmake(KF6WidgetsAddons)
BuildRequires:  cmake(KF6WindowSystem)
BuildRequires:  cmake(KF6XmlGui)
BuildRequires:  libacl-devel
BuildRequires:  libxml2-devel
BuildRequires:  libxslt-devel
BuildRequires:  pkgconfig(blkid)
BuildRequires:  pkgconfig(mount)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  switcheroo-control
BuildRequires:  zlib-devel
# built for this KIO: with a newer one the session keeps the stock dialog until this package is rebuilt
Requires:       kf6-kio-file-widgets%{?_isa} >= %{kio}
Recommends:     ng-recent

%description
Dialog NG is KDE's file dialog (the one KDE applications open to pick or save
a file, and that Firefox, Chrome and Flatpak applications get through the
desktop portal) with the look and the quick filters of Dolphin NG: rows with
the drawing of each kind of file, filters by kind, groups by date, a glass
sidebar.

Only one library changes, libKF6KIOFileWidgets, built from the same KIO
release Fedora ships and installed under %{ngprefix}. A file in
/etc/xdg/plasma-workspace/env puts it in front of the stock one for the
Plasma session, and only while the two versions match: after an update of
KDE Frameworks the stock dialog comes back until this package is rebuilt.
Log out and in once after installing.

%prep
%setup -q -n kio-%{kio}
patch -p1 --no-backup-if-mismatch < %{SOURCE1}
# the help worker is not needed for the dialog
sed -i 's/^add_subdirectory( help )/# add_subdirectory( help )/' src/kioworkers/CMakeLists.txt

%build
%set_build_flags
cmake -S . -B build -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_INSTALL_PREFIX=%{_prefix} \
      -DBUILD_TESTING=OFF -DBUILD_DESIGNERPLUGIN=OFF -DCMAKE_SKIP_RPATH=ON
cmake --build build --target KF6KIOFileWidgets -j%{?_smp_build_ncpus}

%install
install -d %{buildroot}%{ngprefix}/%{_lib}
cp -a build/bin/libKF6KIOFileWidgets.so.6 build/bin/libKF6KIOFileWidgets.so.%{kio} %{buildroot}%{ngprefix}/%{_lib}/
install -d %{buildroot}%{_sysconfdir}/xdg/plasma-workspace/env
cat > %{buildroot}%{_sysconfdir}/xdg/plasma-workspace/env/dialog-ng.sh <<'EOT'
# Dialog NG: KDE's file dialog with quick filters. Loaded only while it matches the installed KIO: after an
# update of KDE Frameworks the stock library is used again until the dialog-ng package is rebuilt.
ngdlg=/opt/ng/dialog-ng/lib64
if [ -e /usr/lib64/libKF6KIOFileWidgets.so.6 ] && [ -e "$ngdlg/libKF6KIOFileWidgets.so.6" ] &&
   [ "$(basename "$(readlink -f /usr/lib64/libKF6KIOFileWidgets.so.6)")" = "$(basename "$(readlink -f "$ngdlg/libKF6KIOFileWidgets.so.6")")" ]; then
    export LD_LIBRARY_PATH="$ngdlg${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
fi
unset ngdlg
EOT

%files
%license LICENSES/*
%dir /opt/ng
%{ngprefix}
%config(noreplace) %{_sysconfdir}/xdg/plasma-workspace/env/dialog-ng.sh

%changelog
* Wed Dec 30 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.33.0^202612301425gitb60bc6f-1
- The sidebar has one card, not two: the theme's own, up to the window's edges if so set

* Thu Dec 17 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.33.0^202612171527gitb7ceb63-1
- Translations: a .po file per language in the library; Russian
- The program that did something to a recent file, whatever the language

* Wed Dec 16 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.33.0^202612161234gitca0dc37-1
- Built for KDE Frameworks 6.33, which Fedora 44 and 45 have now: with the last packages the stock dialog had come back

* Mon Nov 30 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.32.0^202611301343git533b93a-1
- Recent Files also in the dialogs that allow only local files (desktop portal)

* Mon Nov 30 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.32.0^202611301159git67ee2df-1
- Recent Files as cards by day, with operations that open in place; what happened and by whom in the strip
- A click names the file, a double click chooses it; only what the application's filter lets through is shown

* Sun Nov 29 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.32.0^202611292157git771487f-1
- Recent Files tells what happened lately to files and folders (with ng-recent), under its own name in the location bar
- Selecting a folder in the recent list does not leave the list
- Recommends ng-recent

* Mon Nov 23 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.32.0^202611231940git8dda0a4-1
- Sidebar readable on light schemes

* Mon Nov 23 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.32.0^202611231040git7f7ff36-1
- New Folder button also when a dialog picks a folder through Open

* Mon Nov 16 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.32.0^202611161905git1ff0184-1
- Aurora sidebar opacity, grey accent, breadcrumb hover

* Mon Nov 16 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.32.0^202611161433git0a9c827-1
- The bar as one strip with the kinds of file as chips

* Mon Nov 16 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.32.0^202611161152gitd26d2cc-1
- Aurora port (light and dark), KIO 6.31 on Fedora 44 and 6.32 on Fedora 45

* Sat Nov 14 2026 Morzilla <3956663+Morzilla@users.noreply.github.com> - 6.31.0^202611122309git973ed26-1
- First package
