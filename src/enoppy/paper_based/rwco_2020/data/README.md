# CEC2020 input tables

The 57 constrained problems of the suite read their input data from these
files. They are re-serialised copies of the official competition inputs
(`input data/*.txt` in
[2020-RW-Constrained-Optimisation](https://github.com/P-N-Suganthan/2020-RW-Constrained-Optimisation)),
converted to comma-separated values.

## Format

Every file is a plain numeric CSV with no header, loaded by
`enoppy.paper_based.rwco_2020._common.load_data` with `numpy.loadtxt(...,
delimiter=",")`. Values are written with `%.7e`, which the original tables use
too, so the conversion is exact: each file round-trips to an array that is
`numpy.array_equal` to the original, with the same shape.

## Files

| File | Shape | Used by |
| --- | --- | --- |
| `FunctionPS1_B.csv`, `FunctionPS1_G.csv` | (30, 30) | RC34, RC37: susceptance / conductance of the 30-bus system |
| `FunctionPS1_P.csv`, `FunctionPS1_Q.csv` | (30,) | RC34, RC37: scheduled active / reactive power |
| `FunctionPS2_B.csv`, `FunctionPS2_G.csv` | (38, 38) | RC35, RC36: the 38-bus system |
| `FunctionPS2_P.csv`, `FunctionPS2_Q.csv` | (38, 6) | RC35, RC36: load magnitudes |
| `FunctionPS11_B.csv`, `FunctionPS11_G.csv` | (30, 30) | RC37-RC39: the IEEE 30-bus system |
| `FunctionPS11_P.csv`, `FunctionPS11_Q.csv` | (30,) | RC37-RC39: bus injections |
| `FunctionPS14_linedata.csv` | (37, 6) | RC40-RC44: microgrid line table |
| `FunctionRM_feed.csv` | (7, 59) | RC51-RC54: beef-cattle nutrient table |
| `FunctionRM_dairy.csv` | (14, 64) | RC55-RC57: dairy-cattle nutrient table |

## Changing these files

Do not edit them by hand. Re-derive them from the upstream `.txt` inputs and
confirm the round-trip above before committing; the recorded baselines in
`tests/fixtures/rwco/data/` pin every value they feed into, so any drift shows
up as a test failure.
