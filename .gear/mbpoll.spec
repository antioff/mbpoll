# mbpoll.spec - command line Modbus master (RTU and TCP),
# packaged for ALT Linux p11 (AltLinux).
#
# NOTE (ASCII header): rpmbuild in ALT checks the beginning of a spec file
# and refuses it ("does not appear to be a specfile") when it contains
# non-ASCII bytes. This English header is therefore kept longer than 1 KiB
# and all detailed comments in Russian follow below it. Do not shorten it
# and do not put Russian text above the line of dashes.
#
# Package summary: mbpoll is a command line utility to communicate
# with Modbus slave devices over RTU (RS-485/RS-232 serial line, for
# example the OWEN AC4 USB to RS-485 converter) or TCP (for example the
# Hi-Flying HF2211, HF5111A and Elfin EW11A/EE11A serial device servers
# in Modbus TCP gateway mode). It reads and writes coils, discrete inputs
# and registers and is handy for checking PLCs, meters and sensors.
#
# Upstream: https://github.com/epsilonrt/mbpoll (GPL-3.0-or-later).
# The gear repo is a clone of upstream; branch afalina starts at the
# upstream tag and adds only .gear/, README-AFALINA.md and
# update-sources.sh. The tar rule packs the upstream tag.
#
# Build: ~/aflinux/git/RPM/build-gear.sh mbpoll (hasher p11).
# Update: ./update-sources.sh [-c] (merges the newest upstream tag, sets
# Version and Release, adds a changelog entry, tags the commit).
# Maintainer notes: README-AFALINA.md in this repository.
# -------------------------------------------------------------------------
# Пакет mbpoll: мастер Modbus из командной строки (RTU через RS-485 и
# RS-232, TCP через шлюзы Hi-Flying). Примеры:
#   mbpoll -m rtu -b 9600 -P none -a 1 -r 1 -c 10 /dev/ttyUSB0
#   mbpoll -m tcp -a 1 -r 1 -c 10 192.168.1.50
# libmodbus берётся системная (libmodbus-devel из p11, нужна 3.1.7+),
# встроенная копия в upstream есть только для Windows.

Name: mbpoll
Version: 1.5.4
Release: alt1
Summary: Command line Modbus master (RTU and TCP)
License: GPL-3.0-or-later
Group: Communications
Url: https://github.com/epsilonrt/mbpoll
Packager: antioff <nobody@altlinux.org>

Source0: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake gcc pkg-config libmodbus-devel

%description
mbpoll is a command line utility to communicate with Modbus slave
devices over RTU (serial line, RS-485 or RS-232) or TCP. It can read
and write coils, discrete inputs, input and holding registers, and poll
them periodically.

%prep
%setup
# версия в CMakeLists.txt upstream отстаёт от тега (1.5.3 в теге v1.5.4):
# ставим версию пакета, её показывает mbpoll -V
sed -i '/^project(mbpoll/,/VERSION/s/VERSION [0-9.]*/VERSION %version/' CMakeLists.txt

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%doc COPYING README.md AUTHORS
%_bindir/mbpoll
%_man1dir/mbpoll.1*

%changelog
* Sun Dec 20 2026 antioff <nobody@altlinux.org> 1.5.4-alt1
- Initial build for p11 (AltLinux) from upstream tag v1.5.4.
