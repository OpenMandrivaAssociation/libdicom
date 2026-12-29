%define major		1
%define libname		%mklibname dicom %{major}
%define develname	%mklibname dicom -d

Summary:	C library and tools for reading DICOM files
Name:		libdicom
Version:	1.3.0
Release:	1
License:	MIT
Group:		Graphics
URL:		https://github.com/ImagingDataCommons/libdicom
Source0:	https://github.com/ImagingDataCommons/libdicom/releases/download/v%{version}/%{name}-%{version}.tar.xz
BuildSystem:	meson
BuildRequires:	uthash-devel
BuildRequires:	pkgconfig(check)

%description
libdicom reads DICOM medical imaging files and can fetch individual frames
of pixel data without loading the whole file. OpenSlide 4 uses it to read
DICOM whole-slide images.

%package -n %{libname}
Summary:	C library for reading DICOM files
Group:		System/Libraries

%description -n %{libname}
The libdicom library reads DICOM data sets and individual frames of pixel data.

%files -n %{libname}
%{_libdir}/libdicom.so.%{major}*

%package -n %{develname}
Summary:	Development files for libdicom
Group:		Development/C
Requires:	%{libname} = %{EVRD}
Provides:	%{name}-devel = %{EVRD}

%description -n %{develname}
Headers and pkg-config data for building programs that use libdicom.

%files -n %{develname}
%{_includedir}/dicom/
%{_libdir}/libdicom.so
%{_libdir}/pkgconfig/libdicom.pc

%files
%doc README.md
%license LICENSE
%{_bindir}/dcm-*
%{_mandir}/man1/dcm-*.1*

%check
%meson_test
