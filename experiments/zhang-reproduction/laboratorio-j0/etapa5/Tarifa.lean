import Std

/-!
Cota aritmética independente da execução. Os parâmetros livres resumem
parcelas naturais da expressão em PaperSphereCallsTariff.lean, linhas
29–31 e 65–68, no commit 15dee4f8da57ed3423ce4d9f9afda4ed85c869c8.
Em PaperSphereCallsWork.lean, linha 14, o argumento de load é e + 1.
Este arquivo não importa o projeto externo nem afirma que algum ramo
seja alcançado.
-/
namespace Tarifa

def carga (e antes depois : Nat) : Nat :=
  antes + 2 ^ ((e + 1) + 32) + depois

def preco (u giro nivel : Nat) : Nat :=
  65536 * (u + 2)^12 + 256 * (u + 2)^3 +
    (u + 1) * (u + 1) * (giro + 2 * nivel + 256)

theorem pisoPorFrequencia (e antes depois giro nivel : Nat) :
    2 ^ (412 + 12 * e) < preco (carga e antes depois) giro nivel := by
  let u := carga e antes depois
  have hu : 2 ^ (e + 33) < u + 2 := by
    unfold u carga
    rw [show e + 1 + 32 = e + 33 by omega]
    omega
  have he : 412 + 12 * e = 16 + (e + 33) * 12 := by omega
  calc
    2 ^ (412 + 12 * e) = 65536 * (2 ^ (e + 33)) ^ 12 := by
      rw [he, Nat.pow_add, Nat.pow_mul]
    _ < 65536 * (u + 2)^12 := Nat.mul_lt_mul_of_pos_left
      (Nat.pow_lt_pow_left hu (by decide)) (by decide)
    _ ≤ preco u giro nivel :=
      Nat.le_trans (Nat.le_add_right _ _) (Nat.le_add_right _ _)

set_option exponentiation.threshold 512 in
theorem pisoQuandoAtiva (e antes depois giro nivel frequencias : Nat)
    (h : 0 < frequencias) :
    2 ^ 412 < frequencias * preco (carga e antes depois) giro nivel := by
  have h0 : 2 ^ 412 ≤ 2 ^ (412 + 12 * e) :=
    Nat.pow_le_pow_right (by decide) (Nat.le_add_right _ _)
  exact Nat.lt_of_lt_of_le
    (Nat.lt_of_le_of_lt h0 (pisoPorFrequencia e antes depois giro nivel))
    (Nat.le_mul_of_pos_left _ h)

-- A cota não se estende a uma multiplicidade nula.
theorem semFrequencias (u giro nivel : Nat) :
    0 * preco u giro nivel = 0 := Nat.zero_mul _

#print axioms pisoPorFrequencia
#print axioms pisoQuandoAtiva
#print axioms semFrequencias
end Tarifa
