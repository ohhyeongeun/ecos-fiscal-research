[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh.md)

# ecos-fiscal-research · r-g Dynamics and Fiscal Sustainability Analysis Based on Bank of Korea ECOS

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A zero-dependency Python 3 research script that queries Treasury bond yields (`r`), nominal GDP growth (`g`), consumer prices, and the GDP deflator through the Bank of Korea ECOS Open API, and computes the **interest rate–growth rate spread (`r - g`)**, the **debt-stabilizing primary balance (`pb*`)**, and an **AR(1) stochastic Monte Carlo simulation of national debt paths**.

A zero-dependency Python 3 research toolkit for querying Bank of Korea ECOS macroeconomic series (`200Y101`, `200Y111`, `721Y001`, `817Y002`, `722Y001`, `901Y009`), computing Domar/Blanchard debt-stabilizing primary balances (`pb*`), and running stochastic AR(1) Monte Carlo debt-to-GDP fan-chart simulations.

---

## Core Equations

- **Debt-stabilizing primary balance**:
  $$pb^* = \frac{r - g}{1 + g}\, b^*$$
- **Stochastic debt dynamics with demographic drift**:
  $$b_t = \frac{1 + r_t}{1 + g_t}\, b_{t-1} - (pb_0 + \delta (t - 1)), \quad (r_t - g_t) = \mu + \phi ((r_{t-1}-g_{t-1}) - \mu) + \varepsilon_t$$

## Features

- Built-in verified Bank of Korea ECOS Open API statistical table codes (uses only the `ECOS_API_KEY` environment variable; no hard-coding)
- Offline **`--demo`** mode: generates a synthetic baseline and a 1,000-path Monte Carlo 20-year debt-ratio fan chart (`p10/p50/p90`) without an API key
- Companion repository with formal proofs: [`ohhyeongeun/korea-fiscal-model`](https://github.com/ohhyeongeun/korea-fiscal-model) (Lean 4 `KoreaFiscalModel.lean`)

## Quick Start

```bash
# 1. Inspect the code table without an API key
python3 ecos_fiscal_research.py --show-spec

# 2. Run the offline synthetic Monte Carlo demo without an API key
python3 ecos_fiscal_research.py --demo --out-dir ./demo_out

# 3. Fetch live Bank of Korea ECOS data
export ECOS_API_KEY=<your_api_key>
python3 ecos_fiscal_research.py --start 2015 --end 2026 --out-dir ./ecos_out

# 4. Run the unit tests
pytest -q
```

## Data Scope Note

For Korea's national debt (D1) and managed fiscal balance, the Bank of Korea ECOS is not the originating agency, so these must be queried separately from the Ministry of Economy and Finance (e-Nara Indicators) or the National Assembly Budget Office NABOSTATS Open API.

## License

[MIT License](LICENSE) © 2026 ohhyeongeun
