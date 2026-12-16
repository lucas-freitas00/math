import Std

/-!
# Parte aritmética da classificação para j arbitrário

Na família N = r k², p − 1 = r k (k+1), com r ∈ {1,2,3}, o primeiro
divisor elementar d divide k. O núcleo de [p−1] tem |rk| d pontos se
o grupo tem divisores elementares d e N/d. A identificação geométrica
das curvas de coincidência total está em classificacao.md.
-/

namespace LaboratorioJ0

theorem divisor_elementar {r k d : Int} (hr : 1 ≤ r ∧ r ≤ 3)
    (hd : d ≠ 0) (hdiv : d^2 ∣ r*k^2) : d ∣ k := by
  let g : Int := Int.gcd d k
  have hg : 0 < Int.gcd d k := by
    apply Nat.pos_of_ne_zero
    intro hz
    exact hd (Int.gcd_eq_zero_iff.mp hz).1
  have hg0 : g ≠ 0 := by unfold g; omega
  let a := d/g
  let b := k/g
  have hd' : g*a = d := Int.mul_ediv_cancel_of_dvd (Int.gcd_dvd_left d k)
  have hk' : g*b = k := Int.mul_ediv_cancel_of_dvd (Int.gcd_dvd_right d k)
  have hcop : Int.gcd (a^2) (b^2) = 1 :=
    Int.gcd_pow_left_of_gcd_eq_one
      (Int.gcd_pow_right_of_gcd_eq_one (Int.gcd_ediv_gcd_ediv_gcd hg))
  have ha : a^2 ∣ r*b^2 := by
    apply Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero hg0 (m := 2))
    rw [show g^2*a^2 = d^2 by rw [← hd']; grind,
        show g^2*(r*b^2) = r*k^2 by rw [← hk']; grind]
    exact hdiv
  have hbound : a.natAbs^2 ∣ r.natAbs := by
    rw [← Int.natAbs_pow, ← Int.gcd_eq_natAbs_left ha,
        Int.gcd_mul_left_right_of_gcd_eq_one hcop]
    exact Int.gcd_dvd_natAbs_right _ _
  have hle := Nat.le_of_dvd (show 0 < r.natAbs by omega) hbound
  have ha1 : a = 1 ∨ a = -1 := by
    by_cases h : 2 ≤ a.natAbs
    · have h4 := Nat.mul_le_mul h h
      rw [show a.natAbs^2 = a.natAbs*a.natAbs by grind] at hle
      omega
    · have h0 : a ≠ 0 := by intro ha0; rw [ha0, Int.mul_zero] at hd'; omega
      omega
  rcases ha1 with hh | hh
  · exact ⟨b, by rw [← hd', hh, Int.mul_one, hk']⟩
  · exact ⟨-b, by rw [← hd', hh, ← hk']; grind⟩

theorem contagem_candidata {r k d N m : Int} (hr : 1 ≤ r ∧ r ≤ 3)
    (hd : d ≠ 0) (hN : N = r*k^2) (hm : m = r*k*(k+1)) (hdiv : d^2 ∣ N) :
    Int.gcd d m * Int.gcd (N/d) m = d.natAbs * (r*k).natAbs := by
  obtain ⟨b, hb⟩ := divisor_elementar hr hd (hN ▸ hdiv : d^2 ∣ r*k^2)
  have hdm : d ∣ m := ⟨r*b*(k+1), by rw [hm, hb]; grind⟩
  have hNb : N = d*(r*k*b) := by rw [hN, hb]; grind
  have hcop : Int.gcd b (k+1) = 1 := by
    rw [hb, Int.gcd_mul_right_add_right, Int.gcd_one_right]
  rw [Int.gcd_eq_natAbs_left hdm, hNb, Int.mul_ediv_cancel_left _ hd, hm,
      Int.gcd_mul_left, hcop, Nat.mul_one]

end LaboratorioJ0
