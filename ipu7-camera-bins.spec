%global commit 0525cdfb501b56dcffbacd4e46a13c63ab0f2866
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global date 20261021

%global debug_package %{nil}

Name:           ipu7-camera-bins
Summary:        Proprietary image processing libraries for MIPI cameras through the Intel IPU7
Version:        0^%{date}git%{shortcommit}
Release:        1%{?dist}
License:        Proprietary
URL:            https://github.com/intel/ipu7-camera-bins
ExclusiveArch:  x86_64

Source0:        %{url}/archive/%{commit}/%{name}-%{shortcommit}.tar.gz

BuildRequires:  xz

Requires:       intel-vsc-firmware
Requires:       intel-ipu8-firmware = %{version}-%{release}

%description
This provides the necessary binaries for Intel IPU7, including library and
firmware. It supports MIPI cameras through the IPU7 on Intel Lunar Lake and
Panther Lake platforms.

%package devel
Summary:        IPU7 header files for development.
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
This provides the necessary header files for IPU7 development.

%package -n intel-ipu8-firmware
Summary:        Firmware for the Intel IPU8
License:        Redistributable, no modification permitted
BuildArch:      noarch
Requires:       intel-vsc-firmware

%description -n intel-ipu8-firmware
This provides the firmware for the Intel IPU8, supporting MIPI cameras through
the IPU8 on Intel platforms.

%prep
%autosetup -n %{name}-%{commit}
sed -i \
    -e "s|libdir=\${exec_prefix}/lib|libdir=\${prefix}/%{_lib}|g" \
    lib/pkgconfig/*.pc

%install
mkdir -p %{buildroot}%{_includedir}/
mkdir -p %{buildroot}%{_libdir}/
cp -pr include/* %{buildroot}%{_includedir}/
cp -pP lib/lib*.so* %{buildroot}%{_libdir}/
cp -pr lib/pkgconfig %{buildroot}%{_libdir}/
chmod 755 %{buildroot}%{_libdir}/*.so.*

# IPU8 firmware, the IPU7 firmware is provided by intel-vsc-firmware
mkdir -p %{buildroot}%{_prefix}/lib/firmware/intel/ipu
install -p -m 0644 lib/firmware/intel/ipu/ipu8_fw.bin \
    %{buildroot}%{_prefix}/lib/firmware/intel/ipu/
xz %{buildroot}%{_prefix}/lib/firmware/intel/ipu/ipu8_fw.bin

%files
%license LICENSE
%doc *.md
%{_libdir}/*.so.*

%files devel
%{_includedir}/*
%{_libdir}/pkgconfig/*
%{_libdir}/*.so

%files -n intel-ipu8-firmware
%license LICENSE
%{_prefix}/lib/firmware/intel/ipu/ipu8_fw.bin.xz

%changelog
* Fri Oct 30 2026 Simone Caronni <negativo17@gmail.com> - 0^20261021git0525cdf-1
- Update to latest snapshot.

* Wed Aug 12 2026 Simone Caronni <negativo17@gmail.com> - 0^20260717gitadf5552-1
- Update to latest snapshot.

* Wed Jul 08 2026 Simone Caronni <negativo17@gmail.com> - 0^20260617gitd235697-3
- Ship all Markdown documentation files.

* Wed Jul 08 2026 Simone Caronni <negativo17@gmail.com> - 0^20260617gitd235697-2
- Depend on intel-ipu8-firmware.

* Wed Jul 08 2026 Simone Caronni <negativo17@gmail.com> - 0^20260617gitd235697-1
- First build.
