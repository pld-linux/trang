Summary:	Application for converting different XML schema languages to and from RELAX NG
Summary(pl.UTF-8):	Aplikacja do konwersji różnych języków schematów XML na i z RELAX NG
Name:		trang
Version:	20241231
Release:	1
License:	BSD
Group:		Applications/Text
#Source0Download:	https://github.com/relaxng/jing-trang/releases
Source0:	https://github.com/relaxng/jing-trang/releases/download/V%{version}/%{name}-%{version}.zip
# Source0-md5:	2286b029775b6bf8b1a67df1579e9b02
URL:		https://relaxng.org/jclark/trang.html
Requires:	jre
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Trang is an application for converting different XML schema languages
to and from RELAX NG.

%description -l pl.UTF-8
Trang to aplikacja do konwersji różnych języków schematów XML na i z
RELAX NG.

%prep
%setup -q

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_bindir},%{_javadir}}

install trang.jar $RPM_BUILD_ROOT%{_javadir}

cat >$RPM_BUILD_ROOT%{_bindir}/trang <<'EOF'
#!/bin/sh

java -jar %{_javadir}/trang.jar "$@"
EOF

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc copying.txt trang-manual.html
%attr(755,root,root) %{_bindir}/trang
%{_javadir}/trang.jar
