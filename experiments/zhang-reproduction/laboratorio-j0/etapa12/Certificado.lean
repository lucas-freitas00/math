import Std

/-! Erro da projeção separada. x e y representam as duas ordenadas finais.
    u e v são os segundos momentos após redução quadrática. -/
namespace Certificado
open Lean.Grind

variable {R : Type} [CommRing R]

def afim (c a b x y : R) := c + a*x + b*y + 2*x*y
def junto (c a b x y u v r s z : R) :=
  z*afim c a b x y + r*(c*x+a*u+b*x*y+2*u*y) + s*(c*y+a*x*y+b*v+2*x*v)

theorem residuo (c a b x y u v r s z : R) :
    afim c a b x y * (z+r*x+s*y) - junto c a b x y u v r s z =
      -r*(a+2*y)*(u-x^2) - s*(b+2*x)*(v-y^2) := by
  unfold junto afim
  grind

theorem destino (c a b x y r s z : R) :
    afim c a b x y * (z+r*x+s*y) = junto c a b x y (x^2) (y^2) r s z := by
  have h := residuo c a b x y (x^2) (y^2) r s z
  grind

def Q (a b c d e f g x : R) := a + b*x + c*x^2 + d*x^3 + e*x^4 + f*x^5 + g*x^6
def D1 (b c d e f g : R) := b + 2*c + 3*d + 4*e + 5*f + 6*g

/-- Se 1440 é invertível, seis avaliações mais a derivada em 1
    distinguem todos os polinômios de grau até seis. -/
theorem sete (a b c d e f g v : R) (hv : 1440*v = 1)
    (h0 : Q a b c d e f g 0 = 0)
    (h1 : Q a b c d e f g 1 = 0)
    (h2 : Q a b c d e f g 2 = 0)
    (h3 : Q a b c d e f g 3 = 0)
    (h4 : Q a b c d e f g 4 = 0)
    (h5 : Q a b c d e f g 5 = 0)
    (h6 : D1 b c d e f g = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 0 ∧ f = 0 ∧ g = 0 := by
  have cancelar (z : R) (hz : 1440*z = 0) : z = 0 := by
    calc
      z = v*(1440*z) := by grind
      _ = 0 := by rw [hz]; grind
  refine ⟨?_, cancelar b ?_, cancelar c ?_, cancelar d ?_, cancelar e ?_, cancelar f ?_, cancelar g ?_⟩
  · unfold Q at h0
    grind
  · calc
      1440*b =
        -4728*Q a b c d e f g 0
        - 600*Q a b c d e f g 1
        + 7200*Q a b c d e f g 2
        - 2400*Q a b c d e f g 3
        + 600*Q a b c d e f g 4
        - 72*Q a b c d e f g 5
        - 7200*D1 b c d e f g := by unfold Q D1; grind
      _ = 0 := by rw [h0,h1,h2,h3,h4,h5,h6]; grind
  · calc
      1440*c =
        5988*Q a b c d e f g 0
        + 8570*Q a b c d e f g 1
        - 20040*Q a b c d e f g 2
        + 7080*Q a b c d e f g 3
        - 1820*Q a b c d e f g 4
        + 222*Q a b c d e f g 5
        + 16440*D1 b c d e f g := by unfold Q D1; grind
      _ = 0 := by rw [h0,h1,h2,h3,h4,h5,h6]; grind
  · calc
      1440*d =
        -3720*Q a b c d e f g 0
        - 10365*Q a b c d e f g 1
        + 19920*Q a b c d e f g 2
        - 7620*Q a b c d e f g 3
        + 2040*Q a b c d e f g 4
        - 255*Q a b c d e f g 5
        - 13500*D1 b c d e f g := by unfold Q D1; grind
      _ = 0 := by rw [h0,h1,h2,h3,h4,h5,h6]; grind
  · calc
      1440*e =
        1200*Q a b c d e f g 0
        + 4685*Q a b c d e f g 1
        - 8640*Q a b c d e f g 2
        + 3660*Q a b c d e f g 3
        - 1040*Q a b c d e f g 4
        + 135*Q a b c d e f g 5
        + 5100*D1 b c d e f g := by unfold Q D1; grind
      _ = 0 := by rw [h0,h1,h2,h3,h4,h5,h6]; grind
  · calc
      1440*f =
        -192*Q a b c d e f g 0
        - 915*Q a b c d e f g 1
        + 1680*Q a b c d e f g 2
        - 780*Q a b c d e f g 3
        + 240*Q a b c d e f g 4
        - 33*Q a b c d e f g 5
        - 900*D1 b c d e f g := by unfold Q D1; grind
      _ = 0 := by rw [h0,h1,h2,h3,h4,h5,h6]; grind
  · calc
      1440*g =
        12*Q a b c d e f g 0
        + 65*Q a b c d e f g 1
        - 120*Q a b c d e f g 2
        + 60*Q a b c d e f g 3
        - 20*Q a b c d e f g 4
        + 3*Q a b c d e f g 5
        + 60*D1 b c d e f g := by unfold Q D1; grind
      _ = 0 := by rw [h0,h1,h2,h3,h4,h5,h6]; grind

/-- S(S-1)^2(S-2)(S-3)(S-4) ilustra por que parar em 4 é insuficiente. -/
theorem seis_nao_bastam :
    let p := Q (0:Int) (-24) 74 (-85) 45 (-11) 1
    p 0 = 0 ∧ p 1 = 0 ∧ p 2 = 0 ∧ p 3 = 0 ∧ p 4 = 0 ∧
    D1 (-24:Int) 74 (-85) 45 (-11) 1 = 0 ∧ p 5 = 480 := by
  decide

end Certificado
#print axioms Certificado.residuo
#print axioms Certificado.destino
#print axioms Certificado.sete
#print axioms Certificado.seis_nao_bastam
