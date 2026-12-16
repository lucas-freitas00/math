import Duplo

/-!
Certificados adicionais para as duas composições e para a orientação cúbica.
As provas geométricas e a soma de Jacobi estão em orientacao.md.
-/
namespace BitcoinPeriodo.Duplo

set_option maxRecDepth 4096
set_option maxHeartbeats 3000000

def L : Nat := 96*R
def mais : Nat := 2*p
def menos : Nat := (p+n)/2
def fatoresL : List Nat := 3 :: fatoresK

theorem parametros_compostos :
    2*menos = p+n ∧ 2*L+1 = n ∧ produto fatoresL = L ∧ Nat.lcm k M = L ∧
    Nat.gcd k M = R := by decide +kernel

private theorem primosL : ∀ q ∈ fatoresL, Primo q := by
  intro q hq
  rcases List.mem_cons.mp hq with rfl | h
  · exact primosM _ (by simp [fatoresM])
  · exact primos _ (by simp [h])

private theorem teste (a : Nat) (ha : pot a n 256 L = 1)
    (hf : ∀ q ∈ fatoresL, pot a n 256 (L/q) ≠ 1) (j : Nat) :
    a^j % n = 1 ↔ L ∣ j := by
  have hL : L < 2^256 := by decide +kernel
  rw [pot_ok _ _ _ _ hL] at ha
  apply ordem (by decide +kernel) primosL (by decide +kernel) ha
  intro q hq
  rw [← pot_ok a n 256 _ (Nat.lt_of_le_of_lt (Nat.div_le_self L q) hL)]
  exact hf q hq

theorem periodo_mais (j : Nat) : mais^j % n = 1 ↔ L ∣ j := by
  apply teste _ (by decide +kernel)
  simp only [fatoresL, fatoresK, List.forall_mem_cons]
  decide +kernel

theorem periodo_menos (j : Nat) : menos^j % n = 1 ↔ L ∣ j := by
  apply teste _ (by decide +kernel)
  simp only [fatoresL, fatoresK, List.forall_mem_cons]
  decide +kernel

theorem projecoes {a : Nat} (h : ∀ j, a^j % n = 1 ↔ L ∣ j) (j : Nat) :
    (a^(2*j) % n = 1 ↔ 48*R ∣ j) ∧ (a^(6*j) % n = 1 ↔ 16*R ∣ j) := by
  constructor
  · rw [h, show L = 2*(48*R) by decide +kernel]
    exact Nat.mul_dvd_mul_iff_left (by decide : 0 < 2)
  · rw [h, show L = 6*(16*R) by decide +kernel]
    exact Nat.mul_dvd_mul_iff_left (by decide : 0 < 6)

/-- Em coordenadas de Eisenstein, se U=A+B=3w+2, a soma de normas
    toma só dois resíduos módulo nove. -/
theorem soma_nove {u b w s : Int} (hu : u = 3*w+2)
    (hs : s = 2*u^2 - 2*u + 1 - 3*(2*u-1)*b + 6*b^2) :
    (s%9 = 5 ↔ b%3 = 0) ∧ (s%9 = 2 ↔ b%3 ≠ 0) := by
  have hm : s%9 = (5+6*(b%3)^2)%9 := by
    have id : s = (5+6*(b%3)^2) +
        9*(2*w^2 + 2*w - (2*w+1)*b + 4*(b%3)*(b/3) + 6*(b/3)^2) := by
      have hb := Int.emod_add_mul_ediv b 3
      rw [hs,hu]
      grind
    rw [id, Int.add_mul_emod_self_left]
  have c : b%3 = 0 ∨ b%3 = 1 ∨ b%3 = 2 := by omega
  rcases c with h | h | h <;> rw [h] at hm <;> norm_cast at hm <;> omega

/-- Contrasta a rotação da classe c=7 com a potência de 2.
    A interpretação de A+Bφ=π é a etapa geométrica. -/
theorem orientacao :
    (p+n)%9 = 5 ∧ B%3 = 0 ∧ Nat.Coprime B n ∧
    (A + B*(2^R % n)) % n = 1 ∧ 2^((n-1)/3) % n = 2^R % n := by
  rw [← pot_ok 2 n 256 R (by decide +kernel),
      ← pot_ok 2 n 256 ((n-1)/3) (by decide +kernel)]
  decide +kernel

end BitcoinPeriodo.Duplo
