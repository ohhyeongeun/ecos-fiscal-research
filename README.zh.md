[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh.md)

# ecos-fiscal-research · 基于韩国银行 ECOS 的 r-g 动态与财政可持续性分析

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

一个零依赖 Python 3 研究脚本，通过韩国银行 ECOS Open API 查询国债收益率（`r`）、名义 GDP 增长率（`g`）、消费者物价与 GDP 平减指数，并计算**利率—增长率差（`r - g`）**、**债务稳定化基本财政余额（`pb*`）**，以及 **AR(1) 随机蒙特卡洛国家债务路径模拟**。

A zero-dependency Python 3 research toolkit for querying Bank of Korea ECOS macroeconomic series (`200Y101`, `200Y111`, `721Y001`, `817Y002`, `722Y001`, `901Y009`), computing Domar/Blanchard debt-stabilizing primary balances (`pb*`), and running stochastic AR(1) Monte Carlo debt-to-GDP fan-chart simulations.

---

## 核心公式

- **债务稳定化基本财政余额（Debt-stabilizing primary balance）**：
  $$pb^* = \frac{r - g}{1 + g}\, b^*$$
- **带人口漂移的随机债务动态（Stochastic debt dynamics with demographic drift）**：
  $$b_t = \frac{1 + r_t}{1 + g_t}\, b_{t-1} - (pb_0 + \delta (t - 1)), \quad (r_t - g_t) = \mu + \phi ((r_{t-1}-g_{t-1}) - \mu) + \varepsilon_t$$

## 主要功能

- 内置已验证的韩国银行 ECOS Open API 统计表代码（仅使用 `ECOS_API_KEY` 环境变量，禁止硬编码）
- 离线 **`--demo`** 模式：无需 API 密钥即可生成合成基准线和 1,000 条路径的蒙特卡洛 20 年债务率扇形图（`p10/p50/p90`）
- 附带形式化证明的配套仓库：[`ohhyeongeun/korea-fiscal-model`](https://github.com/ohhyeongeun/korea-fiscal-model)（Lean 4 `KoreaFiscalModel.lean`）

## 快速开始

```bash
# 1. 无需 API 密钥查看代码表
python3 ecos_fiscal_research.py --show-spec

# 2. 无需 API 密钥运行离线合成蒙特卡洛演示
python3 ecos_fiscal_research.py --demo --out-dir ./demo_out

# 3. 查询韩国银行 ECOS 实时数据
export ECOS_API_KEY=<your_api_key>
python3 ecos_fiscal_research.py --start 2015 --end 2026 --out-dir ./ecos_out

# 4. 运行单元测试
pytest -q
```

## 数据注意事项

韩国国家债务（D1）与管理财政余额的原始编制机构并非韩国银行 ECOS，因此需要另行从企划财政部（e-나라지표）或国会预算政策处 NABOSTATS Open API 查询。

## 许可证

[MIT License](LICENSE) © 2026 ohhyeongeun
