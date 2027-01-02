%global upstream_commit 41a7f0d673cc0523dbdbf13594340e3b115d5cd2

Name:           material-decoration
Version:        20270101.181011
Release:        1.git41a7f0d%{?dist}
Summary:        Material window decoration and configuration for KWin 6
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://github.com/guiodic/material-decoration
Source0:        https://codeload.github.com/guiodic/material-decoration/tar.gz/%{upstream_commit}#/material-decoration-%{upstream_commit}.tar.gz

BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  jq
BuildRequires:  kdecoration-devel >= 6.6
BuildRequires:  kwin-devel >= 6.6
BuildRequires:  libepoxy-devel
BuildRequires:  libdrm-devel
BuildRequires:  vulkan-loader-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  kf6-kcmutils-devel
BuildRequires:  kf6-kconfig-devel
BuildRequires:  kf6-kconfigwidgets-devel
BuildRequires:  kf6-kcoreaddons-devel
BuildRequires:  kf6-kguiaddons-devel
BuildRequires:  kf6-ki18n-devel
BuildRequires:  kf6-kiconthemes-devel
BuildRequires:  kf6-kservice-devel
BuildRequires:  kf6-kwindowsystem-devel
Requires:       kwin%{?_isa} >= 6.6

%description
An optional Qt 6/C++ window decoration for KWin with an integrated
application menu and search. Installing the package does not select or
activate the decoration, and it does not replace Fedora KDE packages.

%prep
%autosetup -n material-decoration-%{upstream_commit}
# KPlugin derives the decoration ID from materialdecoration.so. Upstream's
# embedded, differently named ID floods System Settings with warnings.
# Keep this conditional on the metadata shape and safe when upstream fixes it.
jq 'del(.KPlugin.Id)' src/material.json > src/material.json.new
mv src/material.json.new src/material.json

%build
%cmake -DFORCE_X11=OFF
%cmake_build

%install
%cmake_install
%find_lang materialdecoration

%check
test "$(jq -r '.KPlugin.Id // empty' src/material.json)" = ""
test -f %{buildroot}%{_libdir}/qt6/plugins/org.kde.kdecoration3/materialdecoration.so
test -f %{buildroot}%{_libdir}/qt6/plugins/org.kde.kdecoration3.kcm/materialdecoration_kcm.so

