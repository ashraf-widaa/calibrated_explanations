"""Run the Python blocks from the CE first-explanation tutorial in order."""

import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split
from calibrated_explanations import WrapCalibratedExplainer

DATA = ("https://raw.githubusercontent.com/ashraf-widaa/ce_doc_beta/"
        "cad1c79bab6d3b86df6e07bfc129005358e0c2dc/tests/data/")
diab = pd.read_csv(DATA + "diabetes_full.csv")
Xc, yc = diab.drop(columns="Y"), diab["Y"]
print(list(Xc.columns))
print(yc.value_counts().to_dict())

Xc_rest, Xc_test, yc_rest, yc_test = train_test_split(
    Xc, yc, test_size=0.20, stratify=yc, random_state=42)
Xc_train, Xc_cal, yc_train, yc_cal = train_test_split(
    Xc_rest, yc_rest, test_size=0.33 / 0.80,
    stratify=yc_rest, random_state=42)
print("train", len(Xc_train), "cal", len(Xc_cal),
      "test", len(Xc_test))

clf = WrapCalibratedExplainer(
    RandomForestClassifier(n_estimators=100, random_state=42))
clf.fit(Xc_train.to_numpy(), yc_train.to_numpy())
print("fitted:", clf.fitted)

clf.calibrate(
    Xc_cal.to_numpy(), yc_cal.to_numpy(),
    feature_names=list(Xc.columns),
    class_labels={0: "no diabetes", 1: "diabetes"})
print("calibrated:", clf.calibrated)

c_case = Xc_test.to_numpy()[112:113]
proba, (low, high) = clf.predict_proba(c_case, uq_interval=True)
print(f"P(diabetes) = {proba[0, 1]:.3f}  "
      f"range [{low[0]:.3f}, {high[0]:.3f}]")
print("true label:", yc_test.iloc[112])

c_factual = clf.explain_factual(c_case)
rules = c_factual[0].get_rules()
order = sorted(range(len(rules["weight"])),
               key=lambda i: -abs(rules["weight"][i]))
for i in order[:4]:
    print(f"{rules['rule'][i]:22s} {rules['weight'][i]:+.3f} "
          f"[{rules['weight_low'][i]:+.3f}, "
          f"{rules['weight_high'][i]:+.3f}]")
c_factual.plot(uncertainty=True)

c_alts = clf.explore_alternatives(c_case)
alt = c_alts[0].get_rules()
for i, rule in enumerate(alt["rule"]):
    if rule.startswith("BMI"):
        print(f"{rule:14s} P(diabetes) {alt['predict'][i]:.3f} "
              f"[{alt['predict_low'][i]:.3f}, "
              f"{alt['predict_high'][i]:.3f}]")
c_alts[0].plot(filter_top=None)

house = pd.read_csv(DATA + "reg/housing.csv", sep=";").dropna()
Xr = house.drop(columns="median_house_value")
yr = house["median_house_value"]

Xr_rest, Xr_test, yr_rest, yr_test = train_test_split(
    Xr, yr, test_size=0.20, random_state=42)
Xr_train, Xr_cal, yr_train, yr_cal = train_test_split(
    Xr_rest, yr_rest, test_size=0.33 / 0.80,
    random_state=42)
print(list(Xr.columns))
print("train", len(Xr_train), "cal", len(Xr_cal),
      "test", len(Xr_test))

reg = WrapCalibratedExplainer(
    RandomForestRegressor(n_estimators=100, random_state=42))
reg.fit(Xr_train.to_numpy(), yr_train.to_numpy())
reg.calibrate(
    Xr_cal.to_numpy(), yr_cal.to_numpy(),
    feature_names=list(Xr.columns))
print("fitted:", reg.fitted, " calibrated:", reg.calibrated)

r_case = Xr_test.to_numpy()[:1]
pred, (low, high) = reg.predict(r_case, uq_interval=True)
print(f"prediction = ${pred[0]:,.0f}  "
      f"range [${low[0]:,.0f}, ${high[0]:,.0f}]")
print(f"true value: ${yr_test.iloc[0]:,.0f}")

r_factual = reg.explain_factual(r_case)
rules = r_factual[0].get_rules()
order = sorted(range(len(rules["weight"])),
               key=lambda i: -abs(rules["weight"][i]))
for i in order[:4]:
    print(f"{rules['rule'][i]:24s} {rules['weight'][i]:+9,.0f} "
          f"[{rules['weight_low'][i]:+9,.0f}, "
          f"{rules['weight_high'][i]:+9,.0f}]")
r_factual.plot(uncertainty=True)

r_alts = reg.explore_alternatives(r_case)
alt = r_alts[0].get_rules()
for i, rule in enumerate(alt["rule"]):
    if rule.startswith("median_income"):
        print(f"{rule:22s} ${alt['predict'][i]:,.0f} "
              f"[${alt['predict_low'][i]:,.0f}, "
              f"${alt['predict_high'][i]:,.0f}]")
r_alts[0].plot(filter_top=None)

t = 300_000
p, (low, high) = reg.predict_proba(r_case, uq_interval=True, threshold=t)
print(f"P(value <= ${t:,}) = {p[0, 1]:.3f}  "
      f"range [{low[0]:.3f}, {high[0]:.3f}]")

t_factual = reg.explain_factual(r_case, threshold=t)
rules = t_factual[0].get_rules()
order = sorted(range(len(rules["weight"])),
               key=lambda i: -abs(rules["weight"][i]))
for i in order[:4]:
    print(f"{rules['rule'][i]:28s} {rules['weight'][i]:+.3f} "
          f"[{rules['weight_low'][i]:+.3f}, "
          f"{rules['weight_high'][i]:+.3f}]")
t_factual.plot(uncertainty=True)

t_alts = reg.explore_alternatives(r_case, threshold=t)
alt = t_alts[0].get_rules()
for i, rule in enumerate(alt["rule"]):
    if rule.startswith("median_income"):
        print(f"{rule:22s} P(value <= ${t:,}) {alt['predict'][i]:.3f} "
              f"[{alt['predict_low'][i]:.3f}, "
              f"{alt['predict_high'][i]:.3f}]")
