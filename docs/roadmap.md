# Roadmap

Dates assume a January 2027 start and 6 to 8 hours a week. They are estimates.

| Stage | What | Target | Done when |
|---|---|---|---|
| 1 | Core library (Python) | End of February 2027 | Reproduces published numbers for real engines |
| 2 | Design tool (web app) | End of April 2027 | A live page sizes an engine from inputs |
| 3 | Transient simulation | End of August 2027 | An engine can start, throttle, and shut down in simulation |
| 4 | Test stand (Unreal Engine 5) | Early 2028 | A 3D stand can be hot-fired with live telemetry |
| 5 | Flight | Open-ended | The engine flies on a vehicle |

Each stage ends with something usable before the next one begins.

## Stage 1: core library

Done when one command takes propellants, chamber pressure, mixture ratio, and nozzle geometry and
returns thrust and specific impulse that match real engines within a stated tolerance.

### Package structure

```
razzo/
  units.py        unit conversions
  gas.py          isentropic flow relations
  nozzle.py       area ratio, exit conditions, thrust coefficient
  performance.py  characteristic velocity, thrust, specific impulse
  atmosphere.py   ambient pressure versus altitude
  chemistry.py    flame temperature and gas properties
  sizing.py       throat and exit area from a thrust target
  engines/        reference data for real engines, with sources
tests/
```

### First ten functions, in order

1. Temperature ratio from Mach number and specific heat ratio
2. Pressure ratio from the same inputs
3. Nozzle area ratio from Mach number
4. Mach number from area ratio (needs a numerical root-finder)
5. Choked mass flow through the throat
6. Characteristic velocity
7. Exhaust exit velocity
8. Thrust coefficient, including ambient pressure
9. Thrust and specific impulse at sea level and in vacuum
10. Ambient pressure at altitude, giving a thrust-versus-altitude curve

Functions 1 to 10 first take chamber temperature and gas properties as given inputs.
`chemistry.py` then computes them from propellants and mixture ratio using an existing
combustion library (Cantera, or RocketCEA). Do not write the chemistry solver by hand in Stage 1.

### Validation

- First: worked examples from the book, which should match almost exactly.
- Then real engines covering different propellants and cycles: RL10, Merlin 1D, F-1, RS-25, Raptor.
- Ideal theory overpredicts real performance by a few percent. Tests assert "within X percent",
  and each gap should be explained.
- Record the source next to every reference number in `engines/`.

### Weeks

| Weeks | Work |
|---|---|
| 1 | Setup, repo, first test passing |
| 2 to 3 | Functions 1 to 4 (gas and nozzle) |
| 4 to 5 | Functions 5 to 10 (performance, atmosphere) |
| 6 | Chemistry integration |
| 7 | Engine validation suite |
| 8 | Command-line interface, README, tag version 0.1 |

The matching reading is in `learning/curriculum.md`.

## Stage 2: design tool

A `web/` folder with a small app that calls the library. Inputs go in; a sized engine comes out
with performance curves and a nozzle contour. The skills map can be rendered as a progress page.

## Stage 3: transient simulation

A `sim/` folder holding engine state (tank levels, pump speed, chamber pressure, wall
temperature), component models, and a time-stepper. The Stage 1 functions are called at every
step. Key test: a simulated startup settles to the Stage 1 steady-state answer.

Real combustion cannot be simulated in real time, so this stage uses fast simplified models tuned
against real data, the way racing simulators handle tires.

## Stage 4: test stand in Unreal Engine 5

The simulation and Unreal stay separate programs.

1. First version: the Python simulation runs as a local server and streams its state many times a
   second. Unreal reads the stream and drives the plume, gauges, and sound. Controls in Unreal
   send throttle and valve commands back.
2. Later, if needed: port the time-critical parts to C++ inside Unreal.

Unreal work starts once an engine can start, throttle, and shut down in simulation. Claude Code
can drive the Unreal editor through Epic's Unreal MCP plugin.

Start in first person. Third person can be added later without touching the simulation.

## Stage 5: flight

Mount the engine on a vehicle and fly it.

## Secondary project

A software-startup business game (customer conversations driven by language-model characters,
finding an idea, go-to-market, hiring). Parked. A text prototype of one customer conversation
loop is the first step when it is picked up.
