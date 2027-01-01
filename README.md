[![CodeQL](https://github.com/OliverDrechsler/front_door_intercom_automation/actions/workflows/codeql-analysis.yml/badge.svg)](https://github.com/OliverDrechsler/front_door_intercom_automation/actions/workflows/codeql-analysis.yml)
[![Synk security](https://snyk.io/test/github/OliverDrechsler/front_door_intercom_automation/badge.svg)](https://snyk.io/test/github/OliverDrechsler/front_door_intercom_automation)
[![Sonar Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=OliverDrechsler_front_door_intercom_automation&metric=alert_status)](https://sonarcloud.io/dashboard?id=OliverDrechsler_front_door_intercom_automation)
[![CodeCov](https://codecov.io/gh/OliverDrechsler/front_door_intercom_automation/branch/master/graph/badge.svg)](https://codecov.io/gh/OliverDrechsler/front_door_intercom_automation)

![Static Badge](https://img.shields.io/badge/Python-v.3.11-green)
![Static Badge](https://img.shields.io/badge/Python-v.3.12-green)  
![Static Badge](https://img.shields.io/badge/Python-v.3.13-green)
![Static Badge](https://img.shields.io/badge/Python-v.3.14-green)

[![FDIa](https://github.com/OliverDrechsler/front_door_intercom_automation/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/OliverDrechsler/front_door_intercom_automation/actions/workflows/ci.yml)
[![build github_pages](https://github.com/OliverDrechsler/front_door_intercom_automation/actions/workflows/docs_update.yml/badge.svg)](https://github.com/OliverDrechsler/front_door_intercom_automation/actions/workflows/docs_update.yml)
  
![GitHub License](https://img.shields.io/github/license/OliverDrechsler/front_door_intercom_automation)  
  
# Front-door intercom automation - (FDIA)

## Short description

Raspberry Pi intercom front door automation for recognising doorbells, opening door and creating photos.  
Notify via your own privat Telegram chat channel.  
Opening the front door via the private Telegram chat channel.  
Furthermore, a separate website & REST API is offered to open the front door.  
It supports [Blink](https://blinkforhome.com) camera's and my simple [PiCam_API](https://github.com/OliverDrechsler/PiCam_API) project.  
Door opening authorization is handled by timebased one time passwords.  
Door bell detection circuit and door opening relais board can nearly handle any door intercom which is not connected to internet.  
Bell circuit must be build by your self, but it is documented below.  
Opening relais board can be buyed and must just be wired.  

**[📚 View on Github Pages](https://oliverdrechsler.github.io/front_door_intercom_automation/README.html)**  

***[📚 API Docu on Github Pages](https://oliverdrechsler.github.io/front_door_intercom_automation/modules.html)***  

## Demo
![Demo opening via Telegram and Web-UI](./docs/_static/fdia_demo.gif)

- [Front-door intercom automation - (FDIA)](#front-door-intercom-automation---fdia)
  - [Short description](#short-description)
  - [Demo](#demo)
  - [Long description](#long-description)
  - [Features advantage comparision FDIA, Blink, Ring and PiCamAPI](#features-advantage-comparision-fdia-blink-ring-and-picamapi)
  - [Get started](#get-started)
    - [Requirements](#requirements)
    - [Code tree structure](#code-tree-structure)
    - [Installation](#installation)
    - [Docker on Raspberry Pi](#docker-on-raspberry-pi)
    - [Helper tools](#helper-tools)
      - [Encrypt and decrypt a password with base32 for totp](#encrypt-and-decrypt-a-password-with-base32-for-totp)
      - [get a OTP password or verify a OTP via cli](#get-a-otp-password-or-verify-a-otp-via-cli)
    - [System service setup](#system-service-setup)
    - [Configuration - config files](#configuration---config-files)
    - [config.yaml - config\_template.yaml](#configyaml---config_templateyaml)
      - [Optional Blink snapshot refresh](#optional-blink-snapshot-refresh)
    - [blink\_config.json](#blink_configjson)
    - [Setup OTP](#setup-otp)
  - [Cameras](#cameras)
    - [GDPDR EuropeanUnion and Germany hint - DSGVO Hinweis zur Kameraüberwachung in Deutschland](#gdpdr-europeanunion-and-germany-hint---dsgvo-hinweis-zur-kameraüberwachung-in-deutschland)
    - [Blink Cameras](#blink-cameras)
    - [Raspberry Pi Camera Project PiCam\_API](#raspberry-pi-camera-project-picam_api)
  - [Telegram](#telegram)
    - [Telegram setup](#telegram-setup)
    - [Telegram receiving message commands and interactions](#telegram-receiving-message-commands-and-interactions)
  - [Mobile Setup](#mobile-setup)
    - [Mobile Apps](#mobile-apps)
      - [Telegram on mobile phone](#telegram-on-mobile-phone)
      - [OTP App on mobile phone - How to setup](#otp-app-on-mobile-phone---how-to-setup)
      - [Telegram and OTP App - mobile usage](#telegram-and-otp-app---mobile-usage)
      - [Apple IOS FDIA-App - Proof of Conecpt](#apple-ios-fdia-app---proof-of-conecpt)
      - [Apple IOS Shortcuts App - How to automate door opening](#apple-ios-shortcuts-app---how-to-automate-door-opening)
  - [Web UI \& REST-API usage](#web-ui--rest-api-usage)
  - [Hardware Circuits](#hardware-circuits)
    - [Door bell detection](#door-bell-detection)
      - [required HW parts](#required-hw-parts)
      - [Door bell detection board - required electronic parts](#door-bell-detection-board---required-electronic-parts)
      - [Generic door bell circuit and wiring plan](#generic-door-bell-circuit-and-wiring-plan)
    - [Generic door opener relais:](#generic-door-opener-relais)
      - [Smart Saint Relais circuit wiring](#smart-saint-relais-circuit-wiring)
        - [For further interest Smart Saint Relais Jumper and circuit layout](#for-further-interest-smart-saint-relais-jumper-and-circuit-layout)
        - [Door open summer SaintSmart relay wiring pictures:](#door-open-summer-saintsmart-relay-wiring-pictures)
    - [BTIcino  door intercom specific wiring plans](#bticino--door-intercom-specific-wiring-plans)
  - [Help](#help)
    - [Debugging](#debugging)
    - [Hints](#hints)
    - [How to run unit-tests](#how-to-run-unit-tests)
    - [GiHub actions pipelines](#gihub-actions-pipelines)
    - [Build binaries and Docker image](#build-binaries-and-docker-image)
  - [ChangeLog](#changelog)
  - [Author info](#author-info)
  - [License](#license)
    - [Note on the GPLv2 dependency (pyTelegramBotAPI)](#note-on-the-gplv2-dependency-pytelegrambotapi)
  - [Security](#security)
  - [Contribution](#contribution)
  - [Local Development Workflow](#local-development-workflow)

## Long description

Starting point was an article [Überallkingel at heise.de](https://www.heise.de/select/ct/2017/17/1502995489716437).  
This front door intercom system ***extends any standard front door intercom system***,  
which are not connected to the Internet or ready for it.
The project offers the following functionality:
- Front door opening via nearly any door intercom system. See hardware build [Generic door opener relais:](#generic-door-opener-relais)
- Possibility to enable / disable door opening feature - runs without required hardware
- Front door bell detection. See hardware build [Door bell detection](#door-bell-detection)
- Possibility to enable / disable door bell detection - runs without required hardware
- Notification via private Telegram channel [PyTelegramBotAPI library](https://github.com/eternnoir/pyTelegramBotAPI)
- Front door opening via time-based one-time password [PyOTP library](https://pyauth.github.io/pyotp/)
- Photo snapshot send via telegram on doorbell ringing.  
- Use of [Blink](https://blinkforhome.com) cameras with [BlinkPy library](https://github.com/fronzbot/blinkpy)
- Use of my Raspberry PI camera Project [PiCam_API](https://github.com/OliverDrechsler/PiCam_API) or [PiCam_API_2](https://github.com/OliverDrechsler/PiCam_API_2) Project.
- Day / night detection to select the appropriate camera if several are used simultaneously via [astral library](https://github.com/sffjunkie/astral)
- Blink camera multi factory authentication setup via telegram chat message if Blink requires this.
- Multi camera type support - Blink camera or PiCam_API camera photo snapshot and sending on Telegram message request.
- Automatic camera selection between Blink or PiCam_APi possible.
- Fallback camera selection if one fails.
- Admin-controlled activation and deactivation of configured Telegram and flask web users via chat commands.
- Telegram chat admin-controlled possiblity to change of a few cammera settings see [telegram commands](#telegram-receiving-message-commands-and-interactions)
- Internal [Flask](https://flask.palletsprojects.com/en/3.0.x/) website to open the front door with the browser using a time-based one-time password.
- Internal Flask REST-API to open the front door (via time-based one-time password).
- Possibility to enable / disable Flask Web-UI / REST-API - run without web interface
- Possibility to enable/disable cameras, web-ui and hardware circuit (opener, bell detection) on your use case basis.
  (E.g. Project can use for only door opening via Telegram chat - without dell detection, no web-ui, no cameras - in case us want to use blink video door bell natively)

## Features advantage comparision FDIA, Blink, Ring and PiCamAPI

| Project with Product / <br/> Features,Capabilities | FDIA with PiCamAPI Camera | FDIA with Blink Camera | Blink only (no FDIA) | FDIA with no build HW module |  
|---|---|---|---|---|
| Open Door  | ✅ with build HW module [Door opener board with relais:](#door-opener-board-with-relais) | ✅ with build HW module [Door opener board with relais:](#door-opener-board-with-relais) | ❌ |❌ |  
| detect door bell ring | ✅ with build Hw module [Door bell detection board](#door-bell-detection-board) | ✅ with build Hw module [Door bell detection board](#door-bell-detection-board) | ✅ | ❌ |  
| Notification (channel) | ✅ via Telegram group | ✅ via Telegram group | ✅Blink App | ❗️ Telegram but no HW module -> no detection |  
| Multi user notification | ✅ | ✅ | ❌ dependend on Account (sharing) | ✅ |  
| Multi user door opening | ✅ | ✅ | ❌ dependend on Account (sharing) | ❌ |  
| GDPR data storage | ❗️ no Internet facing data/nor Camaera exposure; **Door photo exposure to Telegram chat group - archival dependend on personal deletion interval** | ❗️ **Blink Camera is by default to Amazon cloud exposed** - further Door photo exposure to Telegram chat group archival dependend on personal deletion interval | ❌ **Blink Camaera to Amazon Cloud exposed** | ✅ no data Exposure |  
| possible local usage without Internet (door opening only) | ✅ | ✅opening - ❌ no camera snapshot | ❌ | ✅ |  

## Get started

### Requirements
Hardware:
- Raspberry PI B+ or above
- Blink Camera oder Pi Zero with PiCam_API Project installed
- Front door intercom like BTIcino
  
Software:
- Python 3.10 or above
- pip
- git
- Rasbian oder Ubuntu on Raspberry Pi

### Code tree structure

```
.
├── bot                   # Telegram modul classes for receiveing and sending
├── camera                # Camera module 
├── config                # Config module, enum and data classes
├── docs                  # Further documentation
│   ├── _static           # static image dir 
│   ├── blink_camera_setup.md                   # Blink camera setup
│   ├── BTIcino_Intercom-wiring.md              # BTIcino door intercom wiring plans
│   ├── GDPR_Germany_hint_camera_monitoring_-_DSGVO_Fotografische_Ueberwachung.html   # HTML DSGVO Template for door camera
│   ├── GDPR_Germany_hint_camera_monitoring_-_DSGVO_Fotografische_Ueberwachung.md # DSGVO Template for door camera
│   ├── How_to_install_fresh_RPi_with_code.md   # Install software code with a fresh Raspbian Image
│   ├── How_to_start_FDIA_Docker_container_on_Raspberry_Pi.md # Start FDIA as Docker container on Raspberry Pi
│   ├── How_to_setup_OTP_App_on_mobile_phone.md # Setup OTP App on mobile phone
│   ├── one_time_password_setup.md              # How to setup otp config
│   ├── pull_request_template.md                # Pull request template
│   ├── SmartSaint_Relais_Jumper.md             # Door opener SmartSaint Relais jumper and circuit plan
│   ├── telegram_bot_setup.md                   # Setup Telegram bot
│   └── totp_helper_cli.md                      # TOTP (OTP) helper script - get and validate
├── door                  # Door module classes for opening or bell detection  
├── test                  # Unit tests
├── tools                 # CLI Helper tools
│   ├── encrypt_decrypt_password_with_base32.py   # Encrypt or decrypt with base32 input password 
│   └── totp_helper_cli.py                        # create or verify a TOTP from config file 
└── web                   # Flask Webpage & REST-API modul class
    ├── static            # Static web page icon files for favicons
    └── templates         # Served and rendered web pages
fdia.py                   # Main program code
fdia.service              # Linux systemd service template file
requirements.txt          # Depend lib to install via pip
config_template.yaml      # Template config file
Makefile                  # make for build html docs - github pages 
README.md                 # This readme
LICENSE                   # This project license
CHANGELOG.md              # Project release changelog file
requirements_licenses.txt # depend library licenses
```

### Installation

**For fresh install on RaspberryPi with code follow [How_to_install_fresh_RPi_with_code.md](docs/How_to_install_fresh_RPi_with_code.md)** 

1. Clone repo to your RPi.
```git clone git@github.com:OliverDrechsler/front_door_intercom_automation.git```

2. go into project repo `cd front_door_intercom_automation`

3. create a local virtualenv
  ```bash
  python3.11 -m venv .venv
  ```

4. install python requirements into the virtualenv
  ```bash
  ./.venv/bin/pip install -r requirements.txt
  ```
  or with make
  ```bash
  make install
  ```

5. copy config_template.yaml to config.yaml file
   `cp config_template.yaml config.yaml`

6. edit `config.yaml` file with your favorite editor

   - for creation of telegram bot and privat chat channel follow [telegram_bot_setup](docs/telegram_bot_setup.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/telegram_bot_setup.html)
   - for VS Code select the interpreter `.venv/bin/python`
   - for creation of base32 encrypted timebased one time password master password follow [one_time_password_setup](docs/one_time_password_setup.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/one_time_password_setup.html)
   - for blink configuration follow [blink_camera_setup](docs/blink_camera_setup.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/blink_camera_setup.html)
   - for picam configuration follow config_template.yaml doc remarks or PiCam_API Projects
   - for flask web config follow description in `config_template.yaml`

6. Check RPi system permission if want to run in user permission context 
   - Check if the gpio Group Exists  
   - First, verify if the gpio group exists on your system:  
     `getent group gpio`
   - If it doesn't exist, you can create it by running:  
     `sudo groupadd gpio`
   - Add Your User to the gpio Group. Replace your_username with your actual username:  
     `sudo usermod -aG gpio your_username`
   - Grant Group Permissions to GPIO     
     You can adjust the permissions for the GPIO device files.    
      This step is required to allow the gpio group to read and write to the GPIO pins:  
    ```
    sudo chown root:gpio /dev/gpiomem
    sudo chmod g+rw /dev/gpiomem
    ```
   - Update udev Rules    
     To automate the permission adjustments at boot, you can add a udev rule:    
     Create a new file in /etc/udev/rules.d/:  
     `sudo nano /etc/udev/rules.d/99-gpio.rules`
   - Add the following line to this file:  
    ```
    SUBSYSTEM=="gpio", GROUP="gpio", MODE="0660"
    SUBSYSTEM=="gpio*", PROGRAM="/bin/sh -c 'chown -R root:gpio /sys/class/gpio && chmod -R 770 /sys/class/gpio; chown -R root:gpio /sys/devices/virtual/gpio && chmod -R 770 /sys/devices/virtual/gpio;'"
    ```
   - Save and exit the file.  
     Reload udev rules:  
     `sudo udevadm control --reload-rules && sudo udevadm trigger`
   - Reboot the System  
  
   **Or run Script as a Superuser**
   The simplest way to give your script the necessary permissions is to run it with sudo.  
   This grants it root privileges, which allows it to access the GPIO pins directly.  
   `sudo python fdia.py`  
   If you're using Python 3, make sure to run:  
   `sudo python3 fdia.py`
  
8. run app
   `python3 fdia.py`
   and check log output
   or with poetry 

   `poetry run start`

  
   for troubleshooting see [Help](#help)

### Docker on Raspberry Pi

For container-based installation and exact Docker start commands on Raspberry Pi including GPIO device mapping, see [How_to_start_FDIA_Docker_container_on_Raspberry_Pi.md](docs/How_to_start_FDIA_Docker_container_on_Raspberry_Pi.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/How_to_start_FDIA_Docker_container_on_Raspberry_Pi.html).


9. setup app to run as daemon / service in linux follow [System service setup](#system-service-setup)



### Helper tools

#### Encrypt and decrypt a password with base32 for totp
see further docu [docs/one_time_password_setup.md](docs/one_time_password_setup.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/one_time_password_setup.html)

#### get a OTP password or verify a OTP via cli
see further docu [docs/totp_helper_cli.md](docs/totp_helper_cli.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/totp_helper_cli.html)


### System service setup
Edit file `fdia.service` and adjust to your path ( `ExecStart=/home/pi/front_door_intercom_automation/fdia.py` ).  
To run fdia as a service on startup with root permissions  
copy `fdia.service`to `/etc/systemd/system/`to your RPi systemd deamon folder.  
Run `systemctl daemon-reload` and `systemctl start fdia`to start it as a service.  
Enable system service with `systemctl enable fdia.service`.


### Configuration - config files

### config.yaml - config_template.yaml
config_template.yaml is a template config file and must be adjusted to your needs.  
Copy config_template.yaml to config.yaml into project root folder.  
`cp config_template.yaml config.yaml`  
  
In this yaml file you'll find after `#` comments / hints for which the line is what to configure.  
  
#### Optional Blink snapshot refresh

The `blink.refresh_after_snapshot` option controls whether the application refreshes Blink server
information after taking a snapshot and before downloading its image:

```yaml
blink:
  refresh_after_snapshot: false
```

Set it to `true` to wait two seconds and force a Blink server refresh. Set it to `false` to skip
the wait and refresh and continue directly to downloading the snapshot image. If the option is
missing from `config.yaml`, it defaults to `false`; existing configuration files therefore remain
compatible and do not need to add this option. The setting is shown in `config_template.yaml`.

### blink_config.json

If you have configured in the `config.yaml` your blink camera  
( followed by this docu [blink_camera_setup](docs/blink_camera_setup.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/blink_camera_setup.html) )  
after starting `fdia.py` application you can send your received blink 2 factor token via telegram channel
to the application ( [/blink_auth here_your_blink_otp_code](docs/blink_camera_setup.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/blink_camera_setup.html) ).  
It starts to authenticate via 2FA(FactorAuthentication) / MFA (multi factor authentication) and saves afterwards the 
blink config to the file `blink_config.json`. From now on it is getting used and normally no further
2FA / MFA authentication is not anymore required.  
Handle this file careful since there is your blink secret stored.

### Setup OTP

To store a master password for *totp* *time pased one time password* it must be encoded with base32 as a hash.
You can run the the cli script `encrypt_decrypt_password_with_base32.py` in `tools` directory.
Than you get a base32 hashed password.  
Please store this password in the `config.yaml` under section `otp:` `password:`

> **Important:** Generate the original secret with at least **112 bits of entropy**. Use at least **20 cryptographically random alphanumeric characters** as input to the Base32 tool; a memorable password or a merely long phrase is not sufficient.

For further docu refer to [docs/one_time_password_setup.md](docs/one_time_password_setup.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/one_time_password_setup.html)

## Cameras

This project actually supports two type of cameras.
- [Blink](https://blinkforhome.com) cameras with [BlinkPy library](https://github.com/fronzbot/blinkpy)  
  This means all Blink cameras are supported.  
- My Raspberry PI camera Project [PiCam_API](https://github.com/OliverDrechsler/PiCam_API)  
  or [PiCam_API_2](https://github.com/OliverDrechsler/PiCam_API_2) Project.  
  It is a small POC self coded software project which just requires a Raspberry Pi and a wired Camera.  
  It is your choice when you want to be more GDPR compliant and don't want to expose your camera to the internet. Also you can use this project from your home wireless network only via web ui and must not use telegram. PiCam_API_2 uses [libcamera2](https://github.com/raspberrypi/picamera2) vs. PiCam_API uses the first [libcamera](https://github.com/raspberrypi/libcamera). There some hardware / os requirement differences between these versions [see docu libcamera2 requirements section](https://datasheets.raspberrypi.com/camera/picamera2-manual.pdf).

### GDPDR EuropeanUnion and Germany hint - DSGVO Hinweis zur Kameraüberwachung in Deutschland

**Only for Germany required and maybe partially for EU - check by your self**
**Other countries are not known to me - check by yourself**

In Deutschland ist es erforderlich einen sichtbaren DSGVO Hinweis zur fotografischen Kamera Überwachung anzubringen.  
[Datenschutzrechtliche Schranken für die private Videoüberwachung](https://www.heise.de/hintergrund/Datenschutzrechtliche-Schranken-fuer-die-private-Videoueberwachung-7238200.html)  
und  
[Datenschutz: Geldstrafen wegen Videokameras in Autos und Wohnhäusern](https://www.heise.de/news/Datenschutz-Mehr-Beschwerden-wegen-Videoueberwachung-9818938.html)

Weiter hat die Datenschutzkonferenz (DSK) eine [Orientierungshilfe](https://datenschutzkonferenz-online.de/media/oh/20200903_oh_vü_dsk.pdf) herraus gegeben.    
Deshalb habe ich folgenden Hinweis auf meinem Grundstück sichtbar für alle angebracht habe.  
[siehe vorlagen Datei](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/GDPR_Germany_hint_camera_monitoring_-_DSGVO_Fotografische_Ueberwachung.html)
Die Vorlage ist auch als reine [HTML Datei](docs/GDPR_Germany_hint_camera_monitoring_-_DSGVO_Fotografische_Ueberwachung.html) hier zum downloaden und anpassen.   

### Blink Cameras

For configuration of the blink camera please procceed with further [docs/blink_camera_setup.md](docs/blink_camera_setup.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/blink_camera_setup.html).  


### Raspberry Pi Camera Project PiCam_API

For configuration of the PiCam_API please procceed with the [PiCam_API Project](https://github.com/OliverDrechsler/PiCam_API) docu or [PiCam_API_2](https://github.com/OliverDrechsler/PiCam_API_2).


## Telegram

### Telegram setup
please follow exra documentation here [telegram_bot_setup](docs/telegram_bot_setup.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/telegram_bot_setup.html)

### Telegram receiving message commands and interactions

Received Telegram chat channel message command to action

- `/Foto` = request to take a foto auto choice for PiCam or Blink config and send it in the telegram chat channel
- `/Blink` = request to take a Blink foto and send it in the telegram chat channel
- `/PiCam` = request to take a PiCam_API foto and send it in the telegram chat channel
- `/Blink_auth <here your 6 digit security code>` = request to do a blink 2FA / MFA authentication and store blink config  
- `<time based one time password code>` = validate totp, take a foto send it and open door.

If you configure `general.admin_users`, those Telegram usernames can manage user activation for all configured
Telegram users:

- `/enable <username>` = activate a configured Telegram user
- `/disable <username>` = deactivate a configured Telegram user
- `/camera_get` = show current camera config (active default camera and related options)
- `/camera_switch` = switch `photo_general.default_camera_type` between `blink` and `picam` (admin only)
- `/camera_set <section> <option> <on|off>` = update camera options and store in `config.yaml` (admin only)
- `/restart` = gracefully stop the application and restart the process (admin only)
  - supported section/option keys:
    - `photo_general enable_detect_daylight`
    - `blink enabled`
    - `blink night_vision`
    - `blink image_brightening`
    - `blink refresh_after_snapshot`
    - `picam enabled`
    - `picam night_vision`
    - `picam image_brightening`

The enabled/disabled state is stored in the shared runtime JSON file `user_state.json`.
You can override the file name or path with `general.user_state_file` in the config.
The same user state is also used for the Web UI and REST-API login, so disabled users lose access there as well.



## Mobile Setup

Install on your Mobile following Apps and set it up.

### Mobile Apps

* [Telegram Messagenger for free in AppStore](https://apps.apple.com/de/app/telegram-messenger/id686449807) 
* [OTP Auth App for free in AppStore](https://apps.apple.com/de/app/otp-auth/id659877384)
* [Apple IOS Shortcuts for REST API automation](https://support.apple.com/de-de/guide/shortcuts/welcome/ios)
* checkout out here for more detail on IOS developed Application [FDIA-IOS-App](https://github.com/OliverDrechsler/FDIA_IOS_App)

#### Telegram on mobile phone

Please do it by yourself or consult google.

#### OTP App on mobile phone - How to setup

Provide configure same OTP config in OTP Auth App like in `config.yaml` defined.  

For setup OTP App follow [How to setup OTP App on mobile phone](docs/How_to_setup_OTP_App_on_mobile_phone.md)

#### Telegram and OTP App - mobile usage

Use OTP App to get a totp code and copy to clipboard.  
Paste clipboard code into telegram chat channel where front-door intercom automation bot ist listening.
When bot receives valid code - door will be opened.

Apple IOS Shotcuts App can be used to to send direct otp code passwords to REST-API.
As long as you are in the local network as the fron door intercom automation is you can send it direct.
If you're away for your home wireless network you can use a VPN tunnel to connect to your ISP router  
and than send the otp door open code to the REST-API.  
Do not expose the Flask Web-UI or REST-API to the internet!   
VPN Tunnel activation can also be automated like the REST-API call in IOS Shotcut App.

#### Apple IOS FDIA-App - Proof of Conecpt

checkout out here for more detail on IOS developed Application [FDIA-IOS-App](https://github.com/OliverDrechsler/FDIA_IOS_App)

#### Apple IOS Shortcuts App - How to automate door opening

Follow this guide [For setup Apple IOS Shortcuts App to open door](docs/How_to_setup_Shortcut_to_open_door.md)  
This can only connect to Flask Web REST-API.  
It will normally only work as long you're in the same home wifi network.  
To use it while you're roaming (not at home), i recommend to use the telegram chat group to open the door.  
Another possibility is to setup a VPN Tunnel in your ISP router. Activate this tunnel before and than use IOS Shortcut to open.    

## Web UI & REST-API usage

A Flask Web-UI will be provided on given config port in `config.yaml` under section `web`:
```
web:
  flask_web_port: 5001                            # flask webserver port
  flask_secret_key: "my_super_flask_secret_key"   # provide here your own flask secret key
  browser_session_cookie_lifetime: 30             # browser cookie key
  flask_users:             # list of flask app login user for webpage and/or rest api call
    - WebUser1: "password"
    - WebUser2: "password"
```
Here you can specify multiple users which are allowed to access the Web page and REST-API.  
  
The configured web passwords are compared directly with the credentials supplied at login; they are not stored as password hashes. Password hashes such as bcrypt or Argon2 are deliberately not used here because verifying a password requires recalculating the hash with a deliberately high computational cost on every login or API request. On a Raspberry Pi 1 B+ this can cause a significant performance impact and increase response times. This is a performance trade-off: configured passwords should therefore be kept in a protected configuration file, and the Web-UI/API should only be reached through a trusted network or VPN. Base64 in the Basic Authentication header is encoding, not encryption.

For TLS cert encryption it's recommend to use a NGINX reverse proxy with TLS cert configuration. 
See sample Docker container project here [https://github.com/bh42/docker-nginx-reverseproxy-letsencrypt](https://github.com/bh42/docker-nginx-reverseproxy-letsencrypt)  
**Important: I do not recommend to expose the Web-UI to the internet! It is not hardend nor pentested nor from security safe - it is just a proof of concept**  
To access the Web-Ui/REST-API while you roam - i recommend to setup a VPN Tunnel in your ISP Router.    
Activate VPN Tunnel before you send the web request.    

A REST-API `POST` call can to URL `http://<fqdn, hostname or ip>:<port>/open`.  
For Authentication a base64 encoded header with username and password must be added.   
Request body must be
```
{
  "totp": "<here time based one time password code>"
}
```

curl command example
```
curl -X POST http://127.0.0.1:<FLASK_WEB_PORT>/open \
     -H "Content-Type: application/json" \
     -H "Authorization: Basic <BASE64_ENCODED_CREDENTIALS>" \
     -d '{"totp": "<YOUR_TOTP_CODE>"}'
```
The `<BASE64_ENCODED_CREDENTIALS>` is `username:password` encoded base64 string.

## Hardware Circuits

The door bell detection board and the door opener  board/relais  
can be broadly used for many door intercom's (and not only to BTICino)   
which has no specific connection ports or is Internet ready.

### Door bell detection

To enable the door bell detection feature you have to configure the `config.yaml` file.  
See also [config.yaml - config\_template.yaml](#configyaml---config_templateyaml)  
When hardware circuit is to a GPIO port connected, then enable this feature with `True` in config file  
section: `GPIO` `enable_door_bell_port` and specify the port in `door_bell_port`.  

#### required HW parts

#### Door bell detection board - required electronic parts

  * Strip grid circuit board of Epoxy – 100 x 100 mit 2,54mm
  * Optocoupler (PC817)
  * Resistor: to get correct voltage of 1,2V for Optocoupler, 
    a resistor of 330 Ohm (8 Volt), 560 Ohm (12 Volt) or 1,2 Kilo ohm (24 Volt) 
  * Raspberry Pi Hutschienen-Netzteil (Mean Well MDR-20-15) für den Einbau in den Sicherungskasten

#### Generic door bell circuit and wiring plan 
![Door bell circuit diagram](./docs/_static/Door_bell_circuit.jpg)  

![circuit board with installed electronic parts and draw wiring](./docs/_static/Build_Door_Bell_2.jpeg)

### Generic door opener relais:

To enable the door opening feature you have to configure the `config.yaml` file.  
See also [config.yaml - config\_template.yaml](#configyaml---config_templateyaml)  
When SmartSaint relais hardware is connected to a GPIO port connected,  
then enable this feature with `True` in config file  
section: `GPIO` `enable_door_opener_port` and specify the port in `door_opener_port`.  

**I recommend to use the SmartSaint relais board to open door.**    
It is simply to use and you have just to connect it to your RPi GPIO port and  
on the other side to your door intercom system.  
  
***saintsmart 2-Channel 5V Relay Module***  
![saintsmart 2-Channel 5V Relais Module](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTD36-cHUnlLZT-B6s4C5KsQBCRfhxt5Cjqxg&usqp=CAU)   
[shop where to buy saintsmart relais](https://www.sainsmart.com/products/2-channel-5v-relay-module)

#### Smart Saint Relais circuit wiring
Because of the RPi does not deliver enough power, i connected an additional +5V power supply
to the SmartSaint port `JD-VCC` and `JD-GND`.  
A RPi GPIO port X connected to SmartSaint `IN1` and a RPi GPIO Port with +3,3V to SmartSaint Relais `VCC`.  
Other side of SmartSaint relay ports connected to door intercom system.
![RPi to SmartSaint Relais  to Door Intercom wiring](docs/_static/RPi_SmartSaintRelais_DoorIntercom_wiring.jpg)
 
##### For further interest Smart Saint Relais Jumper and circuit layout

see additional [Smart Saint Relais Jumper and circuit layout plan](docs/SmartSaint_Relais_Jumper.md)

##### Door open summer SaintSmart relay wiring pictures:   
![Door Bell ring detect circuit](./docs/_static/Build_Door_Bell_1.jpeg)  
![Relai Wiring_1](./docs/_static/Build_Relai_Opener_1.jpeg)  
![Relai Wiring_2](./docs/_static/Build_Relai_Opener_2.jpeg)  

### BTIcino  door intercom specific wiring plans
see [BTIcino_Intercom_wiring](docs/BTIcino_Intercom-wiring.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/BTIcino_Intercom-wiring.html)

## Help

### Debugging

You can set the log level via environment variable `LOG_LEVEL`    
to  either `CRITICAL`,`ERROR`,`INFO`,`WARN` or`DEBUG`  
before you start the app.  
The shell command will be `export LOG_LEVEL=DEBUG && python3 fdia.py`  

The supplied `fdia.service` writes complete DEBUG logs to journald and
enables ANSI level colors. View them with:

```bash
journalctl -u fdia.service -f -o cat
```

In case you want to store it permanently, you can add it in `fdia.py` file  
and at top of the file (line 22 - after imports)  
there you'll find the section
```
"""Define logging LEVEL"""
default_log_level = os.getenv('LOG_LEVEL', 'INFO').upper()
```
Change `INFO` to `DEBUG` and store the file.

Now when you run the `fdia.py`app again you get full detail debug log of:
- fdia app and it 6 threads
  - fdia thread = main thread
  - thread_receive_telegram_msg
  - thread_send_telegram_msg
  - thread_cameras
  - web_thread
  - thread_door_bell
  - thread_open_door
and 
  - blink lib in debug mode
  - telegram lib in debug mode

The communication between thread is handled via queues.  
Therefore exists this `config/data_class.py` which is the the data transfer class between the threads  
to submit the task.  
  
In case you do not find ther error in the log, raise a GitHub issue with your error.  

### Hints

Following important libraries are used and can also be consulted in case where issues are in
- Blink -> [BlinkPy library](https://github.com/fronzbot/blinkpy)
- Telegram -> [PyTelegramBotAPI library](https://github.com/eternnoir/pyTelegramBotAPI)
- Web-UI and Rest-API (Flask) -> [Flask](https://flask.palletsprojects.com/en/3.0.x/)
- Timebase one time password -> [PyOTP library](https://pyauth.github.io/pyotp/)
- Ciruit wiring -> [Überallkingel at heise.de](https://www.heise.de/select/ct/2017/17/1502995489716437)
  
Internal code API docu can be found at github pages linked on top above or in code itself.  

### How to run unit-tests
```bash
./.venv/bin/pytest
```

With coverage:
```bash
./.venv/bin/pytest --cov=./ --cov-report=html
```

Or via make:
```bash
make test
make test-cov
```

### GiHub actions pipelines

Check folder `.github`
- `dependabot.yml` dependcy check pipeline for security issues
- `workflows/ci.yml` contious integration pipeline builds code and tests code
- `workflows/codeql-analysis.yml` CodeQL analysis pipeline
- `workflows/docs_update.yml`  build GitHub page pipeline 

### Build binaries and Docker image

For step-by-step instructions to build Windows, Linux x86_64, Linux ARMv7, Linux ARM64 and macOS binaries  
or build a Docker image without publishing it to a registry,  
see [Building Binary Artifacts and Docker Images](docs/build_artifacts.md).

## ChangeLog

see CHANGELOG file [CHANGELOG](CHANGELOG.md)

## Author info
I'm Oliver Drechsler and a Java and Python developer.  
- 📫 Connect with me:: ...  
<a href="https://twitter.com/lolly_olmi">
  <img
      alt="Twitter"
      src="https://img.shields.io/badge/Twitter-1DA1F2?logo=twitter&logoColor=white&style=for-the-badge"
    />
</a>  
<a href="https://www.linkedin.com/in/oliver-drechsler">
  <img
    alt="Linkedin"
    src="https://img.shields.io/badge/linkedin-0077B5?logo=linkedin&logoColor=white&style=for-the-badge"
  />
</a>  
<a href="https://www.xing.com/profile/Oliver_Drechsler5">
  <img
    alt="XING"
    src="https://img.shields.io/badge/XING-Oliver%20Drechsler-green"
  />
</a>  
<a href="https://stackoverflow.com/users/13054340/oliver-d">
  <img
    alt="Stackoverflow"
    src="https://img.shields.io/badge/StackOverflow-Oliver%20Drechsler-green"
  />
</a>  
 <a href="https://mailhide.io/e/zUK7KX73">
  <img
    src="https://img.shields.io/badge/Mail-8B89CC?style=for-the-badge&logo=mail&logoColor=white"
  />
</a>  


## License

The source code of this project is licensed under the [MIT License](LICENSE).

### Note on the GPLv2 dependency (pyTelegramBotAPI)

This project depends on [pyTelegramBotAPI](https://github.com/eternnoir/pyTelegramBotAPI),
which is licensed under GPLv2. This project is nevertheless published under MIT, for the following reasons:

- **No GPL code is distributed by this project.** This repository contains only
  the project's own source code. pyTelegramBotAPI is not copied, bundled or
  modified here. It is merely listed as a dependency (`requirements.txt`) and is
  installed by the user from PyPI.
- **No binaries or container images are provided.** This project does not
  distribute any packages, executables or Docker images that contain the library.
  The GPLv2 obligations (sections 2 and 3) are triggered by distributing the
  library or works containing it. Combining the software with the library on
  one's own system is not a distribution.
- **The library keeps its own license.** pyTelegramBotAPI remains under GPLv2,
  and its terms apply to anyone who obtains or redistributes it.
- **Redistribution is the redistributor's responsibility.** If you redistribute
  this software together with pyTelegramBotAPI (e.g. as a bundled binary or a
  container image), the combined work must comply with GPLv2 terms. The MIT
  license of this project is compatible with this.

This reflects the maintainer's understanding and is not legal advice. Whether
importing a GPL library creates a derivative work is debated; the FSF takes a
stricter view.


Dependcies to other projects and libraries listed here [requirements_licenses.txt](requirements_licenses.txt).  
It is create with [licensecheck](https://github.com/FHPythonUtils/LicenseCheck)
```
pip3 install licensecheck
licensecheck -u requirements > requirements_licenses.txt
```

Hint for licensecheck:  
In case you receive a traceback error
check for line comments in requirements.txt and remove them temporary.  


## Security

[Security issue guide](SECURITY.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/SECURITY.html)

## Contribution

[Contribution guide](CONTRIBUTING.md)
Pull request docu can be found [here in docs/pull_request_template.md](docs/pull_request_template.md) on GitHub or [the GitHub Pages version](https://oliverdrechsler.github.io/front_door_intercom_automation/docs/pull_request_template.html)

## Local Development Workflow

The following example shows a safe local workflow for checking out the repository, creating a development branch, installing dependencies, running tests, committing your work, and restoring the original `master` branch environment afterwards.

1. Clone the repository and enter the project directory.

```bash
git clone <your-repository-url>
cd front_door_intercom_automation_2
```

2. Create and activate a virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

3. Check out `master`, update it, and create a local development branch.

```bash
git checkout master
git pull origin master
git checkout -b my-local-dev-branch
```

4. Install the project requirements.

```bash
python -m pip install -r requirements.txt
```

5. Make your changes and run the test suite.

```bash
python -m pytest
```

6. Commit your changes on the development branch.

```bash
git status
git add .
git commit -m "Describe your change"
```

7. Switch back to `master`.

```bash
git checkout master
```

8. Restore the original dependency file from `master` and reinstall the original requirements.

This step is important if you changed `requirements.txt` while working on your branch and want your local `master` environment to match the repository again.

```bash
git restore requirements.txt
python -m pip install --upgrade --force-reinstall -r requirements.txt
```

9. Optional: remove the local development branch after your work has been merged or is no longer needed.

```bash
git branch -d my-local-dev-branch
```
