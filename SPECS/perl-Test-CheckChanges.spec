# RU: По умолчанию опциональные (авторские) тесты отключены; включаются сборщиком явно:
# RU:   --with perl_Test_CheckChanges_enables_optional_test
# EN: Optional (author) tests are disabled by default; enable explicitly with:
# EN:   --with perl_Test_CheckChanges_enables_optional_test
%bcond_with perl_Test_CheckChanges_enables_optional_test

Name:           perl-Test-CheckChanges
Version:        0.14
Release:        1%{?dist}
Summary:        Check that the Changes file matches the distribution
Summary(ru):    Проверка соответствия файла Changes текущей версии

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Test-CheckChanges
Source0:        https://cpan.metacpan.org/modules/by-module/Test/Test-CheckChanges-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Не тащим зависимости из POD/документации и не создаём «docfile»-requires/provides.
# EN: Do not pull deps from POD/docs and avoid docfile requires/provides.
%{?perl_default_filter}

BuildRequires:  coreutils
BuildRequires:  perl
BuildRequires:  perl(Carp)
BuildRequires:  perl(Cwd)
BuildRequires:  perl(English)
BuildRequires:  perl(File::Basename)
BuildRequires:  perl(File::Glob)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(Module::Build)
BuildRequires:  perl(Module::Build::Version)
BuildRequires:  perl(Test::Builder)
BuildRequires:  perl(Test::More) >= 0.88
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

%if %{with perl_Test_CheckChanges_enables_optional_test}
BuildRequires:  perl(Perl::Critic::Policy::NamingConventions::Capitalization)
BuildRequires:  perl(Perl::Critic::Policy::ValuesAndExpressions::ProhibitMagicNumbers)
BuildRequires:  perl(Test::Exception)
BuildRequires:  perl(Test::Perl::Critic)
BuildRequires:  perl(Test::Pod) >= 1.00
BuildRequires:  perl(Test::Pod::Coverage) >= 1.00
%endif

Requires:       perl(Module::Build::Version)

%description
This module checks that your Changes file has an entry for the current version
of the module being tested. Version information is taken from Module::Build
data (or from the Makefile if not found). It then opens Changes/CHANGES and
parses it for version numbers. If one and only one matches, the test passes;
otherwise it fails with diagnostic output.

%description -l ru
Модуль проверяет, что в файле Changes (или CHANGES) есть запись для текущей
версии дистрибутива. Версия берётся из данных Module::Build (Build), а если
они недоступны — из Makefile. Далее файл Changes парсится на номера версий:
если ровно одна версия совпала с текущей — тест проходит, иначе падает и
печатает диагностику.

%prep
%setup -q -n Test-CheckChanges-%{version}

%build
%{__perl} Build.PL --installdirs=vendor
./Build

%install
%{__rm} -rf %{buildroot}

./Build install --destdir=%{buildroot} --create_packlist=0

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%if %{with perl_Test_CheckChanges_enables_optional_test}
# RU: Включаем авторские тесты (по соглашению CPAN).
# EN: Enable author tests (CPAN convention).
export TEST_AUTHOR=1
%endif
./Build test

%files -f %{name}.files
%doc Changes examples/ README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.14-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
