%global commit c538fdcb224ab877f155726fcf4bcba6580c9d94
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global date 20261123

%global debug_package %{nil}

Name:           ipu7-camera-bins
Summary:        Proprietary image processing libraries for MIPI cameras through the Intel IPU7
Version:        0^%{date}git%{shortcommit}
Release:        1%{?dist}
License:        Proprietary
URL:            https://github.com/intel/ipu7-camera-bins
ExclusiveArch:  x86_64

Source0:        %{url}/archive/%{commit}/%{name}-%{shortcommit}.tar.gz

# The IPU7 and IPU8 firmware is in linux-firmware:
Requires:       intel-vsc-firmware >= 20261124
Obsoletes:      intel-ipu8-firmware < %{version}-%{release}

%description
This provides the necessary binaries for Intel IPU7, including library and
firmware. It supports MIPI cameras through the IPU7 on Intel Lunar Lake and
Panther Lake platforms.

%package devel
Summary:        IPU7 header files for development.
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
This provides the necessary header files for IPU7 development.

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

%files
%license LICENSE
%doc *.md
%{_libdir}/*.so.*

%files devel
%{_includedir}/*
%{_libdir}/pkgconfig/*
%{_libdir}/*.so

%changelog
* Mon Nov 30 2026 Simone Caronni <negativo17@gmail.com> - 0^20261123gitc538fdc-1
- Update to latest snapshot.
- Drop intel-ipu8-firmware, the IPU8 firmware is now in linux-firmware.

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
