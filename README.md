# Sarkar Setu

Sarkar Setu is a desktop directory for finding Indian government and public services. Browse or search **122 links** to central, state, and union territory portals in **English and 22 Indian languages**. The directory and search work offline. When you select a service card, its website opens in your default browser and requires an internet connection.

**Current release: 1.0.0** · JatayuOS and Debian 13 (Trixie) with KDE Plasma 6

## Download

**[Download Sarkar Setu 1.0.0 for Debian (.deb)](https://github.com/jatayuos4u/sarkar-setu/releases/download/v1.0.0/sarkar-setu_1.0.0-1_all.deb)**

[Release notes and source archives](https://github.com/jatayuos4u/sarkar-setu/releases/tag/v1.0.0) · [SHA-256 checksum](https://github.com/jatayuos4u/sarkar-setu/releases/download/v1.0.0/SHA256SUMS)

## Screenshots

**Directory overview**

![Sarkar Setu directory overview on JatayuOS, showing search, categories, and the government directory banner](docs/sarkar-setu-screenshot.png)

**Service cards**

![Sarkar Setu service cards for iGOD, National Portal, MyScheme, Aadhaar, and PAN](docs/sarkar-setu-service-cards.png)

## Install and open

1. Download `sarkar-setu_1.0.0-1_all.deb` using the link above.
2. Open **Downloads** in Dolphin and double-click the package. If another app opens it, right-click the file and choose **Open With → Discover** where local package installation is available.
3. Click **Install** and approve the system authentication prompt if asked.
4. Open the application launcher, search for **Sarkar Setu**, and launch it.

If Discover cannot install local Debian packages on your system, open a terminal in the folder containing the download and run:

```sh
sudo apt install ./sarkar-setu_1.0.0-1_all.deb
```

On JatayuOS systems that already include Sarkar Setu, the standalone package uses the existing application menu entry. Removing the standalone package restores the original entry.

## Find a service

- **Search** by service name, a word in its description, a category, or part of a website address. Press **Enter** or click the search icon. For example, try **Passport**, **पासपोर्ट**, or **passportindia.gov.in**.
- **Browse categories** such as Identity, Finance, Education, Health, Employment, Welfare, and States/UTs. Choose **All** to see the complete directory.
- **Open a card** after reading its description and destination address. Use the browser for sign-ins, applications, payments, and document uploads.
- **Change language** using the selector beside Help. Sarkar Setu remembers the choice on this device. Press **F1** for the User Guide, or open the **Help** menu for About, Disclaimer, and Licence and Artwork Credits.

## Supported languages

English, Assamese, Bengali, Bodo, Dogri, Gujarati, Hindi, Kannada, Kashmiri, Konkani, Maithili, Malayalam, Manipuri (Meitei), Marathi, Nepali, Odia, Punjabi, Sanskrit, Santali, Sindhi, Tamil, Telugu, and Urdu.

The interface, service cards, and support dialogs include offline translations. Some text was generated using AI4Bharat’s IndicTrans2 and awaits fluent-speaker review. The GPL text and artwork notice retain their original wording. [IndicTrans2 research](https://aclanthology.org/2025.naacl-long.366/)

## About the directory

Sarkar Setu is maintained by the independent JatayuOS project. Service providers run their own portals and determine eligibility, fees, and availability. Check the destination address in your browser before entering personal information. The app saves your language preference locally and uses its embedded viewer to display the bundled directory.

## Build from source

On Debian, run `./build.sh` from the repository root. The script builds the Debian package in the current directory. The installed app uses Python 3 and PySide6 with Qt 6 Widgets and Qt WebEngine.

## Licence and credits

Created by **Anup Kumar Yadav** for JatayuOS. The software is licensed under **GPL-3.0-or-later**. See the [GPL licence text](LICENSE), [package copyright](packaging/copyright), and [upstream artwork notice](UPSTREAM-ARTWORK-NOTICE.md).

[Visit the JatayuOS website](https://jatayuos.in/)
