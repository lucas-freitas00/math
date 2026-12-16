import Std

/-!
# Parte aritmética do critério de coincidência

Na base (1, φ), com φ² + φ + 1 = 0, escrevemos f = π - s = u + vφ.
O teorema `criterio` liga a divisibilidade por N à existência de uma
unidade de Eisenstein que leva f ao seu conjugado.

As identificações de N e do traço são hipóteses. A interpretação em
endomorfismos de curvas, o tamanho dos núcleos e a contagem de pontos
pela forma normal de Smith ficam fora desta prova.
-/

namespace LaboratorioJ0

/-- Norma de u + vφ na base (1, φ). -/
def norma (u v : Int) : Int := u^2 - u*v + v^2

/-- Existe a + bφ de norma 1 tal que (a + bφ)f = (u - v) - vφ. -/
def associados (u v : Int) : Prop :=
  ∃ a b : Int, norma a b = 1 ∧ a*u - b*v = u-v ∧ a*v + b*(u-v) = -v

/-- A troca de quadrados vale para os dois sinais, sem dividir por N. -/
theorem divisibilidade_traco {p N t s : Int} (hs : s = 1 ∨ s = -1)
    (hN : N = p + 1 - s*t) :
    N ∣ (p-1)^2 ↔ N ∣ (t-2*s)^2 := by
  have idq : (p-1)^2 = (t-2*s)^2 + N * (2*(p-1) - N) := by
    rw [hN]
    rcases hs with rfl | rfl <;> grind
  constructor
  · rintro ⟨q, hq⟩
    refine ⟨q - (2*(p-1) - N), ?_⟩
    rw [Int.mul_sub, ← hq, idq]
    omega
  · rintro ⟨q, hq⟩
    refine ⟨q + (2*(p-1) - N), ?_⟩
    rw [Int.mul_add, ← hq, idq]

private theorem quadrado_pos {x : Int} (hx : x ≠ 0) : 0 < x^2 := by
  by_cases hp : 0 < x
  · rw [show x^2 = x*x by grind]
    exact Int.mul_pos hp hp
  · have hn : 0 < -x := by omega
    rw [show x^2 = (-x)*(-x) by grind]
    exact Int.mul_pos hn hn

/-- Em x² = 3y², reduzir módulo 3 força x = 3k, e então y² = 3k². -/
private theorem passo_descida {x y : Int} (h : x^2 = 3*y^2) :
    ∃ k : Int, x = 3*k ∧ y^2 = 3*k^2 := by
  let k := x / 3
  have resto : x = 3*k ∨ x = 3*k + 1 ∨ x = 3*k + 2 := by
    unfold k
    omega
  rcases resto with h0 | h1 | h2
  · refine ⟨k, h0, ?_⟩
    rw [h0, show (3*k)^2 = 9*k^2 by grind] at h
    omega
  · rw [h1, show (3*k+1)^2 = 3*(3*k^2 + 2*k) + 1 by grind] at h
    omega
  · rw [h2, show (3*k+2)^2 = 3*(3*k^2 + 4*k + 1) + 1 by grind] at h
    omega

/-- Duas aplicações do passo dividem a segunda coordenada por 3. -/
private theorem exclui_dois (x y : Int) (hy : y ≠ 0) (h : x^2 = 3*y^2) :
    False := by
  obtain ⟨k, _, hk⟩ := passo_descida h
  obtain ⟨l, hl, hkl⟩ := passo_descida hk
  exact exclui_dois k l (by omega) hkl
termination_by y.natAbs
decreasing_by omega

/-- Os únicos quocientes inteiros possíveis para o quadrado do traço de f. -/
theorem quocientes {N x v r : Int} (hv : v ≠ 0)
    (hn : 4*N = x^2 + 3*v^2) (hr : x^2 = N*r) :
    r = 0 ∨ r = 1 ∨ r = 3 := by
  have hp := quadrado_pos hv
  have hx : 0 ≤ x^2 := by
    by_cases h : x = 0
    · simp [h]
    · have := quadrado_pos h
      omega
  have hN : 0 < N := by omega
  have h0 : 0 ≤ r := by
    by_cases h : 0 ≤ r
    · exact h
    · have hm := Int.mul_pos hN (show 0 < -r by omega)
      rw [Int.mul_neg] at hm
      omega
  have h4 : r < 4 := by
    by_cases h : r < 4
    · exact h
    · have hm := Int.mul_nonneg (show 0 ≤ N by omega) (show 0 ≤ r-4 by omega)
      rw [Int.mul_sub] at hm
      omega
  have h2 : r ≠ 2 := by
    intro h
    subst r
    exact exclui_dois x v hv (by omega)
  omega

private theorem iguais_ou_opostos {x y : Int} (h : x^2 = y^2) :
    x = y ∨ x = -y := by
  have hz : (x-y)*(x+y) = 0 := by
    rw [show (x-y)*(x+y) = x^2 - y^2 by grind, h]
    omega
  rcases Int.mul_eq_zero.mp hz with h1 | h1 <;> omega

/-- Os cinco casos lineares fornecem explicitamente -1, φ², φ, -φ e -φ². -/
theorem criterio_norma {u v : Int} (hv : v ≠ 0) :
    norma u v ∣ (2*u-v)^2 ↔ associados u v := by
  constructor
  · rintro ⟨r, hr⟩
    have hn : 4 * norma u v = (2*u-v)^2 + 3*v^2 := by
      unfold norma
      grind
    rcases quocientes hv hn hr with rfl | rfl | rfl
    · have h := iguais_ou_opostos (x := 2*u-v) (y := 0) (by simp [hr])
      exact ⟨-1, 0, by decide, by omega, by omega⟩
    · have h := iguais_ou_opostos (x := 2*u-v) (y := v) (by omega)
      rcases h with h | h
      · exact ⟨-1, -1, by decide, by omega, by omega⟩
      · exact ⟨0, 1, by decide, by omega, by omega⟩
    · have h := iguais_ou_opostos (x := 2*u-v) (y := 3*v) (by
        rw [show (3*v)^2 = 9*v^2 by grind]
        omega)
      rcases h with h | h
      · exact ⟨0, -1, by decide, by omega, by omega⟩
      · exact ⟨1, 1, by decide, by omega, by omega⟩
  · -- Reciprocamente, o quociente é 2 mais o traço do multiplicador.
    rintro ⟨a, b, _, hreal, himag⟩
    refine ⟨2 + (2*a-b), ?_⟩
    have hid : norma u v * (2*a-b) =
        (2*u-v)*(a*u-b*v) + (2*v-u)*(a*v+b*(u-v)) := by
      unfold norma
      grind
    rw [Int.mul_add, hid, hreal, himag]
    unfold norma
    grind

/-- Critério aritmético para f = π - s, com s = ±1 e v não nulo. -/
theorem criterio {p N t s u v : Int} (hs : s = 1 ∨ s = -1)
    (hN : N = p + 1 - s*t) (hn : N = norma u v)
    (ht : t - 2*s = 2*u-v) (hv : v ≠ 0) :
    N ∣ (p-1)^2 ↔ associados u v := by
  rw [divisibilidade_traco hs hN, ht, hn]
  exact criterio_norma hv

end LaboratorioJ0
