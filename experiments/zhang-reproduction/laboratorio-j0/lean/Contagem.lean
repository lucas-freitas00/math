import Std

/-!
# Simplificação aritmética da contagem

Se f = u + Bφ tem norma N e p - 1 = N + s(2u - B), o produto dos dois
máximos divisores comuns da fórmula de Smith é mdc(N, (p - 1)²).
O teorema `contagem` prova essa identidade em inteiros. O vínculo entre
o produto e a cardinalidade do núcleo comum é uma hipótese geométrica.
-/

namespace LaboratorioJ0

private theorem divisor_tres {d : Nat} (hd : d ∣ 3) : d = 1 ∨ d = 3 := by
  have := Nat.le_of_dvd (by decide) hd
  have casos : d = 0 ∨ d = 1 ∨ d = 2 ∨ d = 3 := by omega
  rcases casos with rfl | rfl | rfl | rfl <;> revert hd <;> decide

/-- A norma primitiva é coprima com b. Por isso 4n = h² + 3b² dá
mdc(n, h²) = mdc(n, 3). -/
theorem mdc_tres {a b n h : Int} (hab : Int.gcd a b = 1)
    (hn : n = a^2 - a*b + b^2) (hh : h = 2*a - b) :
    Int.gcd n (h^2) = Int.gcd n 3 := by
  have hnb : Int.gcd n b = 1 := by
    rw [show n = a^2 + (b-a)*b by rw [hn]; grind, Int.gcd_add_mul_right_left]
    exact Int.gcd_pow_left_of_gcd_eq_one hab
  have h4 : h^2 = 4*n - 3*b^2 := by
    rw [hn, hh]
    grind
  rw [h4, Int.gcd_mul_right_sub_right]
  exact Int.gcd_mul_left_right_of_gcd_eq_one (Int.gcd_pow_right_of_gcd_eq_one hnb)

/-- D = mdc(n, h) divide D' = mdc(n, h²), que divide D² e também 3.
Assim D = 1 força D' = 1, e D = 3 força D' = 3. -/
theorem mdc_primitivo {a b n h : Int} (hab : Int.gcd a b = 1)
    (hn : n = a^2 - a*b + b^2) (hh : h = 2*a - b) :
    Int.gcd n (h^2) = Int.gcd n h := by
  have h3 : Int.gcd n (h^2) ∣ 3 := by
    rw [mdc_tres hab hn hh]
    exact Int.gcd_dvd_natAbs_right n 3
  rw [show h^2 = h*h by grind] at h3 ⊢
  have hdiv := Int.gcd_dvd_gcd_mul_left_right n h h
  rcases divisor_tres (Nat.dvd_trans hdiv h3) with h1 | heq
  · have hsq := Int.gcd_mul_right_dvd_mul_gcd n h h
    rw [h1] at hsq ⊢
    exact Nat.eq_one_of_dvd_one hsq
  · rw [heq] at hdiv ⊢
    exact Nat.dvd_antisymm h3 hdiv

private theorem extrai_fator {N m d n h s : Int} (hd : d ≠ 0)
    (hs : s = 1 ∨ s = -1) (hN : N = d*(d*n)) (hm : m = d*(d*n + s*h))
    (hprim : Int.gcd n (h^2) = Int.gcd n h) :
    Int.gcd d m * Int.gcd (N/d) m = Int.gcd N (m^2) := by
  have hsq : (d*n + s*h)^2 = h^2 + (d*d*n + 2*d*s*h)*n := by
    rcases hs with rfl | rfl <;> grind
  rw [hN, hm, Int.mul_ediv_cancel_left _ hd, Int.gcd_mul_right_right,
      Int.gcd_mul_left, show d*(d*n) = (d*d)*n by grind,
      show (d*(d*n + s*h))^2 = (d*d)*((d*n + s*h)^2) by grind,
      Int.gcd_mul_left, Int.natAbs_mul, Nat.mul_assoc,
      hsq, Int.gcd_add_mul_right_right, hprim, Int.gcd_mul_right_add_right]
  rcases hs with rfl | rfl <;> simp

/-- A fórmula reduzida usa apenas p e N, inclusive quando o grupo é não cíclico. -/
theorem contagem {p N s u B d : Int} (hs : s = 1 ∨ s = -1)
    (hN : N = u^2 - u*B + B^2) (hm : p-1 = N + s*(2*u-B))
    (hd : d = Int.gcd u B) :
    Int.gcd d (p-1) * Int.gcd (N/d) (p-1) = Int.gcd N ((p-1)^2) := by
  by_cases hz : Int.gcd u B = 0
  · obtain ⟨rfl, rfl⟩ := Int.gcd_eq_zero_iff.mp hz
    simp [hd, hm, hN]
  let a := u/d
  let b := B/d
  let n := a^2 - a*b + b^2
  let h := 2*a - b
  have hu : d*a = u := Int.mul_ediv_cancel_of_dvd (by rw [hd]; exact Int.gcd_dvd_left ..)
  have hb : d*b = B := Int.mul_ediv_cancel_of_dvd (by rw [hd]; exact Int.gcd_dvd_right ..)
  have hab : Int.gcd a b = 1 := by
    unfold a b
    rw [hd]
    exact Int.gcd_ediv_gcd_ediv_gcd (by omega)
  have hn : N = d*(d*n) := by
    unfold n
    rw [hN, ← hu, ← hb]
    grind
  have hfactor : p-1 = d*(d*n + s*h) := by
    unfold h
    rw [hm, hn, ← hu, ← hb]
    grind
  exact extrai_fator (by omega) hs hn hfactor (mdc_primitivo hab rfl rfl)

/-- C conta os pontos afins. O termo adicional corresponde ao ponto no infinito.
A hipótese hSmith fornece o número de pontos do núcleo comum. -/
theorem contagem_afim {p N t s u B d : Int} {C : Nat} (hs : s = 1 ∨ s = -1)
    (hN : N = p + 1 - s*t) (hn : N = u^2 - u*B + B^2)
    (ht : t - 2*s = 2*u-B) (hd : d = Int.gcd u B)
    (hSmith : C + 1 = Int.gcd d (p-1) * Int.gcd (N/d) (p-1)) :
    C + 1 = Int.gcd N ((p-1)^2) := by
  have hm : p-1 = N + s*(2*u-B) := by
    rw [hN, ← ht]
    rcases hs with rfl | rfl <;> grind
  exact hSmith.trans (contagem hs hn hm hd)

end LaboratorioJ0