%files -f materialdecoration.lang
%license LICENSE
%doc README.md
%{_libdir}/qt6/plugins/org.kde.kdecoration3/materialdecoration.so
%{_libdir}/qt6/plugins/org.kde.kdecoration3.kcm/materialdecoration_kcm.so
%{_datadir}/metainfo/materialdecoration_kcm.json
%{_datadir}/applications/*material*desktop

%changelog
* Sat Jan 02 2027 SENEMOS Project <mcc45tr@gmail.com> - 20270101.181011-1.git41a7f0d
- Update pinned upstream master to 41a7f0d673cc0523dbdbf13594340e3b115d5cd2.

* Fri Jan 01 2027 SENEMOS Project <mcc45tr@gmail.com> - 20270101.023511-1.gitd3f91f5
- Update pinned upstream master to d3f91f5e02c2fbc5b7be1f53f751a4ce6bd6b735.

* Thu Dec 31 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261230.222013-1.git0df6791
- Update pinned upstream master to 0df67917b2c09ce9833566ce2619a6555d2cd152.

* Wed Dec 30 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261230.113941-1.git1e016c1
- Update pinned upstream master to 1e016c1ed9e95df9338c065fd1c37f8c73074c42.

* Tue Dec 29 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261229.120414-1.git9f790d6
- Update pinned upstream master to 9f790d6bfb233242cfe7cf57e1609d4a1de9aa7d.

* Thu Dec 24 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261224.100927-1.gita248bac
- Update pinned upstream master to a248bacb40fbda1bbd1f3000ed43c99304fcb4ac.

* Tue Dec 22 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261221.164852-1.git2474eaa
- Update pinned upstream master to 2474eaac816d0e754fe6c64da7539d7632986e40.

* Fri Dec 04 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261203.214007-1.git4670e7a
- Update pinned upstream master to 4670e7a8f004ba17782e688fbb9adb66aa96a989.

* Wed Dec 02 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261201.165621-1.git28cbdfd
- Update pinned upstream master to 28cbdfdfc3dc61f490c120b14c25ff73c6dab5aa.

* Fri Nov 20 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261119.165004-1.git575cf49
- Update pinned upstream master to 575cf49f734a67d5c5facbfa846cc3e2e6de9d95.

* Thu Nov 19 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261119.130138-1.git1eaf863
- Update pinned upstream master to 1eaf8637c64d7647cf095b066d796aa8a4f2ed99.

* Wed Nov 18 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261117.202616-1.gita844126
- Update pinned upstream master to a844126ca209105bcd8e98eb98d801ba8e15a2e0.

* Tue Nov 17 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261116.175409-1.gita19d7fc
- Update pinned upstream master to a19d7fc8fa33634c72f2cc5f5d487cfdb1e1600a.

* Sun Nov 15 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261114.130329-1.gitb109b66
- Update pinned upstream master to b109b66c097501efb40f5ab7aa534c8b45a99465.

* Sat Nov 14 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261114.115421-1.git1b98a71
- Update pinned upstream master to 1b98a7120cf97961c95127baccf8f5d745858ad2.

* Fri Nov 13 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261113.122520-1.git90e0c9e
- Update pinned upstream master to 90e0c9e90cc44c8256cd74af0f030c2b10c8aa15.

* Thu Nov 12 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261111.143207-1.gitf1b4dda
- Update pinned upstream master to f1b4dda62ba5e3c62b4038222e80b9d5515bbd60.

* Wed Nov 11 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261111.111642-1.gitefdee30
- Update pinned upstream master to efdee308fb0d27c2856aaf7567b4ad9b2f5bda7d.

* Mon Nov 09 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261108.232018-1.gitcf62d60
- Update pinned upstream master to cf62d6016072b8c4c7fc3ea28a5e0074c752aa1c.

* Sat Nov 07 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261106.192713-1.gitc8fda0f
- Update pinned upstream master to c8fda0f08a98c188855778dc2319a89923238745.

* Fri Nov 06 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261105.181144-1.git3b8ff95
- Update pinned upstream master to 3b8ff9547998302348fd560d8a4929af27cd25e7.

* Thu Nov 05 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261105.121314-1.gitbb34a8b
- Update pinned upstream master to bb34a8bbf1601695086cca8094c016c66f936550.

* Wed Nov 04 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261103.232425-1.git1de4803
- Update pinned upstream master to 1de48031be33e83e8a03c3f11732c5a654fe80e6.

* Mon Nov 02 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261102.110547-1.gitfa0e6fc
- Update pinned upstream master to fa0e6fc5af906a6fe4d240e8d30854edce92a8ca.

* Fri Oct 30 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261029.122133-1.git4761fe9
- Update pinned upstream master to 4761fe968bc222fe9443deda03f065e7469d4930.

* Thu Oct 29 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261029.113034-1.git495ebb3
- Update pinned upstream master to 495ebb322f977238eb21d27abc3d9db5751e57b8.

* Tue Oct 27 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261027.092512-1.gitc7cff8f
- Update pinned upstream master to c7cff8f674a1d29b4f6a232461a2dfe83457b1dc.

* Sun Oct 25 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261024.183512-1.gita8cf123
- Update pinned upstream master to a8cf1238ddb1f7d8a7602d2b4c84c0febddf7016.

* Sat Oct 24 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261023.170806-1.git1a067b9
- Update pinned upstream master to 1a067b9c0fc92454de16287cc761db91b8d6026f.

* Fri Oct 23 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261022.191501-1.gite01f94c
- Update pinned upstream master to e01f94c5c01bbfa066e4c2a6351c36f2feec0b8c.

* Thu Oct 22 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261021.191247-1.git21b6067
- Update pinned upstream master to 21b6067ea6b92cf1d8fea0cc828e613203203117.

* Wed Oct 21 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261020.204322-1.gitf18fea7
- Update pinned upstream master to f18fea7006a6ee683b6cf1873d93514752775a97.

* Mon Oct 19 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261018.161903-1.git641de1a
- Update pinned upstream master to 641de1ac0ee8b36ac38577d463c77b9ae6966dd8.

* Sun Oct 18 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261017.124933-1.git5999272
- Update pinned upstream master to 599927277eca222edfad2f319d0bc07937befd8c.

* Sat Oct 17 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261016.153351-1.gitd9c4db5
- Update pinned upstream master to d9c4db544164677758e0ff885ee681f30577cead.

* Thu Oct 15 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261014.155650-1.git98b9a30
- Update pinned upstream master to 98b9a30e45d486f0c81caf263507de794ea7346d.

* Tue Oct 13 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261012.133806-1.git7379d70
- Update pinned upstream master to 7379d70f3af62039a4fca922d8af1c2077c6330d.

* Mon Oct 12 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261012.123438-1.git874b9ad
- Update pinned upstream master to 874b9adccf128691eedf06e1bb38740a0a3f0cc4.

* Sun Oct 04 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261003.212204-1.git0b77825
- Update pinned upstream master to 0b778253ad6c8eb7fc227bd9d486515c00cdf377.

* Sat Oct 03 2026 SENEMOS Project <mcc45tr@gmail.com> - 20261002.194123-1.git972044b
- Update pinned upstream master to 972044b8148d73d444a0b0baafb32fd786daab88.

* Tue Sep 29 2026 SENEMOS Project <mcc45tr@gmail.com> - 20260928.131945-1.gita5e3ca6
- Update pinned upstream master to a5e3ca6756e9e548cd28ab38416038d2b07d3d69.

* Mon Sep 28 2026 SENEMOS Project <mcc45tr@gmail.com> - 20260928.113020-1.giteb96fde
- Update pinned upstream master to eb96fde952fa84396bb29fcf3681984cfc7f1f35.

* Sat Sep 26 2026 SENEMOS Project <mcc45tr@gmail.com> - 20260918.150131-2.git7bf62f1
- Use KWin's derived plugin ID to avoid repeated metadata warnings.

* Sat Sep 26 2026 SENEMOS Project <mcc45tr@gmail.com> - 20260918.150131-1.git7bf62f1
- Package upstream KWin 6 Material Decoration without changing KDE defaults.
