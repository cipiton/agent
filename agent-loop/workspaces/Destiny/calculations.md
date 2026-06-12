# calculations.md — Destiny Matrix Formula Reference
# Source of truth for matrixCalculator.ts
# All node values must be integers between 1–22 inclusive.

---

## Input
- DD = day of birth (1–31)
- MM = month of birth (1–12)
- YYYY = year of birth (e.g. 1990)

---

## Reduction Rule
Any calculated value > 22 must be reduced by summing its digits.
Repeat until the result is ≤ 22.
Exception: if the result is exactly 22, keep it as 22 (do not reduce further).

```
reduceToArcana(n):
  while n > 22:
    n = sum of digits of n
  return n
```

Examples:
- 23 → 2+3 = 5
- 25 → 2+5 = 7
- 30 → 3+0 = 3
- 39 → 3+9 = 12 → 1+2 = 3
- 22 → stays 22

---

## Step 1 — Primary Points (from raw birthdate)

| Node | Name       | Formula                        | Notes                          |
|------|------------|--------------------------------|--------------------------------|
| A    | Birth Day  | DD → reduce if > 22            | Personal energy / comfort zone |
| B    | Birth Month| MM (1–12, no reduction needed) | Social energy                  |
| C    | Birth Year | sum all digits of YYYY → reduce| Karmic foundation              |

Examples for DOB 07/01/1987:
- A = 7 (day 7, no reduction)
- B = 1 (January)
- C = 1+9+8+7 = 25 → 2+5 = 7

Examples for DOB 23/11/1995:
- A = 2+3 = 5
- B = 11 (November, no reduction — month max is 12)
- C = 1+9+9+5 = 24 → 2+4 = 6

---

## Step 2 — Core Synthesis Points

| Node | Name            | Formula         |
|------|-----------------|-----------------|
| D    | First Synthesis | reduce(A+B+C)   |
| E    | Centre / Core   | reduce(A+B+C+D) |

Example (A=7, B=1, C=7):
- D = reduce(7+1+7) = reduce(15) = 15
- E = reduce(7+1+7+15) = reduce(30) = 3+0 = 3

---

## Step 3 — Corner Points (Inner Square)

| Node | Name                | Formula       |
|------|---------------------|---------------|
| F    | Top-Left Corner     | reduce(A+B)   |
| G    | Top-Right Corner    | reduce(B+C)   |
| H    | Bottom-Right Corner | reduce(C+D)   |
| I    | Bottom-Left Corner  | reduce(D+A)   |

---

## Step 4 — Inner Points (Centre Connections)

| Node | Name              | Formula       |
|------|-------------------|---------------|
| J    | Left-Centre       | reduce(A+E)   |
| K    | Top-Centre        | reduce(B+E)   |
| L    | Right-Centre      | reduce(C+E)   |
| M    | Bottom-Centre     | reduce(D+E)   |

---

## Step 5 — Prosperity / Outer Line Points

| Node | Formula           |
|------|-------------------|
| N    | reduce(M+L)       |
| O    | reduce(M+N)       |
| P    | reduce(L+N)       |

---

## Step 6 — Final Outer Points

| Node | Formula           |
|------|-------------------|
| Q    | reduce(A+J)       |
| R    | reduce(B+K)       |
| S    | reduce(C+L)       |
| T    | reduce(D+M)       |

---

## All Nodes Summary (20 total)

```
A, B, C          → raw birthdate nodes
D, E             → core synthesis
F, G, H, I       → inner square corners
J, K, L, M       → centre connection points
N, O, P          → prosperity line
Q, R, S, T       → final outer points
```

---

## Node Position Map (Octagram Layout)
The chart is a square rotated 45° (diamond) with a second square overlaid.

```
             K
           /   \
         F       G
       /   \   /   \
     Q   J   E   L   S
       \   /   \   /
         I       H
           \   /
             M
           /   \
         O       P
           \   /
             N
```

Special axis lines:
- **Sky Line (Spiritual):** K → E → M (top to bottom through centre)
- **Earth Line (Material):** F → E → H or I → E → G (diagonal through centre)
- **Male Line (Active):** A → E → C (left corner to right corner)
- **Female Line (Receptive):** B → E → D (top to bottom outer)

Age markers on the outer octagram points:
- Left point = 0 years
- Top-left = 10 years
- Top = 20 years
- Top-right = 30 years
- Right = 40 years
- Bottom-right = 50 years
- Bottom = 60 years
- Bottom-left = 70 years

---

## Life Area Zones

| Zone         | Nodes       | Description                          |
|--------------|-------------|--------------------------------------|
| Character    | A, E        | Core personality and personal energy |
| Social       | B, F, G     | How you interact with the world      |
| Family       | C, H, I     | Roots, lineage, home energy          |
| Purpose      | D, K, M     | Life mission and direction           |
| Prosperity   | N, O, P     | Money, resources, material flow      |
| Karma        | J, L        | Past life patterns and karmic debts  |
| Destiny      | Q, R, S, T  | External destiny / outer life events |

---

## Worked Example — DOB: 14 March 1990

**Raw inputs:**
- DD = 14, MM = 3, YYYY = 1990

**Primary points:**
- A = 1+4 = 5
- B = 3
- C = 1+9+9+0 = 19 → 1+9 = 10

**Core synthesis:**
- D = reduce(5+3+10) = reduce(18) = 18
- E = reduce(5+3+10+18) = reduce(36) = 3+6 = 9

**Corner points:**
- F = reduce(5+3) = 8
- G = reduce(3+10) = 13
- H = reduce(10+18) = reduce(28) = 10
- I = reduce(18+5) = reduce(23) = 5

**Inner points:**
- J = reduce(5+9) = 14
- K = reduce(3+9) = 12
- L = reduce(10+9) = 19
- M = reduce(18+9) = reduce(27) = 9

**Prosperity line:**
- N = reduce(9+19) = reduce(28) = 10
- O = reduce(9+10) = 19
- P = reduce(19+10) = reduce(29) = 11

**Final outer:**
- Q = reduce(5+14) = 19
- R = reduce(3+12) = 15
- S = reduce(10+19) = reduce(29) = 11
- T = reduce(18+9) = reduce(27) = 9

---

## TypeScript Implementation Notes

```typescript
// Reduction function
function reduceToArcana(n: number): number {
  while (n > 22) {
    n = String(n).split('').reduce((sum, d) => sum + parseInt(d), 0);
  }
  return n;
}

// Primary inputs
const A = reduceToArcana(DD);
const B = MM; // no reduction, max is 12
const C = reduceToArcana([...String(YYYY)].reduce((s, d) => s + parseInt(d), 0));

// All derived nodes follow from the formulas above
```

Key TypeScript types to define in `types/matrix.ts`:
```typescript
type NodeKey = 'A'|'B'|'C'|'D'|'E'|'F'|'G'|'H'|'I'|'J'|'K'|'L'|'M'|'N'|'O'|'P'|'Q'|'R'|'S'|'T';

interface MatrixNode {
  key: NodeKey;
  value: number;        // 1–22
  label: string;        // human-readable name e.g. "Core Energy"
  zone: string;         // e.g. "Character", "Karma", "Prosperity"
  position: { x: number; y: number }; // SVG coordinate
}

interface DestinyMatrix {
  dob: string;          // ISO date string
  nodes: Record<NodeKey, MatrixNode>;
  computed_at: string;  // timestamp
}
```
