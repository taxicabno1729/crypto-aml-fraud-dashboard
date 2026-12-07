# Crypto AML Fraud Dashboard

A wallet-level risk scoring dashboard for cryptocurrency transactions using public on-chain data (Etherscan, BigQuery public crypto data). Features:

- **Risk metrics**: Volume, counterparty count, bridge/mixer flag, sanctioned-address proximity
- **Dashboard**: Streamlit app to query any wallet address and get risk score + breakdown
- **Data validation**: Null checks, score range 0-100, uniqueness validation
- **CI/CD**: GitHub Actions for testing and Streamlit health checks

## Project Structure

```
crypto-aml-fraud-dashboard/
├── README.md
├── notebooks/
│   ├── wallet_risk_metrics.ipynb   # Core risk metrics calculation
│   └── dashboard_demo.ipynb        # Streamlit dashboard demo
├── src/
│   ├── validate_labels.py          # Data quality validation
│   └── dashboard.py                # Streamlit dashboard app
├── requirements.txt
├── .github/workflows/
│   └── ci.yml                      # GitHub Actions CI pipeline
└── README.md
```

## Quick Start

```bash
cd crypto-aml-fraud-dashboard
pip install -r requirements.txt
python -m src.dashboard  # Launch Streamlit dashboard
```

## Tech Stack

- **Python** (pandas, numpy, streamlit, requests)
- **SQL** (BigQuery public crypto data)
- **Streamlit** for interactive dashboard
- **GitHub Actions** for CI/CD
- **BigQuery** for public blockchain data

## Data Sources

- Public Ethereum transaction data (BigQuery)
- Public Ethereum address metadata
- BigQuery public crypto datasets (Etherscan, etc.)

## License

MIT