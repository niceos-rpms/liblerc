%bcond_with mingw

Name:           liblerc
Version:        4.0.0
Release:        1%{?dist}

Summary:        Library for Limited Error Raster Compression
Summary(ru):    Библиотека LERC для растрового сжатия с ограниченной ошибкой

License:        Apache-2.0
URL:            https://github.com/Esri/lerc
Source0:        https://github.com/Esri/lerc/archive/v%{version}/lerc-%{version}.tar.gz
# RU: Добавление суффикса версии к DLL MinGW.
# EN: Add version suffix to MinGW DLL.
Patch0:         lerc-dllver.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  python3-devel

%if %{with mingw}
BuildRequires:  mingw32-filesystem >= 95
BuildRequires:  mingw32-gcc-c++
BuildRequires:  mingw64-filesystem >= 95
BuildRequires:  mingw64-gcc-c++
%endif

%description
LERC is an open-source image or raster format which supports rapid encoding and
decoding for any pixel type (not just RGB or Byte). Users set the maximum
compression error per pixel while encoding, so the precision of the original
input image is preserved (within user defined error bounds).

%description -l ru
LERC — открытый формат/библиотека для изображений и растровых данных,
поддерживающий быстрое кодирование и декодирование для любых типов пикселей
(не только RGB или Byte). При кодировании задаётся максимальная ошибка
сжатия на пиксель, что сохраняет точность исходных данных в пределах
определённых пользователем допусков.

%package devel
Summary:        Development files for %{name}
Summary(ru):    Файлы для разработки с %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains libraries and header files for developing
applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит библиотеки и заголовочные файлы для разработки
приложений, использующих %{name}.

%if %{with mingw}
%package -n mingw32-%{name}
Summary:        MinGW Windows %{name} library
Summary(ru):    Windows-библиотека %{name} для MinGW
BuildArch:      noarch

%description -n mingw32-%{name}
MinGW-built Windows %{name} library and development files.

%description -l ru -n mingw32-%{name}
Windows-библиотека %{name} (сборка MinGW) и файлы для разработки.

%package -n mingw64-%{name}
Summary:        MinGW Windows %{name} library
Summary(ru):    Windows-библиотека %{name} для MinGW
BuildArch:      noarch

%description -n mingw64-%{name}
MinGW-built Windows %{name} library and development files.

%description -l ru -n mingw64-%{name}
Windows-библиотека %{name} (сборка MinGW) и файлы для разработки.
%endif

%prep
%autosetup -p1 -n lerc-%{version}

# RU: Исправляем окончания строк.
# EN: Fix line endings.
sed -i 's/\r$//' NOTICE README.md doc/MORE.md

%build
%cmake
%cmake_build

%if %{with mingw}
%mingw_cmake
%mingw_make_build
%endif

%install
%cmake_install

%if %{with mingw}
%mingw_make_install
%endif

%{_fixperms} %{buildroot}/*

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%doc README.md CHANGELOG.md NOTICE
%{_libdir}/libLerc.so.4*

%files devel
%doc doc/*
%{_includedir}/Lerc_c_api.h
%{_includedir}/Lerc_types.h
%{_libdir}/libLerc.so
%{_libdir}/pkgconfig/Lerc.pc

%if %{with mingw}
%files -n mingw32-%{name}
%license LICENSE
%{mingw32_bindir}/libLerc-4.dll
%{mingw32_includedir}/Lerc_c_api.h
%{mingw32_includedir}/Lerc_types.h
%{mingw32_libdir}/libLerc.dll.a
%{mingw32_libdir}/pkgconfig/Lerc.pc

%files -n mingw64-%{name}
%license LICENSE
%{mingw64_bindir}/libLerc-4.dll
%{mingw64_includedir}/Lerc_c_api.h
%{mingw64_includedir}/Lerc_types.h
%{mingw64_libdir}/libLerc.dll.a
%{mingw64_libdir}/pkgconfig/Lerc.pc
%endif

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 4.0.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
