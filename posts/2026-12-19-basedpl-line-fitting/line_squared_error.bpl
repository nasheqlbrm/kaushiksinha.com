⍝ Score a fixed line by summing squared residuals.
⍝ Run: uvx --from basedpl==0.1.100 bpl line_squared_error.bpl
⍝ Expected output: 6

x ← 0 1 3
observations ← 2 1 8
predictions ← 1 + 2 × x
residuals ← observations - predictions
squared_residuals ← residuals × residuals
sum_squared_residuals ← +/squared_residuals
sum_squared_residuals
