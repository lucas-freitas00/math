import Std

/-! Cotas de contagem para as fórmulas publicadas. Os tamanhos de
    matrizes não são cotas inferiores para representações comprimidas. -/
namespace Custos15
open Lean.Grind

def delta : Nat := 24*4^4
def jMax : Nat := 4*(delta+49+4+5)
def limite : Nat := 24*jMax^4

def escolhas (m : Nat) : Nat → Nat
  | 0 => 1
  | k+1 => escolhas m k * (m^8 - m^k)

theorem parametros : delta = 6144 ∧ jMax = 24808 ∧ limite = 9090300805683707904 := by
  decide

-- Em GL(8) cada fator é ao menos m^8-m^7. Para qualquer m acima do
-- limite, este é no mínimo limite*(limite+1)^7.
theorem produto (m : Nat) (hm : limite < m) (k : Nat) (hk : k ≤ 8) :
    (limite*(limite+1)^7)^k ≤ escolhas m k := by
  induction k with
  | zero => simp [escolhas]
  | succ i ih =>
    rw [escolhas, Nat.pow_succ]
    apply Nat.mul_le_mul (ih (by omega))
    have b := Nat.pow_le_pow_right (show 0 < m by omega) (show i ≤ 7 by omega)
    have a := Nat.mul_le_mul (show limite ≤ m-1 by omega)
      (Nat.pow_le_pow_left (show limite+1 ≤ m by omega) 7)
    rw [Nat.sub_mul, Nat.one_mul, Nat.mul_comm m, ← Nat.pow_succ] at a
    change limite * (limite+1)^7 ≤ m^8 - m^7 at a
    exact Nat.le_trans a (Nat.sub_le_sub_left b _)

set_option exponentiation.threshold 4096 in
set_option maxRecDepth 8192 in
theorem piso (m : Nat) (hm : limite < m) : 2^4030 < escolhas m 8 := by
  apply Nat.lt_of_lt_of_le _ (produto m hm 8 (by decide))
  decide

-- O determinante de 50 I + 11ᵀ é 50^2 * 53.
def det : Nat := 51^3 + 2 - 3*51
def ordem : Nat := 4^12*det^4
theorem menores :
    8^8 = (16777216 : Nat) ∧ det = 50^2*53 ∧ ordem = 5171105628160000000000000000 ∧
    2^184 < ordem*ordem ∧ ordem*ordem < 2^185 := by decide

-- O quadrado da parcela Y² n^(d/2) evita raízes e ponto flutuante.
-- Só se aplica na parametrização da v1 com n = 259 e d = 11.
theorem parcela :
    2^216 < (65537^2 : Nat)^4 * 259^11 ∧ (65537^2 : Nat)^4 * 259^11 < 2^218 := by decide

-- Apenas um nível de chamadas internas, com uma execução suspensa.
theorem agenda (d t : Nat) (td : d^2 ≤ t) :
    t + d*(t+d^2) ≤ (1+2*d)*t ∧ d+d+d = 3*d := by
  have hd := Nat.mul_le_mul_left d td
  rw [Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
  omega

-- Perfil do apêndice J após multiplicar por 2c, com c positivo.
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
  [Std.IsLinearOrder R] [OrderedRing R]

theorem minimo (c y : R) (hc : 0 < c) (hy : 2*c*y = 4+c^2) :
    2 ≤ y ∧ (y = 2 ↔ c = 2) := by
  have hs := OrderedRing.sq_nonneg (a:=c-2)
  constructor
  · apply Classical.byContradiction
    intro h
    have := OrderedRing.mul_pos hc (show 0 < 2-y by grind)
    grind
  · constructor
    · intro h
      subst y
      apply Classical.byContradiction
      intro ne
      have := OrderedRing.sq_pos (show c-2 ≠ 0 by grind)
      grind
    · intro h
      subst c
      grind
end Custos15

#print axioms Custos15.parametros
#print axioms Custos15.produto
#print axioms Custos15.piso
#print axioms Custos15.menores
#print axioms Custos15.parcela
#print axioms Custos15.agenda
#print axioms Custos15.minimo
