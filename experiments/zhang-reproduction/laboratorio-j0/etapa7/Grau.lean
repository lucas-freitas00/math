import Std

/-!
Parte aritmética da estimativa B_* − h₀ em divisores.md.

Cada linha representa um índice v e limites coordenada a coordenada M.
Os limites para a soma dos expoentes mínimos, para o fator comum e
para o grau após a projeção são hipóteses de `grau`. A passagem dos
divisores da curva a essas hipóteses é externa.
-/
namespace Grau

structure Coluna where
  v : Int
  M : Int
  inferior : -M ≤ v
  superior : v ≤ M

def termo (x y : Coluna) : Int := x.v*y.v
def positivo (x y : Coluna) : Int := max (termo x y) 0
def caixa (x y : Coluna) : Int := x.M*y.M

private theorem soma (x : Coluna) : 0 ≤ x.M+x.v := by
  have := x.inferior
  omega

private theorem dif (x : Coluna) : 0 ≤ x.M-x.v := by
  have := x.superior
  omega

theorem quadrado (x : Coluna) : x.v^2 ≤ x.M^2 := by
  have h := Int.mul_nonneg (soma x) (dif x)
  rw [show (x.M+x.v)*(x.M-x.v) = x.M^2-x.v^2 from by grind] at h
  omega

theorem par (x y : Coluna) :
    -termo x y + positivo x y + caixa x y ≤ 2*(x.M*y.M) := by
  have h₁ := Int.mul_nonneg (soma x) (soma y)
  have h₂ := Int.mul_nonneg (dif x) (dif y)
  have h₃ := Int.mul_nonneg (show 0 ≤ x.M by have := x.inferior; have := x.superior; omega)
    (show 0 ≤ y.M by have := y.inferior; have := y.superior; omega)
  have he : (x.M+x.v)*(y.M+y.v) + (x.M-x.v)*(y.M-y.v) =
      2*(x.M*y.M+x.v*y.v) := by grind
  unfold positivo termo caixa
  omega

def somar (f : Coluna → Int) : List Coluna → Int
  | [] => 0
  | x::xs => f x + somar f xs

def pares (f : Coluna → Coluna → Int) : List Coluna → Int
  | [] => 0
  | x::xs => somar (f x) xs + pares f xs

def H (xs : List Coluna) := somar Coluna.M xs
def D (xs : List Coluna) := somar (fun x => x.v^2) xs - pares termo xs
def R (xs : List Coluna) := pares positivo xs
def C (xs : List Coluna) := pares caixa xs

theorem linha (x : Coluna) (xs : List Coluna) :
    -somar (termo x) xs + somar (positivo x) xs + somar (caixa x) xs ≤ 2*(x.M*H xs) := by
  induction xs with
  | nil => simp [somar, H]
  | cons y ys ih =>
    have := par x y
    have he : H (y::ys) = y.M + H ys := rfl
    rw [he, Int.mul_add]
    simp only [somar]
    omega

theorem vetor (xs : List Coluna) : D xs + R xs + C xs ≤ (H xs)^2 := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    have hp := linha x xs
    have hq := quadrado x
    have he : (H (x::xs))^2 = x.M^2 + 2*(x.M*H xs) + (H xs)^2 := by
      rw [show H (x::xs) = x.M + H xs from rfl]
      grind
    rw [he]
    simp only [D, R, C, pares, somar] at ih ⊢
    omega

structure Fator where
  q : Int
  sinal : 0 ≤ q
  xs : List Coluna

def total (f : List Coluna → Int) : List Fator → Int
  | [] => 0
  | a::as => a.q * f a.xs + total f as

def orcamento (fs : List Fator) := total (fun xs => (H xs)^2) fs

theorem soma_ponderada (fs : List Fator) :
    total D fs + total R fs + total C fs ≤ orcamento fs := by
  induction fs with
  | nil => decide
  | cons a fs ih =>
    have h := Int.mul_le_mul_of_nonneg_left (vetor a.xs) a.sinal
    rw [Int.mul_add, Int.mul_add] at h
    simp only [orcamento, total] at ih ⊢
    omega

