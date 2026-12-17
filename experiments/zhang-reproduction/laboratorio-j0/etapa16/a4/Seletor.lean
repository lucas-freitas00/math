import Std

/-! Kiltz v1, §§8.3 e 15.2. Núcleo algébrico do critério A4-R.
    As relações de traço são hipóteses justificadas no README. -/
namespace Seletor
open Lean.Grind
variable {R : Type} [CommRing R]

def soma (b : Nat → R) : Nat → R
  | 0 => 0
  | k + 1 => soma b k + b k

private theorem anulaSoma (x : R) (b : Nat → R) (k : Nat)
    (h : ∀ i < k, x * b i = 0) : x * soma b k = 0 := by
  induction k with
  | zero => rw [soma]; grind
  | succ k ih =>
    have hx := ih (by intro i hi; exact h i (by omega))
    have hk := h k (by omega)
    rw [soma]
    grind

/-- Os primeiros n traços e os coeficientes da derivada têm o mesmo anulador. -/
theorem triangular (n : Nat) (x : R) (c s d : Nat → R)
    (hd : ∀ k < n, d k = s k + soma (fun i => c (k-i) * s i) k) :
    (∀ k < n, x * s k = 0) ↔ (∀ k < n, x * d k = 0) := by
  have passo (k : Nat) (hk : k < n) (h : ∀ i < k, x * s i = 0) :
      x * d k = x * s k := by
    have hz := anulaSoma x (fun i => c (k-i) * s i) k (by
      intro i hi
      have := h i hi
      grind)
    rw [hd k hk]
    grind
  constructor
  · intro h k hk
    rw [passo k hk (by intro i hi; exact h i (by omega)), h k hk]
  · intro h k hk
    induction k using Nat.strongRecOn with
    | ind k ih =>
      rw [← passo k hk (by intro i hi; exact ih i hi (by omega)), h k hk]

/-- L é a seleção por traço nos monômios. E é a avaliação prevista.
    O escalar x representa f(a). Não há cancelamento de não unidades. -/
theorem criterio (n : Nat) (x a : R) (c s d L E : Nat → R)
    (hd : ∀ k < n, d k = s k + soma (fun i => c (k-i) * s i) k)
    (h0 : L 0 = E 0)
    (hL : ∀ k < n, L (k+1) = a * L k - x * s k)
    (hE : ∀ k < n, E (k+1) = a * E k) :
    (∀ k ≤ n, L k = E k) ↔ (∀ k < n, x * d k = 0) := by
  rw [← triangular n x c s d hd]
  constructor
  · intro h k hk
    have e := h (k+1) hk
    rw [hL k hk, hE k hk, h k (by omega)] at e
    grind
  · intro h k hk
    induction k with
    | zero => exact h0
    | succ k ih =>
      rw [hL k hk, hE k hk, ih (by omega), h k hk]
      grind

/-- A relação mônica estende o critério a todos os graus. -/
theorem todos (n : Nat) (x a : R) (c s d L E : Nat → R)
    (hd : ∀ k < n, d k = s k + soma (fun i => c (k-i) * s i) k)
    (hs : ∀ k, s (k+n) = -soma (fun i => c (n-i) * s (k+i)) n)
    (h0 : L 0 = E 0)
    (hL : ∀ k, L (k+1) = a * L k - x * s k)
    (hE : ∀ k, E (k+1) = a * E k) :
    (∀ k, L k = E k) ↔ (∀ k < n, x * d k = 0) := by
  constructor
  · intro h
    apply (criterio n x a c s d L E hd h0 (fun k _ => hL k) (fun k _ => hE k)).mp
    exact fun k _ => h k
  · intro h
    have base := (triangular n x c s d hd).mpr h
    have anula (k : Nat) : x * s k = 0 := by
      induction k using Nat.strongRecOn with
      | ind k ih =>
        by_cases hk : k < n
        · exact base k hk
        · have hz := anulaSoma x (fun i => c (n-i) * s (k-n+i)) n (by
            intro i hi
            have := ih (k-n+i) (by omega)
            grind)
          rw [show k = k-n+n by omega, hs]
          grind
    intro k
    induction k with
    | zero => exact h0
    | succ k ih =>
      rw [hL, hE, ih, anula k]
      grind

end Seletor
#print axioms Seletor.triangular
#print axioms Seletor.criterio
#print axioms Seletor.todos
