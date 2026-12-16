import Std

/-! Identidades finitas para a projeção. As somas não usam hipóteses de corpo. -/
namespace Adjunta
open Lean.Grind
variable {R : Type} [CommRing R]

def soma (n : Nat) (f : Nat → R) : R :=
  match n with
  | 0 => 0
  | m+1 => soma m f + f m

theorem distribuir (m : Nat) (f g : Nat → R) :
    soma m (fun i => f i + g i) = soma m f + soma m g := by
  induction m with
  | zero => simp only [soma]; grind
  | succ m ih => simp only [soma, ih]; grind

theorem escalar (n : Nat) (a : R) (f : Nat → R) :
    a * soma n f = soma n (fun i => a * f i) := by
  induction n with
  | zero => simp only [soma]; grind
  | succ n ih => simp only [soma]; rw [← ih]; grind

theorem trocar (m n : Nat) (f : Nat → Nat → R) :
    soma m (fun j => soma n (fun i => f j i)) =
    soma n (fun i => soma m (fun j => f j i)) := by
  induction n with
  | zero =>
    simp only [soma]
    induction m with
    | zero => rfl
    | succ m ih => rw [soma, ih]; grind
  | succ n ih =>
    simp only [soma]
    rw [distribuir, ih]

/-- Após verificar a base de interpolação, qualquer funcional linear dado por
    seus momentos pode ser aplicado antes de acumular as amostras. -/
theorem adjunta (m n : Nat) (mu y : Nat → R) (L : Nat → Nat → R) :
    soma m (fun j => mu j * soma n (fun i => L i j * y i)) =
    soma n (fun i => y i * soma m (fun j => mu j * L i j)) := by
  simp only [escalar]
  rw [trocar m n (fun j i => mu j * (L i j * y i))]
  apply congrArg (soma n)
  funext i
  apply congrArg (soma m)
  funext j
  grind

/-- Para o termo constante, só o primeiro momento contribui. -/
theorem origem (m : Nat) (c : R) (f : Nat → R) :
    soma (m+1) (fun j => (if j = 0 then c else 0) * f j) = c * f 0 := by
  induction m with
  | zero => simp only [soma, if_true]; grind
  | succ m ih => rw [soma, ih, if_neg (Nat.succ_ne_zero m)]; grind

/-- Divisão de uma série truncada por t-x, em ordem crescente. -/
def dividir (u : R) (P : Nat → R) : Nat → R
  | 0 => -P 0 * u
  | k+1 => (dividir u P k - P (k+1)) * u

def produto (x : R) (v : Nat → R) : Nat → R
  | 0 => -x * v 0
  | k+1 => v k - x * v (k+1)

theorem recupera (x u : R) (hu : x*u = 1) (P : Nat → R) (k : Nat) :
    produto x (dividir u P) k = P k := by
  cases k <;> simp only [produto, dividir] <;> grind

theorem unica (x u : R) (hu : x*u = 1) (v : Nat → R) (k : Nat) :
    dividir u (produto x v) k = v k := by
  induction k with
  | zero => simp only [produto, dividir]; grind
  | succ k ih => rw [dividir, ih, produto]; grind

/-! Polinômios por coeficientes crescentes. A derivada é a de Horner em 1. -/
def valor : List R → R
  | [] => 0
  | x::xs => x + valor xs

def derivada : List R → R
  | [] => 0
  | _::xs => valor xs + derivada xs

/-- Coeficientes de c + (S-1)E. -/
def diferenca (c : R) : List R → List R
  | [] => [c]
  | x::xs => (c-x) :: diferenca x xs

theorem valor_diferenca (c : R) (xs : List R) : valor (diferenca c xs) = c := by
  induction xs generalizing c with
  | nil => simp only [diferenca, valor]; grind
  | cons x xs ih => rw [diferenca, valor, ih]; grind

theorem derivada_diferenca (c : R) (xs : List R) :
    derivada (diferenca c xs) = valor xs := by
  induction xs generalizing c with
  | nil => simp only [diferenca, derivada, valor]; grind
  | cons x xs ih => rw [diferenca, derivada, valor_diferenca, ih, valor]

theorem mascara_tripla (xs : List R) :
    let ys := (0:R) :: diferenca 0 (diferenca 0 xs)
    valor ys = 0 ∧ derivada ys = 0 ∧ ys.head? = some 0 := by
  simp only [valor, derivada, valor_diferenca, derivada_diferenca, List.head?_cons]
  grind

theorem testemunha : (0 : Int) :: diferenca 0 (diferenca 0 [1]) = [0,1,-2,1] := by
  decide

/-- Se R(1) é não nulo, uma ordem inicial h+1 não excede o limite de grau. -/
theorem limite (h d : Nat) (r : Nat → R)
    (naoNulo : soma (12*d+1) r ≠ 0) (inicio : ∀ i, i ≤ h → r i = 0) :
    h + 1 ≤ 12*d := by
  have aux (k : Nat) (hk : k ≤ h+1) : soma k r = 0 := by
    induction k with
    | zero => rfl
    | succ k ih => rw [soma, ih (by omega), inicio k (by omega)]; grind
  by_cases H : 12*d ≤ h
  · exact False.elim (naoNulo (aux _ (by omega)))
  · omega

/-! Custos adicionais após a preparação, para N=2K+3. -/
def tabela (k m : Nat) := (2*k+4)*(k+1)*m
def escalarCusto (k m : Nat) := (2*k+3)*(k+1+m)

theorem uma_saida (k : Nat) : escalarCusto k 1 = tabela k 1 + k + 2 := by
  unfold escalarCusto tabela
  grind

theorem varias_saidas (k m : Nat) :
    escalarCusto (k+1) (m+2) + 4 + 2*k^2 + 7*k + m*(2*k^2+8*k+7) =
    tabela (k+1) (m+2) := by
  unfold escalarCusto tabela
  grind

end Adjunta
#print axioms Adjunta.adjunta
#print axioms Adjunta.origem
#print axioms Adjunta.recupera
#print axioms Adjunta.unica
#print axioms Adjunta.valor_diferenca
#print axioms Adjunta.derivada_diferenca
#print axioms Adjunta.mascara_tripla
#print axioms Adjunta.testemunha
#print axioms Adjunta.limite
#print axioms Adjunta.uma_saida
#print axioms Adjunta.varias_saidas
