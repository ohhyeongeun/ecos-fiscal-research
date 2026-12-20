[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh.md)

# ecos-fiscal-research · 한국은행 ECOS 기반 r-g 동학 및 재정 지속가능성 분석

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

한국은행 ECOS Open API를 통해 국고채 수익률(`r`), 명목 GDP 성장률(`g`), 소비자물가·GDP 디플레이터를 조회하고 **금리-성장률 스프레드(`r - g`)**, **채무 안정화 기초재정수지(`pb*`)**, 그리고 **AR(1) 확률적 몬테카를로 국가채무 경로 시뮬레이션**을 수행하는 무의존성 Python 3 연구 스크립트입니다.

A zero-dependency Python 3 research toolkit for querying Bank of Korea ECOS macroeconomic series (`200Y101`, `200Y111`, `721Y001`, `817Y002`, `722Y001`, `901Y009`), computing Domar/Blanchard debt-stabilizing primary balances (`pb*`), and running stochastic AR(1) Monte Carlo debt-to-GDP fan-chart simulations.

---

## 핵심 수식 / Core Equations

- **Debt-stabilizing primary balance**:
  $$pb^* = \frac{r - g}{1 + g}\, b^*$$
- **Stochastic debt dynamics with demographic drift**:
  $$b_t = \frac{1 + r_t}{1 + g_t}\, b_{t-1} - (pb_0 + \delta (t - 1)), \quad (r_t - g_t) = \mu + \phi ((r_{t-1}-g_{t-1}) - \mu) + \varepsilon_t$$

## 주요 기능 / Features

- 검증된 한국은행 ECOS Open API 통계표 코드 내장 (`ECOS_API_KEY` 환경변수만 사용, 하드코딩 금지)
- 오프라인 **`--demo`** 모드: API 키 없이 합성 기준선 및 1,000-path 몬테카를로 20년 부채비율 팬차트(`p10/p50/p90`) 생성
- 형식증명 동반 저장소: [`ohhyeongeun/korea-fiscal-model`](https://github.com/ohhyeongeun/korea-fiscal-model) (Lean 4 `KoreaFiscalModel.lean`)

## 빠른 시작 / Quick Start

```bash
# 1. API 키 없이 코드표 확인 / Inspect verified ECOS table specs
python3 ecos_fiscal_research.py --show-spec

# 2. API 키 없이 합성 몬테카를로 데모 실행 / Run offline stochastic demo
python3 ecos_fiscal_research.py --demo --out-dir ./demo_out

# 3. 실제 ECOS API 조회 / Fetch live Bank of Korea ECOS data
export ECOS_API_KEY="YOUR_ECOS_API_KEY"
python3 ecos_fiscal_research.py --start 2015 --end 2026 --out-dir ./ecos_out

# 4. 단위 테스트 실행 / Run test suite
pytest -q
```

## 데이터 주의사항 / Data Scope Note

한국 국가채무(D1)·관리재정수지는 한국은행 ECOS가 원작성기관이 아니므로 기획재정부(e-나라지표) 또는 국회예산정책처 NABOSTATS Open API에서 별도 조회해야 합니다.

## 라이선스 / License

[MIT License](LICENSE) © 2026 ohhyeongeun
