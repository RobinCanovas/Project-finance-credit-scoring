# Credit scoring: where should a lender set its acceptance threshold?

🇫🇷 [Version française](README.fr.md)

## The decision question

> **A consumer-credit lender wants to adjust its acceptance threshold. Which threshold maximises expected profit, and what does the lender lose if the model is wrong?**

## The answer

*Coming in week 4.* It will read: "Under these margin and loss assumptions, the optimal threshold is **X**, and it moves by **Y** if the loss doubles."

No number is written here until it has been computed.

## The economics

For an application whose estimated probability of default is *p*, with a margin *m* if the client repays and a loss *L* if they default, accepting is worth it when:

$$(1 - p)\,m - p\,L > 0 \iff p < \frac{m}{m + L}$$

The threshold therefore depends first on the ratio between margin and loss. *m* and *L* are **explicit assumptions** (for example *L* = 5 *m*), not figures from a real bank, and the analysis shows how the decision changes when they vary.

## Progress

| Week | Goal | Deliverable | Status |
| :-: | --- | --- | :-: |
| 1 | Understand the data | [`notebooks/01_exploration.ipynb`](notebooks/01_exploration.ipynb) + 3 charts | in progress |
| 2 | First model | Logistic regression, AUC, coefficients explained | to do |
| 3 | Improve without cheating | Model comparison, calibration, leakage checks | to do |
| 4 | The decision | Threshold/profit curve, sensitivity, fairness check | to do |
| 5 | Wrap-up | 2-page memo, interactive demo | to do |

## Data

Public dataset **Default of Credit Card Clients** (UCI Machine Learning Repository): 30,000 credit-card clients in Taiwan, April to September 2005, with a "default next month" target. Download link and licence are in [`data/README.md`](data/README.md). The raw file is not committed.

## Reproduce the analysis

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/01_exploration.ipynb
```

The notebook downloads the data on first run and saves the charts in `figures/`.

## Repository layout

```
.
├── README.md / README.fr.md
├── CONTRIBUTING.md        # who does what, commit conventions
├── LICENSE                # MIT (code only)
├── requirements.txt
├── data/
│   └── README.md          # download link and licence (raw data not committed)
├── figures/               # charts produced by the notebooks
└── notebooks/
    └── 01_exploration.ipynb
```

## Authors

A two-person project by [@RobinCanovas](https://github.com/RobinCanovas) and [@KouziBg](https://github.com/KouziBg). Who does what is in [`CONTRIBUTING.md`](CONTRIBUTING.md), and the commit history shows each person's work.

## Limitations

- Personal project on public data. This is not work done for, or with data from, any bank.
- The data comes from a single country and period (Taiwan, 2005). A model that works on these clients says nothing about today's French population.
- The dataset holds neither actual loss amounts, nor acquisition costs, nor interest rates: hence the assumptions on *m* and *L*.

## Licence

The code is released under the [MIT licence](LICENSE). The dataset is not part of this repository and keeps its own licence (see [`data/README.md`](data/README.md)).
