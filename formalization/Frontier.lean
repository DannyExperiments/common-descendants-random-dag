import Std

namespace CommonDescendants

/-- The ascending product (k+1) ⋯ (k+r), used to weight the unresolved arrows. -/
def weight (k : Nat) : Nat → Nat
  | 0 => 1
  | r+1 => weight k r * (k+r+1)

/-- Exact cancellation of the linear growth term, with the index shifted to avoid
truncated subtraction: (k+1)R_(k+1) = (k+1+r)R_k. -/
theorem weight_shift (k r : Nat) :
    (k+1) * weight (k+1) r = (k+1+r) * weight k r := by
  induction r with
  | zero => simp [weight]
  | succ r ih =>
    simp only [weight, ← Nat.mul_assoc, ih]
    have hz : k + 1 + r + 1 = k + 1 + (r + 1) := by omega
    have hy : k + r + 1 = k + 1 + r := by omega
    rw [hz, hy]
    ac_rfl

/-- Change in the unresolved population when z of y arrows hit the level.
The hit vertex creates just one batch of d new arrows. -/
def next (d y z : Nat) := y - z + d * min z 1

/-- The collision-free linear branching update overcounts exactly d arrows
per hit beyond the first. We write d=r+1. -/
theorem collision_accounting (r y z : Nat) (hz : z ≤ y) :
    next (r+1) y z + (r+1) * (z-1) = y + r*z := by
  cases z with
  | zero => simp [next]
  | succ z =>
    simp [next, Nat.succ_mul, Nat.mul_succ]
    omega

/-- Twice the number of excess hits is at most the number of ordered
distinct hit pairs. Taking expectations gives the collision drift bound
for binomial hits. -/
theorem excess_le_pairs (z : Nat) : 2*(z-1) ≤ z*(z-1) := by
  by_cases h : 2 ≤ z
  · exact Nat.mul_le_mul_right (z-1) h
  · have h' : z-1 = 0 := by omega
    simp [h']

theorem next_le_linear (r y z : Nat) (hz : z ≤ y) :
    next (r+1) y z ≤ y + r*z := by
  have h := collision_accounting r y z hz
  omega

#print axioms CommonDescendants.weight_shift
#print axioms CommonDescendants.collision_accounting
#print axioms CommonDescendants.excess_le_pairs
#print axioms CommonDescendants.next_le_linear

end CommonDescendants
