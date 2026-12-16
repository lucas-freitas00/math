import Std

/-!
Congruências inteiras usadas na classificação dos modelos pequenos.
Reduzimos os inteiros a representantes em Fin 9 ou Fin 3 antes de conferir
as tabelas no núcleo do Lean. Não há hipótese de primalidade.
-/

namespace Residuos

private theorem digito (m : Nat) (hm : 0 < m) (a : Int) :
    ∃ r : Fin m, a % (m : Int) = (r.val : Int) := by
  have pos := Int.natCast_pos.mpr hm
  have hn := Int.emod_nonneg a (Int.ne_of_gt pos)
  exact ⟨⟨(a % (m : Int)).toNat, (Int.toNat_lt hn).mpr (Int.emod_lt_of_pos a pos)⟩,
    (Int.toNat_of_nonneg hn).symm⟩

/-- Para p ≡ 1 (mod 3), a soma das duas expressões à esquerda
das congruências é 3p + 2 ≡ 5 (mod 9). -/
theorem soma_nove (p n : Int) (hp : p % 3 = 1) :
    (2*p + 2 - n) % 9 = 0 ↔ (p+n) % 9 = 5 := by
  obtain ⟨a, ha⟩ := digito 9 (by decide) p
  obtain ⟨b, hb⟩ := digito 9 (by decide) n
  erw [← Int.emod_emod_of_dvd p (by decide : (3 : Int) ∣ 9), ha] at hp
  erw [Int.sub_emod, Int.add_emod (2*p), Int.mul_emod 2 p, Int.add_emod p n, ha, hb]
  have tabela : ∀ i j : Fin 9, (i.val : Int) % 3 = 1 →
      ((((2 * (i.val : Int)) % 9 + 2) % 9 - j.val) % 9 = 0 ↔
      ((i.val : Int) + j.val) % 9 = 5) := by decide +kernel
  exact tabela a b hp

/-- O terceiro polinômio ciclotômico não tem raiz módulo 9. -/
theorem ciclotomico (k : Int) : (k^2 + k + 1) % 9 ≠ 0 := by
  obtain ⟨a, ha⟩ := digito 9 (by decide) k
  erw [Int.pow_succ, Int.pow_one, Int.add_emod, Int.add_emod (k*k), Int.mul_emod, ha]
  have tabela : ∀ i : Fin 9,
      ((((i.val : Int) * i.val) % 9 + i.val) % 9 + 1) % 9 ≠ 0 := by decide +kernel
  exact tabela a

/-- Redução dos dois sentidos de rotação em expoentes módulo 3. -/
theorem orientacao (e B d : Int) (h : (2*d + e) % 3 = (-B) % 3) :
    d % 3 = (B+e) % 3 ∧ (-d) % 3 = (-B-e) % 3 := by
  obtain ⟨a, ha⟩ := digito 3 (by decide) e
  obtain ⟨b, hb⟩ := digito 3 (by decide) B
  obtain ⟨c, hc⟩ := digito 3 (by decide) d
  erw [Int.add_emod, Int.mul_emod, Int.neg_eq_neg_one_mul B, Int.mul_emod (-1), ha, hb, hc] at h
  erw [Int.add_emod B, Int.neg_eq_neg_one_mul d, Int.mul_emod (-1), Int.sub_emod,
    Int.neg_eq_neg_one_mul B, Int.mul_emod (-1) B, ha, hb, hc]
  have tabela : ∀ i j k : Fin 3, ((2 * (k.val : Int)) % 3 + i.val) % 3 = (2 * (j.val : Int)) % 3 →
      (k.val : Int) = ((j.val : Int) + i.val) % 3 ∧
      (2 * (k.val : Int)) % 3 = ((2 * (j.val : Int)) % 3 - i.val) % 3 := by decide +kernel
  exact tabela a b c h

theorem nulo_iff (d e : Int) : (2*d + e) % 3 = 0 ↔ d % 3 = e % 3 := by
  obtain ⟨a, ha⟩ := digito 3 (by decide) d
  obtain ⟨b, hb⟩ := digito 3 (by decide) e
  erw [Int.add_emod, Int.mul_emod, ha, hb]
  have tabela : ∀ i j : Fin 3,
      ((2 * (i.val : Int)) % 3 + j.val) % 3 = 0 ↔ (i.val : Int) = j.val := by decide +kernel
  exact tabela a b

end Residuos

#print axioms Residuos.soma_nove
#print axioms Residuos.ciclotomico
#print axioms Residuos.orientacao
#print axioms Residuos.nulo_iff
