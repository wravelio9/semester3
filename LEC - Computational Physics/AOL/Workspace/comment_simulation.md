# Komentar simulation.py

Semua komentar dan docstring dari `simulation.py`. Nomor baris mengacu ke versi tanpa komentar.

## Modul

```text
RLC front end + LED string for the SCIE6063001 AOL case study.

Topology:  EMF -- Rs -- L --+-- a --+-- R_led -- LED (x3) --+
                            C                               |
            ----------------+-- b --------------------------+
LED model: ideal 2 V drop, no internal resistance, blocks reverse current.
Run: python simulation.py   (writes results.txt and the figures)
```

## Konstanta / tingkat modul

- **Baris 9**, `VRMS, VP = 5.0, 5.0 * np.sqrt(2)`
  "5 V" read as rms

- **Baris 14**, `KEEP = 0.8`
  light we accept to lose in exchange for a stronger filtering

## `simulate()`

```text
Trapezoidal rule. Rs/Rb include their own internal resistance; inputs may be arrays.

States: i (inductor), v (ideal part of C). At every step the LEDs are first assumed off;
where that gives v_ab > 2 V the step is solved again with the LEDs on.
Returns t, v_ab, current of one LED, inductor current.
```

- **Baris 19**, `R1 = Rs + 2 * RINT`
  EMF and inductor

## `outputs()`

- **Baris 25**, `def outputs(i, v, on):`
  solve the output node

## `simulate()`

- **Baris 35**, `ci, cv = i + h * di, v + h * dv`
  known half of the trapezoid

- **Baris 39**, `a11 = 1 + h / L * (R1 + rc / m); a12 = h / (L * m)`
  u = (v + rc*i + rc*g*Vled)/m ;  C dv = i - g*(u - Vled)

## `metrics()`

- **Baris 58**, `s = t >= t[-1] - 4 / F - 1e-9`
  last four periods

## `gain()`

```text
|v_ab / emf| of the unloaded R-L-C low pass (internal resistances included).
```

## `branch_options()`

```text
One table resistor, or two in series, each with 0.1 ohm; >=100 ohm.
```

## `sweep()`

- **Baris 91**, `for ph in (0.0, np.pi / 2):`
  worst case: only one LED left working, switched on at zero or at crest

## `ivp_check()`

```text
Independent solution with scipy's adaptive implicit Radau solver.
```

## `bridge()`

```text
Outlook only: four 0.7 V silicon diodes (NOT in the table) ahead of the same filter.
```

## `quasi_static()`

```text
Closed form when L and C are negligible at 20 Hz: peak, mean (mA), duty (%).
```

## `main()`

- **Baris 180**, `ref_t, ref = ivp_check(Rs, l, c, rb)`
  numerical error

- **Baris 193**, `B, O = "#257de0", "#f47230"`
  figures: colours are slots 1-2 of the validated default palette

- **Baris 216**, `pk = d3[2].max()`
  self-checks
