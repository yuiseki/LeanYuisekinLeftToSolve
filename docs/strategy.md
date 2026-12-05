# Strategy

## Aim

Resolve an open problem in geometry completely, by proof or disproof, and
check the result in Lean 4.

## What makes a problem a good target

Complete resolution is more likely where the problem is a single, finite
instance that a correct method can settle, rather than an asymptotic
statement. Typical shapes:

- the exact optimum of a specific extremal configuration (one value of n),
  where the gap between the known lower and upper bounds is small and the
  known methods for nearby n are computer-assisted case analyses;
- an existence question decidable by exhaustive search over combinatorial
  types (order types, contact graphs, triangulations), possibly through SAT
  with checkable certificates;
- a conjecture with a candidate counterexample that a search could find and
  Lean could verify exactly.

Asymptotic or structural conjectures (for example the chromatic number of the
plane, the unit distance conjecture) are recorded but chosen only when a
concrete route is visible.

## Division of labour

The main agent scouts and plans. Spare agents work on missions. A mission is
self-contained: a researcher who reads only the mission and the files it
cites can start.

## Using existing libraries

Existing libraries (see [research-assets.md](research-assets.md)) count in a
candidate's favour but are not required. If a promising problem needs a new
foundation, building it can be a mission.
