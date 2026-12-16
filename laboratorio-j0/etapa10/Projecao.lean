import Std

/-! Momentos da terceira coluna. X corresponde a Y₁+L₃, L a L₃ e
    N a N₃. Os resultados valem também em anéis de séries truncadas. -/
namespace Projecao
open Lean.Grind

variable {K : Type} [CommRing K]

def phi (w p m : K) : K := m + w*(p-m)
def R (L N y : K) : K := N-L*y-y^2
def H₁ (X y : K) : K := X+y
def H₂ (X L N y : K) : K := (X+y)^2 + R L N y
def H₃ (X L N y : K) : K := (X+y)^3 + R L N y*(3*X+y-L)

theorem recorrencia (X L N z : K) (hz : z^2+L*z=N) :
    (X+z)^2 = (2*X-L)*(X+z) + (N+L*X-X^2) := by
  rw [← hz]
  grind

theorem proximo (X L N z : K) (hz : z^2+L*z=N) :
    (X+z)^3 = (2*X-L)*(X+z)^2 + (N+L*X-X^2)*(X+z) := by
  calc
    _ = (X+z)^2*(X+z) := by grind
    _ = ((2*X-L)*(X+z) + (N+L*X-X^2))*(X+z) := by rw [recorrencia X L N z hz]
    _ = _ := by grind

theorem linear (w a b p m q n : K) :
    phi w (a*p+b*q) (a*m+b*n) = a*phi w p m + b*phi w q n := by
  unfold phi
  grind

section Momentos
variable {w p m y L N : K}

theorem primeiro (X : K) (hy : phi w p m = y) :
    phi w (X+p) (X+m) = H₁ X y := by
  rw [← hy]
  unfold phi H₁
  grind

theorem segundo (X : K) (hy : phi w p m = y)
    (hp : p^2+L*p=N) (hm : m^2+L*m=N) :
    phi w ((X+p)^2) ((X+m)^2) = H₂ X L N y := by
  rw [recorrencia X L N p hp, recorrencia X L N m hm]
  rw [← hy]
  unfold phi H₂ R
  grind

theorem terceiro (X : K) (hy : phi w p m = y)
    (hp : p^2+L*p=N) (hm : m^2+L*m=N) :
    phi w ((X+p)^3) ((X+m)^3) = H₃ X L N y := by
  rw [proximo X L N p hp, proximo X L N m hm, linear,
      segundo X hy hp hm, primeiro X hy]
  unfold H₁ H₂ H₃ R
  grind

theorem terceiro_curto (X L N y : K) :
    H₃ X L N y = H₂ X L N y * H₁ X y + R L N y*(2*X-L) := by
  unfold H₁ H₂ H₃ R
  grind


/-- Redução em Y₁. Os coeficientes C e D não dependem da escolha do ramo. -/
def baseC (L N y n : K) := (L+y)^2 + R L N y + n
def baseD (L y l : K) := 2*(L+y)-l

theorem segundo_curto (z l n L N y : K) (hz : z^2+l*z=n) :
    H₂ (z+L) L N y = baseC L N y n + baseD L y l*z := by
  rw [← hz]
  unfold H₂ baseC baseD
  grind

theorem terceiro_afim (z l n L N y : K) (hz : z^2+l*z=n) :
    let J := L+y
    let C := baseC L N y n
    let D := baseD L y l
    H₃ (z+L) L N y =
      (C*J + D*n + R L N y*L) + (C + D*(J-l) + 2*R L N y)*z := by
  dsimp only
  rw [terceiro_curto, segundo_curto z l n L N y hz]
  unfold H₁
  rw [← hz]
  grind

/-- Na família Lᵢ=a₁xᵢ, F=3x₁² e z=Y₁, v=Y₂, a pré-computação
    de U permite obter (Y₂-Y₁)Y₁ usando apenas fatores curtos. -/
def duplo (z v l L n δ F U : K) :=
  U - 4*n + (2*l-L)*z - l*v - l*L - δ*F

theorem duplo_exato (z v l L n δ F U a : K) (hz : z^2+l*z=n)
    (hL : L=l+δ*a) (hu : U=(2*z+l)*(z+v+L)+δ*(F-a*z)) :
    duplo z v l L n δ F U = 2*(v-z)*z := by
  unfold duplo
  rw [hu, hL, ← hz]
  grind

theorem produto_afim (z v l L n δ F U a C D i : K) (hz : z^2+l*z=n)
    (hL : L=l+δ*a) (hu : U=(2*z+l)*(z+v+L)+δ*(F-a*z)) (hi : 2*i=1) :
    (v-z)*(C+D*z) = C*(v-z) + (i*D)*duplo z v l L n δ F U := by
  rw [duplo_exato z v l L n δ F U a hz hL hu]
  grind

/-- B = δ M₃ + d, onde d = η (Y₂ - Y₁).
    As três potências de M₃ bastam para os dois valores de t do painel. -/
theorem com_B (w U δ d p m : K) (s t : Nat) :
    phi w (U^s * p^t * (δ*p+d)) (U^s * m^t * (δ*m+d)) =
      U^s * (δ * phi w (p^(t+1)) (m^(t+1)) + d * phi w (p^t) (m^t)) := by
  rw [Semiring.pow_succ, Semiring.pow_succ]
  unfold phi
  grind

theorem fator (w U p m : K) (s : Nat) :
    phi w (U^s*p) (U^s*m) = U^s*phi w p m := by
  unfold phi
  grind

theorem primeira_com_B (X U δ d : K) (s : Nat) (hy : phi w p m = y)
    (hp : p^2+L*p=N) (hm : m^2+L*m=N) :
    phi w (U^s*(X+p)^1*(δ*(X+p)+d)) (U^s*(X+m)^1*(δ*(X+m)+d)) =
      U^s*(δ*H₂ X L N y + d*H₁ X y) := by
  rw [com_B, Semiring.pow_one, Semiring.pow_one, segundo X hy hp hm, primeiro X hy]

theorem segunda_com_B (X U δ d : K) (s : Nat) (hy : phi w p m = y)
    (hp : p^2+L*p=N) (hm : m^2+L*m=N) :
    phi w (U^s*(X+p)^2*(δ*(X+p)+d)) (U^s*(X+m)^2*(δ*(X+m)+d)) =
      U^s*(δ*H₃ X L N y + d*H₂ X L N y) := by
  rw [com_B, terceiro X hy hp hm, segundo X hy hp hm]

theorem substituicao (X L N y : K) :
    H₂ X L N y = (X+y)^2 ↔ R L N y = 0 := by
  unfold H₂
  constructor <;> intro h <;> grind

end Momentos
end Projecao

#print axioms Projecao.recorrencia
#print axioms Projecao.proximo
#print axioms Projecao.linear
#print axioms Projecao.primeiro
#print axioms Projecao.segundo
#print axioms Projecao.terceiro
#print axioms Projecao.terceiro_curto
#print axioms Projecao.segundo_curto
#print axioms Projecao.terceiro_afim
#print axioms Projecao.duplo_exato
#print axioms Projecao.produto_afim
#print axioms Projecao.com_B
#print axioms Projecao.fator
#print axioms Projecao.primeira_com_B
#print axioms Projecao.segunda_com_B
#print axioms Projecao.substituicao