/-- g é o grau alegado, h₀ o número de fatores W, r e d os totais
dos expoentes mínimos e comuns, respectivamente. -/
theorem grau (fs : List Fator) {g h₀ r d : Int} (hr : r ≤ total R fs)
    (hd : d ≤ total C fs) (hg : g ≤ total D fs - h₀ + r + d) :
    g ≤ orcamento fs - h₀ := by
  have := soma_ponderada fs
  omega

end Grau

#print axioms Grau.quadrado
#print axioms Grau.par
#print axioms Grau.linha
#print axioms Grau.vetor
#print axioms Grau.soma_ponderada
#print axioms Grau.grau

namespace Grau

/-!
Refinamento de revisao.md. A parte geométrica fornece hg, a saber
4g ≤ ∑ q(4Q−z²) − 3h₀ + 4d. Os lemas seguintes partem das coordenadas
dos vetores para provar a desigualdade restante, inclusive para listas vazias.
-/
def z (xs : List Coluna) := somar Coluna.v xs
def Q (xs : List Coluna) := somar (fun x => x.v^2) xs
def A4 (xs : List Coluna) := 4 * Q xs - (z xs)^2

private theorem faixa (xs : List Coluna) : -H xs ≤ z xs ∧ z xs ≤ H xs := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    have hv := x.inferior
    have hw := x.superior
    rw [show z (x::xs) = x.v + z xs from rfl,
        show H (x::xs) = x.M + H xs from rfl]
    omega

private theorem cruzado (x : Coluna) (xs : List Coluna) :
    0 ≤ x.M * H xs + x.v * z xs := by
  have hz := faixa xs
  have ha := Int.mul_nonneg (soma x) (show 0 ≤ H xs + z xs by omega)
  have hb := Int.mul_nonneg (dif x) (show 0 ≤ H xs - z xs by omega)
  have he : (x.M+x.v)*(H xs+z xs)+(x.M-x.v)*(H xs-z xs) =
      2*(x.M*H xs+x.v*z xs) := by grind
  omega

private theorem caixa_linha (x : Coluna) (xs : List Coluna) :
    somar (caixa x) xs = x.M * H xs := by
  induction xs with
  | nil => simp [somar, H]
  | cons y ys ih =>
    rw [show H (y::ys) = y.M + H ys from rfl, Int.mul_add, somar, ih]
    rfl

theorem vetor_refinado (xs : List Coluna) :
    A4 xs + 4 * C xs ≤ 3 * (H xs)^2 := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    have ha := quadrado x
    have hb := cruzado x xs
    have hc : C (x::xs) = x.M * H xs + C xs := by
      unfold C
      rw [pares, caixa_linha]
    have hh : H (x::xs)^2 = x.M^2 + 2*(x.M*H xs) + H xs^2 := by
      rw [show H (x::xs) = x.M + H xs from rfl]
      grind
    have hz : z (x::xs)^2 = x.v^2 + 2*(x.v*z xs) + z xs^2 := by
      rw [show z (x::xs) = x.v + z xs from rfl]
      grind
    unfold A4 at ih ⊢
    rw [show Q (x::xs) = x.v^2 + Q xs from rfl, hz, hc, hh]
    omega

theorem soma_refinada (fs : List Fator) :
    total A4 fs + 4 * total C fs ≤ 3 * orcamento fs := by
  induction fs with
  | nil => decide
  | cons a fs ih =>
    have ha := Int.mul_le_mul_of_nonneg_left (vetor_refinado a.xs) a.sinal
    rw [Int.mul_add, show a.q*(4*C a.xs) = 4*(a.q*C a.xs) by grind,
        show a.q*(3*(H a.xs)^2) = 3*(a.q*(H a.xs)^2) by grind] at ha
    simp only [orcamento, total] at ih ⊢
    omega

theorem grau_refinado (fs : List Fator) {g h₀ d : Int} (hd : d ≤ total C fs)
    (hg : 4*g ≤ total A4 fs - 3*h₀ + 4*d) :
    g ≤ (3*(orcamento fs-h₀))/4 := by
  have := soma_refinada fs
  omega

end Grau

#print axioms Grau.vetor_refinado
#print axioms Grau.soma_refinada
#print axioms Grau.grau_refinado
