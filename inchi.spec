#
# Conditional build:
%bcond_without	tests		# executable tests

%define inchi_so_ver 1.07
Summary:	The IUPAC International Chemical Identifier library
Summary(pl.UTF-8):	Biblioteka międzynarodowych identyfikatorów chemicznych IUPAC
Name:		inchi
Version:	1.07.5
Release:	1
License:	MIT
Group:		Libraries
Source0:	https://github.com/IUPAC-InChI/InChI/archive/v%{version}/InChI-%{version}.tar.gz
# Source0-md5:	29fbb28ab61a21346d2349b63ab6de05
Patch0:		%{name}-rpm.patch
URL:		https://www.inchi-trust.org/
BuildRequires:	cmake >= 3.21
%if %{with tests}
BuildRequires:	python3-pytest
%endif
BuildRequires:	rpmbuild(macros) >= 1.605
Requires:	%{name}-libs%{?_isa} = %{version}-%{release}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The IUPAC International Chemical Identifier (InChI(TM)) is a
non-proprietary identifier for chemical substances that can be used in
printed and electronic data sources thus enabling easier linking of
diverse data compilations. It was developed under IUPAC Project
2000-025-1-800 during the period 2000-2004. Details of the project and
the history of its progress are available from the project web site.

This package contains the command line conversion utility.

%description -l pl.UTF-8
IUPAC International Chemical Identifier (InChi(TM)) to niewłasnościowy
międzynarodowy identyfikator dla substancji chemicznych, który można
używać w drukowanych i elektronicznych źródłach danych, co umożliwia
łatwiejsze powiązania w rozmaitych kompilacjach danych. Identyfikator
powstał w ramach projektu IUPAC 2000-025-1-800 w okresie 2000-2004.
Szczegóły projektu i historię postępów można znaleźć na stronie WWW.

Ten pakiet zawiera narzędzie linii poleceń do konwersji.

%package libs
Summary:	The IUPAC International Chemical Identifier library
Summary(pl.UTF-8):	Biblioteka międzynarodowych identyfikatorów chemicznych IUPAC
Group:		Libraries

%description libs
The IUPAC International Chemical Identifier (InChI(TM)) is a
non-proprietary identifier for chemical substances that can be used in
printed and electronic data sources thus enabling easier linking of
diverse data compilations. It was developed under IUPAC Project
2000-025-1-800 during the period 2000-2004. Details of the project and
the history of its progress are available from the project web site.

%description libs -l pl.UTF-8
IUPAC International Chemical Identifier (InChi(TM)) to niewłasnościowy
międzynarodowy identyfikator dla substancji chemicznych, który można
używać w drukowanych i elektronicznych źródłach danych, co umożliwia
łatwiejsze powiązania w rozmaitych kompilacjach danych. Identyfikator
powstał w ramach projektu IUPAC 2000-025-1-800 w okresie 2000-2004.
Szczegóły projektu i historię postępów można znaleźć na stronie WWW.

%package devel
Summary:	Development headers for the InChI library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki InChI
Group:		Development/Libraries
Requires:	%{name}-libs%{?_isa} = %{version}-%{release}

%description devel
This package includes the header files necessary for developing
programs using the InChI library.

%description devel -l pl.UTF-8
Ten pakiet zawiera pliki nagłówkowe potrzebne do tworzenia programów
wykorzystujących bibliotekę InChI.

%package doc
Summary:	Documentation for the InChI library
Summary(pl.UTF-8):	Dokumentacja do biblioteki InChI
Group:		Documentation
Requires:	%{name} = %{version}-%{release}
BuildArch:	noarch

%description doc
This package contains user documentation for the InChI software and
InChI library API reference for developers.

%description doc -l pl.UTF-8
Ten pakiet zawiera dokumentację użytkownika do oprogramowania InChI
oraz dokumentację API biblioteki InChI dla programistów.

%prep
%setup -q -n InChI-%{version}
%patch -P0 -p1

%build
%cmake -S INCHI-1-SRC/INCHI_API/demos/mol2inchi/src -B build-lib

%{__make} -C build-lib

%cmake -S INCHI-1-SRC/INCHI_EXE/inchi-1/src -B build-exe

%{__make} -C build-exe

%if %{with tests}
# test_io needs rdkit, which PLD does not ship
cd INCHI-1-TEST
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTHONPATH=$(pwd)/src:$(pwd)/tests/test_executable \
%{__python3} -m pytest tests/test_executable \
	--ignore=tests/test_executable/test_io.py \
	--exe-path=$(pwd)/../build-exe/bin/inchi-1
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_bindir},%{_libdir},%{_includedir}/inchi}

install -p build-exe/bin/inchi-1 $RPM_BUILD_ROOT%{_bindir}
install -p build-lib/bin/mol2inchi $RPM_BUILD_ROOT%{_bindir}
install -p build-lib/bin/libinchi.so.%{version} $RPM_BUILD_ROOT%{_libdir}
ln -s libinchi.so.%{version} $RPM_BUILD_ROOT%{_libdir}/libinchi.so.%{inchi_so_ver}
ln -s libinchi.so.%{inchi_so_ver} $RPM_BUILD_ROOT%{_libdir}/libinchi.so
cp -p INCHI-1-SRC/INCHI_BASE/src/{inchi_api,ixa}.h $RPM_BUILD_ROOT%{_includedir}/inchi

%clean
rm -rf $RPM_BUILD_ROOT

%post	libs -p /sbin/ldconfig
%postun	libs -p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/inchi-1
%attr(755,root,root) %{_bindir}/mol2inchi

%files libs
%defattr(644,root,root,755)
%doc LICENSE INCHI-1-SRC/readme.txt
%{_libdir}/libinchi.so.%{version}
%ghost %{_libdir}/libinchi.so.%{inchi_so_ver}

%files devel
%defattr(644,root,root,755)
%{_libdir}/libinchi.so
%{_includedir}/inchi

%files doc
%defattr(644,root,root,755)
%doc INCHI-1-DOC/*
