# MR.X SENTINEL

MR.X SENTINEL is a defensive IP threat-intelligence dashboard built with Python and Streamlit. It validates public IP addresses and retrieves basic network and geolocation information through the ip-api.com service.

![MR.X SENTINEL screenshot](./mr-x-sentinel.png)

## Features

- Validates IPv4 and IPv6 addresses
- Rejects private, loopback, reserved, and other non-global addresses
- Displays country, city, timezone, region, ISP, organization, and ASN
- Uses a dark SOC-style interface
- Handles invalid inputs, API failures, timeouts, and network errors

## Requirements

- Python 3.9 or newer
- Internet access

## Installation

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install streamlit requests
```

## Run the application

From the project directory:

```powershell
streamlit run app.py
```

Then open the local URL displayed in the terminal, usually `http://localhost:8501`.

## Usage

1. Enter a public IP address, such as `8.8.8.8`.
2. Select **Start Investigation**.
3. Review the returned geolocation and network details.

## Limitations

IP geolocation is approximate and should not be used to identify the exact physical location of a person or device.
 Developed by George Botros Azer
Junior SOC Analyst | SIEM, Log Analysis, Threat Detection 