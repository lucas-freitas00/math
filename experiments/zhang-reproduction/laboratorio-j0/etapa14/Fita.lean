import Std

/-! Certificado algébrico independente do modelo de varredura da seção 10.
    Não pressupõe a existência de uma máquina que satisfaça as cinco cotas. -/
namespace Fita
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
  [Std.IsLinearOrder R] [OrderedRing R]

def custo (h g s n l a : R) :=
  h*((g+n+1)*(1+s+a)+n*(l+1)*(1+a))

def externo (h : R) := h*((2*h+1)^2 + h*(1+h))
def localMax (h : R) := h^3*(1+h)

-- Separar o custo fixo por chamada do custo proporcional a l.
theorem separar (h u v w g s n l a : R)
    (hh : 0 ≤ h) (hv : 1 ≤ v) (hu : v ≤ u) (hw : 0 ≤ w)
    (hg : g ≤ h*u) (hs : s ≤ h*v) (hn : n ≤ h*v)
    (hl : l ≤ h*w) (ha : a ≤ h) (hs0 : 0 ≤ s) (hl0 : 0 ≤ l) (ha0 : 0 ≤ a) :
    custo h g s n l a ≤ externo h*(u*v) + localMax h*(v*w) := by
  have u0 : 0 ≤ u := by grind
  have v0 : 0 ≤ v := by grind
  have hvu := OrderedRing.mul_le_mul_of_nonneg_left hu hh
  have h1 := OrderedRing.mul_le_mul_of_nonneg_left hv hh
  have hu0 := OrderedRing.mul_nonneg hh u0
  have hv0 := OrderedRing.mul_nonneg hh v0
  have hw0 := OrderedRing.mul_nonneg hh hw
  have huu := OrderedRing.mul_le_mul_of_nonneg_left (show 1 ≤ u by grind) hv0
  have x1 : g+n+1 ≤ (2*h+1)*u := by grind
  have x2 : 1+s+a ≤ (2*h+1)*v := by grind
  have ab := OrderedRing.mul_le_mul_of_nonneg_right x1 (show 0 ≤ 1+s+a by grind)
  have ac := OrderedRing.mul_le_mul_of_nonneg_left x2 (show 0 ≤ (2*h+1)*u by grind)
  have nl := OrderedRing.mul_le_mul_of_nonneg_right hn hl0
  have lh := OrderedRing.mul_le_mul_of_nonneg_left hl hv0
  have m1 : n*(l+1) ≤ h*v*(h*w)+h*v*u := by grind
  have m2 := OrderedRing.mul_le_mul_of_nonneg_right m1 (show 0 ≤ 1+a by grind)
  have va := OrderedRing.mul_nonneg hv0 hw0
  have m3 := OrderedRing.mul_le_mul_of_nonneg_left (show 1+a ≤ 1+h by grind)
    (show 0 ≤ h*v*(h*w)+h*v*u by grind)
  have q : (g+n+1)*(1+s+a)+n*(l+1)*(1+a) ≤
      (2*h+1)*u*((2*h+1)*v) + (h*v*(h*w)+h*v*u)*(1+h) := by grind
  have bound := OrderedRing.mul_le_mul_of_nonneg_left q hh
  unfold custo externo localMax
  grind

theorem margem (h : R) (hh : 6 ≤ h) : externo h < localMax h := by
  have h1 : 0 ≤ h-6 := by grind
  have h2 := OrderedRing.mul_nonneg h1 h1
  have h3 := OrderedRing.mul_nonneg h2 h1
  have hx := OrderedRing.mul_pos (show 0 < h by grind)
    (show 0 < (h-6)^3 + 14*(h-6)^2 + 55*(h-6) + 41 by grind)
  unfold externo localMax
  grind

theorem cota (h u v w g s n l a : R)
    (hh : 6 ≤ h) (hv : 1 ≤ v) (hu : v ≤ u) (hw : 1 ≤ w)
    (hg : g ≤ h*u) (hs : s ≤ h*v) (hn : n ≤ h*v)
    (hl : l ≤ h*w) (ha : a ≤ h) (hs0 : 0 ≤ s) (hl0 : 0 ≤ l) (ha0 : 0 ≤ a) :
    custo h g s n l a ≤ localMax h * (u*v + v*w) := by
  have h1 := separar h u v w g s n l a (by grind) hv hu (by grind)
    hg hs hn hl ha hs0 hl0 ha0
  have h2 := OrderedRing.mul_le_mul_of_nonneg_right
    (show externo h ≤ localMax h from Preorder.le_of_lt (margem h hh))
    (OrderedRing.mul_nonneg (show 0 ≤ u by grind) (show 0 ≤ v by grind))
  grind

-- A substituição é estrita no intervalo em que a v1 usa H^5.
theorem comparar (h : R) (hh : 6 ≤ h) :
    localMax h ≤ 2*h^4 ∧ 2*h^4 < h^5 := by
  have h0 : 0 < h := by grind
  have h2 := OrderedRing.mul_pos h0 h0
  have h3 := OrderedRing.mul_pos h2 h0
  have h4 := OrderedRing.mul_pos h2 h2
  have p := OrderedRing.mul_pos h3 (show 0 < h-1 by grind)
  have q := OrderedRing.mul_pos h4 (show 0 < h-2 by grind)
  unfold localMax
  grind

-- U=V=1, com todas as cotas saturadas. W é livre.
omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem familia (h w : R) :
    custo h h h h (h*w) h = externo h + localMax h*w := by
  unfold custo externo localMax
  grind

-- Abaixo de seis a substituição falha já em U=V=W=1 e H=5.
theorem cinco :
    custo (5:Int) 5 5 5 5 5 = 1505 ∧ localMax (5:Int)*(1+1) = 1500 := by
  decide

-- Qualquer fator racional p/q abaixo de B(H) tem uma testemunha finita.
-- Usamos contas naturais separadas para que os denominadores sejam exatos.
theorem testemunha (h p q : Nat) (hc : p < q*(h^3*(1+h))) :
    p*(1+(p+1)) < q*(h*((h+h+1)*(1+h+h)+h*(h*(p+1)+1)*(1+h))) := by
  have h1 : (p+1)*(p+1) ≤ q*(h^3*(1+h))*(p+1) :=
    Nat.mul_le_mul_right _ hc
  have h2 : q*(h*((h+h+1)*(1+h+h)+h*(h*(p+1)+1)*(1+h))) =
      q*(h^3*(1+h))*(p+1) + q*h*((2*h+1)^2+h*(1+h)) := by grind
  have h3 : p*(1+(p+1))+1 = (p+1)*(p+1) := by grind
  omega
end Fita

#print axioms Fita.separar
#print axioms Fita.margem
#print axioms Fita.cota
#print axioms Fita.comparar
#print axioms Fita.familia
#print axioms Fita.cinco
#print axioms Fita.testemunha
