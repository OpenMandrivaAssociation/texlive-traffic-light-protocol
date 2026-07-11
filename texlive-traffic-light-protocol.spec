%global tl_name traffic-light-protocol
%global tl_revision 76924

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.2
Release:	%{tl_revision}.1
Summary:	Show TLP (Traffic Light Protocol) tags
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/traffic-light-protocol
License:	apache2
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/traffic-light-protocol.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/traffic-light-protocol.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/traffic-light-protocol.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This LaTeX package provides a command \tlp to display TLP (Traffic Light
Protocol) labels. It currently relies on xcolor and LaTeX3.

