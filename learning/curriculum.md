# Stage 1 curriculum: core library

Book: Alessandro de Iaco Veris, *Fundamental Concepts of Liquid-Propellant Rocket Engines*
(Springer, 2021).

Section names follow the publisher's table of contents. Where a section is split across two
weeks, the split point is a suggestion: adjust it to your copy. Assumes 6 to 8 hours a week,
roughly a third reading and two thirds building.

Each week: read first, work one of the book's examples by hand, then write the code.

| Week | Read | Build | Check question |
|---|---|---|---|
| 1 | Preface. Chapter 1: "The generation of thrust" | Repo, pytest, ruff, GitHub Actions. One trivial function with a passing test. | Why does thrust have a pressure term as well as a momentum term? |
| 2 | Chapter 1: "The gas flow through the combustion chamber and the nozzle", first part (isentropic relations, stagnation conditions) | Functions 1 and 2: temperature ratio and pressure ratio from Mach number | What assumptions make the flow isentropic, and where do they fail in a real engine? |
| 3 | Same section, second part (converging-diverging nozzle, area ratio, choking) | Functions 3 and 4: area ratio from Mach, and Mach from area ratio with a root-finder | Why does one area ratio give two Mach numbers, and how does your solver pick one? |
| 4 | Chapter 1: "Performance indicators", first part | Functions 5 to 7: choked mass flow, characteristic velocity, exit velocity | What does characteristic velocity measure, and why is it independent of the nozzle? |
| 5 | "Performance indicators", second part. Chapter 2: "Performance of a thrust chamber" | Functions 8 to 10: thrust coefficient, thrust and specific impulse, ambient pressure at altitude | Why does the same engine have a higher specific impulse in vacuum? |
| 6 | Chapter 1: "Liquid propellants for high-thrust rocket engines" and "Combustion of propellants in steady state" | `chemistry.py`: flame temperature and gas properties from propellants and mixture ratio, using a combustion library | Why is peak specific impulse usually not at the stoichiometric mixture ratio? |
| 7 | Chapter 2: "The principal components of a thrust chamber". The book's data tables on existing engines. | Validation suite against five real engines, with sources recorded | Name three loss sources that explain why your ideal numbers run high. |
| 8 | Chapter 1: "The principal components of a liquid-propellant rocket engine". Skim "Combustion of propellants in unsteady state". | Command-line interface, README, tag version 0.1 | Which parts of a real engine does this library not model yet? |

## Weekly rhythm

- **Start of week:** ask the learning supervisor "what next".
- **After each pull request:** ask it to review the pull request.
- **End of week:** run the weekly review.

## After Stage 1

Chapter 2 (the rest), then the feed system chapters, map onto Stage 3 (transient simulation).
Write that curriculum when Stage 2 is under way.
