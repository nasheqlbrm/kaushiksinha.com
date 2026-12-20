⍝ Fit a line with slope ≤ 2 to these data, then score it.
⍝ Run: uvx --from basedpl==0.1.100 bpl line_fit_slope_cap.bpl
⍝ Expected squared error: 14/3 (about 4.66667).

x ← 0 2 3
observations ← 2 4 9
mean ← +/÷≢

⍝ The unrestricted best slope is 15/7, so the cap binds for these data.
slope ← 2
intercept ← (mean observations) - (slope × mean x)

predictions ← intercept + slope × x
residuals ← observations - predictions
squared_residuals ← residuals × residuals
sum_squared_residuals ← +/squared_residuals
sum_squared_residuals
