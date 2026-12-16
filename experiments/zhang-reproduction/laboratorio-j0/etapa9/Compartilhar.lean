import Std

/-! Recorrência para divisão linear. A segunda parte formaliza o modelo de
produtos de corpo. Os custos dobrados mantêm as expressões em Nat. -/
namespace Compartilhar
open Lean.Grind

section Linear
variable {K : Type} [CommRing K]

def dividir (u d : K) (b : Nat → K) : Nat → K
  | 0 => b 0 * u
  | i+1 => (b (i+1) - d * dividir u d b i) * u

def multiplicar (a d : K) (v : Nat → K) : Nat → K
  | 0 => a * v 0
  | i+1 => a * v (i+1) + d * v i

theorem recupera {a u : K} (h : a*u = 1) (d : K) (b : Nat → K) (i : Nat) :
    multiplicar a d (dividir u d b) i = b i := by
  cases i <;> simp only [multiplicar, dividir] <;> grind

theorem unica {a u : K} (h : a*u = 1) (d : K) (v : Nat → K) (i : Nat) :
    dividir u d (multiplicar a d v) i = v i := by
  induction i with
  | zero => simp only [multiplicar, dividir]; grind
  | succ i ih => rw [dividir, ih, multiplicar]; grind

theorem prefixo (u d : K) (b c : Nat → K) (n : Nat) (h : ∀ j, j < n → b j = c j)
    (i : Nat) (hi : i < n) : dividir u d b i = dividir u d c i := by
  induction i with
  | zero => simp only [dividir,h 0 hi]
  | succ i ih => rw [dividir, dividir, h (i+1) hi, ih (by omega)]

/-- Com delta invertível, a recorrência e a fórmula fechada dão o mesmo alvo. -/
theorem via_serie {U B W D P : K} (h : D*W = B) (v : D^2*P = U*B^2)
    (i : K) (hi : D*i = 1) : P = U*W^2 := by
  calc
    P = i^2 * (D^2*P) := by grind
    _ = i^2 * (U*B^2) := by rw [v]
    _ = U*W^2 := by rw [← h]; grind
end Linear

def tri (k : Nat) := (k+1)*(k+2)
def base (k b : Nat) := 2*(10*b + 68 + 72*(k+1)) + 14*tri k

theorem crescente (b x y : Nat) (h : x ≤ y) : base x b ≤ base y b := by
  have t : tri x ≤ tri y := Nat.mul_le_mul (by omega) (by omega)
  unfold base
  omega

-- z é o dobro do custo das demais saídas, idêntico nas três rotas locais.
def delta (r h b f z : Nat) :=
  base (max (10*r) f) b + z + (8*h+23)*tri (10*r) + 2*(b+h+3)

def serie (r h b f z : Nat) :=
  base f b + z + (8*h+23)*tri (8*r) + 2*(b+8*(16*r+1))

def fechada (r h b f z : Nat) :=
  base f b + z + (8*h+39)*tri (8*r) + 2*(2+8*(4+3*(16*r+1)))

/-- Margem mínima em produtos quando r=n+1. -/
def margem (n h : Nat) :=
  350 + 769*n + 414*n^2 + h*(169+312*n+144*n^2)

theorem diferenca (n h b f z : Nat) :
    delta (n+1) h b f z + base f b =
    serie (n+1) h b f z + base (max (10*(n+1)) f) b + 2*margem n h := by
  unfold delta serie tri margem
  grind

theorem vantagem (n h b f z : Nat) :
    serie (n+1) h b f z + 2*margem n h ≤ delta (n+1) h b f z := by
  have eq := diferenca n h b f z
  have hle := crescente b f (max (10*(n+1)) f) (Nat.le_max_right _ _)
  omega

theorem saturacao (n h b f z : Nat) (hf : 10*(n+1) ≤ f) :
    serie (n+1) h b f z + 2*margem n h = delta (n+1) h b f z := by
  have eq := diferenca n h b f z
  rw [Nat.max_eq_right hf] at eq
  omega

theorem outra_rota (r h b f z : Nat) :
    fechada r h b f z + 2*b = serie r h b f z + 2*(512*r^2+448*r+66) := by
  unfold fechada serie tri
  grind

theorem menor (n h b f z : Nat) (hb : b ≤ 47) :
    serie (n+1) h b f z < delta (n+1) h b f z ∧
    serie (n+1) h b f z < fechada (n+1) h b f z := by
  have p := vantagem n h b f z
  have q := outra_rota (n+1) h b f z
  unfold margem at p
  omega

theorem painel32 : margem 31 5 = 1163168 := by decide
end Compartilhar

#print axioms Compartilhar.recupera
#print axioms Compartilhar.unica
#print axioms Compartilhar.prefixo
#print axioms Compartilhar.via_serie
#print axioms Compartilhar.crescente
#print axioms Compartilhar.diferenca
#print axioms Compartilhar.vantagem
#print axioms Compartilhar.saturacao
#print axioms Compartilhar.outra_rota
#print axioms Compartilhar.menor
#print axioms Compartilhar.painel32
