# radioactive-decay-fit

A two-point half-life estimate under a single-component exponential-decay model.

## How it works

From positive counts N₁ and N₂ at t₁ < t₂ with N₂ < N₁, it returns (t₂ − t₁) ln(2)/ln(N₁/N₂). The result uses the same time unit as the timestamps.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m radioactive_decay_fit '{"t1":0,"count1":100,"t2":10,"count2":50}'
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

This exact two-point calculation does not estimate uncertainty or correct for background, detector efficiency, dead time, or multiple isotopes. Real counting data need a statistical model and uncertainty analysis.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
