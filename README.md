# Crypto Alerts Automation

This project automates cryptocurrency monitoring and alerts using a combination of n8n, Python, and Docker.
It periodically runs a Python script that analyzes price changes and sends alerts via Telegram.
The idea is to send a buy message when the price is down and a sell one when the price is up, given certain thresholds.

## Overview

The system consists of three main parts:

### n8n Workflow 

- Handles scheduling and orchestration
- Runs the Python script automatically at defined intervals
- Sends messages to Telegram after execution

### Python

- Connects to Binance to fetch recent crypto price data
- Calculates price changes over configurable time windows (5, 10 days, etc.)
- Outputs formatted results used in the Telegram message

### Docker Setup
- Provides an isolated environment with n8n and Python preinstalled
- Ensures the workflow runs consistently across different machines
- Makes deployment simple

## Project Structure

- `scripts\alerts.py`: python script that connects with Binance and makes all the calculations
- `workflows\crypto-alerts.json`: n8n setup exported as a json file
- `Dockerfile`: docker file that contains the setup to run n8n locally

## How to run

1. Clone the repository:
    ```bash
    git clone https://github.com/eriqsp/crypto-alerts.git
    cd crypto-alerts

2. Build and start with Docker
	```bash
	docker compose up -d

This will start an n8n container with Python available inside.

3. Access n8n
	```bash
	Open your browser and go to:
	http://localhost:5678

4. Import the workflow
	```bash
	In n8n, click "Workflows", create new workflow and go to "Import from File"
	Select the exported file: workflows/crypto-alerts.json
	Update the credentials for your Telegram bot


## Example

Sample Telegram message:

	STRONG BUY: BTC is down 11.00% in the last 10 day(s)!
	
	BUY: ETH is down 6.00% in the last 5 day(s)!

	STRONG BUY: SOL is down 15.00% in the last 10 day(s)!


## Next Steps

- Deploy n8n to a cloud provider so the n8n workflow doesn't need the PC to run
- Add more cryptos (maybe dynamically)