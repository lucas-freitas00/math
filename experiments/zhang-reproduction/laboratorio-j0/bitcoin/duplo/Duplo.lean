import Periodo

/-!
Aritmética dos ciclos da duplicação no grupo racional da secp256k1.
As congruências abaixo se referem somente aos parâmetros públicos da curva.
Os coeficientes 2 e 6 nos expoentes testam os retornos nas projeções x e x³.
-/

namespace BitcoinPeriodo.Duplo

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

def R : Nat := (n-1)/192
def M : Nat := (n-1)/64

theorem parametros : n-1 = 192*R ∧ 0 < R ∧ R%2 = 1 ∧ Nat.Coprime R 3 ∧
    k = 32*R ∧ M = 3*R ∧ Nat.Coprime M 2 := by decide +kernel

-- Os cinco primeiros fatores de k são 2. Para M trocamos esses cinco por 3.
def fatoresM : List Nat := 3 :: fatoresK.drop 5

private theorem tres_primo : Primo 3 := by
  refine ⟨by decide, fun d hd => ?_⟩
  have hle := Nat.le_of_dvd (by decide : 0 < 3) hd
  have casos : d = 0 ∨ d = 1 ∨ d = 2 ∨ d = 3 := by omega
  rcases casos with rfl | rfl | rfl | rfl <;> revert hd <;> decide

theorem primosM : ∀ q ∈ fatoresM, Primo q := by
  intro q hq
  rcases List.mem_cons.mp hq with rfl | h
  · exact tres_primo
  · exact primos q (by simp [List.mem_of_mem_drop h])

theorem decomposicao : produto fatoresM = M := by decide +kernel

theorem retorno : 2^M % n = 1 := by
  rw [← pot_ok 2 n 256 M (by decide +kernel)]
  decide +kernel

theorem residuos : ∀ q ∈ fatoresM, 2^(M/q) % n ≠ 1 := by
  have h : ∀ d ∈ fatoresM, pot 2 n 256 (M/d) ≠ 1 := by
    simp only [fatoresM, fatoresK, List.drop_succ_cons, List.drop_zero, List.forall_mem_cons]
    decide +kernel
  intro q hq
  have hm : M/q < 2^256 := Nat.lt_of_le_of_lt (Nat.div_le_self M q) (by decide +kernel)
  rw [← pot_ok 2 n 256 _ hm]
  exact h q hq

/-- A ordem multiplicativa de 2 módulo n é exatamente M. -/
theorem periodo (j : Nat) : 2^j % n = 1 ↔ M ∣ j :=
  ordem (by decide +kernel) primosM decomposicao retorno residuos j

/-- Esquecer o sinal não diminui o período da duplicação. -/
theorem periodo_x (j : Nat) : 2^(2*j) % n = 1 ↔ M ∣ j := by
  rw [periodo]
  have h : Nat.Coprime M 2 := by decide +kernel
  exact ⟨fun hd => h.dvd_of_dvd_mul_left hd, fun hd =>
    Nat.dvd_trans hd (Nat.dvd_mul_left _ _)⟩

/-- O sinal negativo jamais é atingido por uma potência de 2. -/
theorem sem_negacao (j : Nat) : 2^j % n ≠ n-1 := by
  intro h
  have h2 : 2^(2*j) % n = 1 := by
    rw [Nat.mul_comm 2 j, Nat.pow_mul, Nat.pow_mod, h]
    decide +kernel
  have h1 := (periodo j).mpr ((periodo_x j).mp h2)
  rw [h] at h1
  exact (by decide +kernel : n-1 ≠ 1) h1

/-- Identificar as seis simetrias diminui o período por um fator 3. -/
theorem periodo_x3 (j : Nat) : 2^(6*j) % n = 1 ↔ R ∣ j := by
  rw [show 6*j = 2*(3*j) by omega, periodo_x, show M = 3*R by decide +kernel]
  exact Nat.mul_dvd_mul_iff_left (by decide : 0 < 3)

/-- A potência de expoente R é uma raiz cúbica primitiva módulo n. -/
theorem raiz_cubica : (2^R % n)^3 % n = 1 ∧ 2^R % n ≠ 1 := by
  constructor
  · rw [← Nat.pow_mod, ← Nat.pow_mul, show R*3 = M by decide +kernel]
    exact retorno
  · rw [Ne, periodo]
    decide +kernel

/-- No quociente pelos escalares de ordem divisora de k, o período é 3. -/
theorem periodo_sobre_ciclos (j : Nat) : (2^j)^k % n = 1 ↔ 3 ∣ j := by
  have hj : j*k = R*(32*j) := by
    rw [show k = R*32 by decide +kernel, Nat.mul_left_comm, Nat.mul_comm j 32]
  rw [← Nat.pow_mul, periodo, hj, show M = R*3 by decide +kernel,
      Nat.mul_dvd_mul_iff_left (show 0 < R by decide +kernel)]
  have h : Nat.Coprime 3 32 := by decide
  exact ⟨fun hd => h.dvd_of_dvd_mul_left hd, fun hd =>
    Nat.dvd_trans hd (Nat.dvd_mul_left _ _)⟩

end BitcoinPeriodo.Duplo
