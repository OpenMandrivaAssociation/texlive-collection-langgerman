%global tl_name collection-langgerman
%global tl_revision 74675

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	German
Group:		Publishing
URL:		https://www.ctan.org/pkg/collection-langgerman
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/collection-langgerman.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Requires:	texlive(apalike-german)
Requires:	texlive(autotype)
Requires:	texlive(babel-german)
Requires:	texlive(bibleref-german)
Requires:	texlive(booktabs-de)
Requires:	texlive(collection-basic)
Requires:	texlive(csquotes-de)
Requires:	texlive(dehyph)
Requires:	texlive(dehyph-exptl)
Requires:	texlive(dhua)
Requires:	texlive(dtk-bibliography)
Requires:	texlive(etdipa)
Requires:	texlive(etoolbox-de)
Requires:	texlive(fifinddo-info)
Requires:	texlive(fragoli)
Requires:	texlive(german)
Requires:	texlive(germbib)
Requires:	texlive(germkorr)
Requires:	texlive(hausarbeit-jura)
Requires:	texlive(hyphen-german)
Requires:	texlive(koma-script-examples)
Requires:	texlive(l2picfaq)
Requires:	texlive(l2tabu)
Requires:	texlive(latexcheat-de)
Requires:	texlive(lshort-german)
Requires:	texlive(lualatex-doc-de)
Requires:	texlive(microtype-de)
Requires:	texlive(milog)
Requires:	texlive(quran-de)
Requires:	texlive(r_und_s)
Requires:	texlive(schulmathematik)
Requires:	texlive(templates-fenn)
Requires:	texlive(templates-sommer)
Requires:	texlive(termcal-de)
Requires:	texlive(texlive-de)
Requires:	texlive(tipa-de)
Requires:	texlive(translation-arsclassica-de)
Requires:	texlive(translation-biblatex-de)
Requires:	texlive(translation-chemsym-de)
Requires:	texlive(translation-ecv-de)
Requires:	texlive(translation-enumitem-de)
Requires:	texlive(translation-europecv-de)
Requires:	texlive(translation-filecontents-de)
Requires:	texlive(translation-moreverb-de)
Requires:	texlive(udesoftec)
Requires:	texlive(uhrzeit)
Requires:	texlive(umlaute)
Requires:	texlive(voss-mathcol)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Support for German.

