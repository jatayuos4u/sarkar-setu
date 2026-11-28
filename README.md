# Sarkar Setu

Sarkar Setu packages the original JatayuOS Sarkar Setu interface and
122-entry directory with its own launcher for Debian 13 and KDE Plasma 6.
It uses the HTML and icon from JatayuOS commit
`698cbb71775af52d33f4f682fd4bcd0a50361f75`. The original link catalogue
and its historical verification labels are retained for visual comparison.

Download the Debian package and SHA-256 checksum from [GitHub Releases](https://github.com/jatayuos4u/sarkar-setu/releases/latest). Open the package in Discover to install it.

Build with `./build.sh` on Debian. The package starts from the Sarkar Setu
application menu entry and opens web destinations in the default browser.
On an existing JatayuOS installation, the package diverts the original
desktop entry while installed and restores it on removal.

The language selector covers English and the 22 Indian languages from
Jatayu Kavach 0.3.5-1. The interface, service cards, User Guide, About,
Disclaimer, and Licence and Artwork Credits summary have offline
translations. The full licence and artwork notice are reproduced in
their original wording. Service addresses are preserved. Search accepts
translated service titles and descriptions, alongside the original
service names, descriptions, and addresses.

New translations were generated with AI4Bharat's IndicTrans2 model
([converted model](https://huggingface.co/adalat-ai/ct2-rotary-indictrans2-en-indic-dist-200M),
[research paper](https://aclanthology.org/2025.naacl-long.366/)).
The package includes the resulting text. Translation quality still
needs fluent-speaker review.
