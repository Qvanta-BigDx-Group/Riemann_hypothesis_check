import Mathlib
import Main

/- Independent check targets for the five public results.
   Adapted from the propositions in lsernau/grh-lean, grh/src/Statements.lean
   (Anthropic, PBC, Apache-2.0). We use our own namespace and explicit binders. -/
namespace Expected

def zeta : Prop :=
  ∀ z : ℂ, riemannZeta z = 0 →
    (¬ ∃ k : ℕ, z = -2 * ((k : ℂ) + 1)) → z ≠ 1 → z.re = 1 / 2

def halfPlane : Prop :=
  ∀ (q : ℕ) [NeZero q] (ψ : DirichletCharacter ℂ q) (z : ℂ),
    1 / 2 < z.re → (ψ ≠ 1 ∨ z ≠ 1) → DirichletCharacter.LFunction ψ z ≠ 0

def strip : Prop :=
  ∀ (q : ℕ) [NeZero q] (ψ : DirichletCharacter ℂ q) (z : ℂ),
    0 < z.re → z.re < 1 → DirichletCharacter.LFunction ψ z = 0 → z.re = 1 / 2

def primitive : Prop :=
  ∀ (q : ℕ) [NeZero q] (ψ : DirichletCharacter ℂ q), ψ.IsPrimitive →
    ∀ z : ℂ, 0 < z.re → z.re < 1 → DirichletCharacter.LFunction ψ z = 0 →
      z.re = 1 / 2

end Expected

/- Each term on the right comes from the pinned upstream project.
   A mismatch with the expected type makes this module fail to build. -/
namespace Reproduction

theorem rh : RiemannHypothesis := _root_.riemannHypothesis
theorem zeta : Expected.zeta := _root_.riemannZeta_eq_zero_re
theorem halfPlane : Expected.halfPlane := _root_.LFunction_ne_zero_of_half_lt_re
theorem strip : Expected.strip := _root_.LFunction_eq_zero_re
theorem primitive : Expected.primitive := _root_.LFunction_eq_zero_re_of_isPrimitive

end Reproduction

#print axioms Reproduction.rh
#print axioms Reproduction.zeta
#print axioms Reproduction.halfPlane
#print axioms Reproduction.strip
#print axioms Reproduction.primitive
