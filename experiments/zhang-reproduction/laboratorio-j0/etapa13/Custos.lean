import Std

/-! Custos finitos. A entrada é um conjunto de contagens, sem pressupor
    que um programa concreto implemente o limite publicado. -/
namespace Custos
open Lean.Grind

-- c inclui tudo que as duas versões pagam igualmente.
def tabela (k n m c : Nat) := c + (n+1)*(k+1)*m
def proj (k n m c : Nat) := c + n*(k+1+m)

theorem diferenca (k n m c : Nat) :
    tabela k n m c + n*(k+1) = proj k n m c + ((n+1)*k+1)*m := by
  unfold tabela proj
  grind

theorem uma (k n c : Nat) :
    tabela k n 1 c + n = proj k n 1 c + (k+1) := by
  unfold tabela proj
  grind

-- Parametrização de K>=1 e M>=2, sem nenhuma relação entre N e K.
theorem varias (k n m c : Nat) :
    proj (k+1) n (m+2) c + k*n + 2*(k+1)+2 + ((n+1)*(k+1)+1)*m =
    tabela (k+1) n (m+2) c := by
  unfold tabela proj
  grind

-- Forma sem divisões de (T-P)/T <= 6(N+1)M/[K(K+2)].
theorem fracao (k n m c : Nat) (h : k*(k+1)*(k+2) ≤ 6*c) :
    k*(k+2)*tabela k n m c ≤
    k*(k+2)*proj k n m c + 6*(n+1)*m*tabela k n m c := by
  have ha : k*(k+1)*(k+2) ≤ 6*tabela k n m c :=
    Nat.le_trans h (Nat.mul_le_mul_left 6 (Nat.le_add_right c _))
  have hb : c ≤ proj k n m c := Nat.le_add_right c _
  calc
    _ = k*(k+2)*c + (n+1)*m*(k*(k+1)*(k+2)) := by unfold tabela; grind
    _ ≤ k*(k+2)*proj k n m c + (n+1)*m*(6*tabela k n m c) :=
      Nat.add_le_add (Nat.mul_le_mul_left _ hb) (Nat.mul_le_mul_left _ ha)
    _ = _ := by grind

-- Controle bilateral. Para qualquer s>0 que satisfaça a hipótese, a
-- diferença em módulo é no máximo 1/s do custo da tabela.
def perto (s t p : Nat) := s*t ≤ s*p+t ∧ s*p ≤ s*t+t

theorem margem (k n m c s : Nat) (hm : 1 ≤ m)
    (hc : k*(k+1)*(k+2) ≤ 6*c) (hs : 6*s*(n+1)*m ≤ k*(k+2)) :
    perto s (tabela k n m c) (proj k n m c) := by
  let v := (n+1)*(k+1)*m
  have hv : s*v ≤ c := by
    apply Nat.le_of_mul_le_mul_left (c:=6) _ (by decide)
    calc
      6*(s*v) = (6*s*(n+1)*m)*(k+1) := by unfold v; grind
      _ ≤ k*(k+2)*(k+1) := Nat.mul_le_mul_right _ hs
      _ = k*(k+1)*(k+2) := by grind
      _ ≤ _ := hc
  have h1 : tabela k n m c ≤ proj k n m c + v := by
    unfold tabela proj v
    omega
  have h2 : proj k n m c ≤ tabela k n m c + v := by
    have hd := diferenca k n m c
    have h3 : n*(k+1) ≤ v := by
      calc
        n*(k+1) = n*(k+1)*1 := by simp
        _ ≤ _ := Nat.mul_le_mul (Nat.mul_le_mul_right _ (Nat.le_succ n)) hm
    omega
  have h4 : c ≤ tabela k n m c := Nat.le_add_right c _
  have a := Nat.mul_le_mul_left s h1
  have b := Nat.mul_le_mul_left s h2
  rw [Nat.mul_add] at a b
  unfold perto
  omega

-- O último pressuposto explicita a separação de escalas exigida da entrada.
theorem relativo (k n m c : Nat → Nat)
    (hm : ∀ i, 1 ≤ m i)
    (hc : ∀ i, k i*(k i+1)*(k i+2) ≤ 6*c i)
    (hs : ∀ s : Nat, ∃ i₀, ∀ i ≥ i₀, 6*s*(n i+1)*m i ≤ k i*(k i+2)) :
    ∀ s : Nat, ∃ i₀, ∀ i ≥ i₀,
      perto s (tabela (k i) (n i) (m i) (c i)) (proj (k i) (n i) (m i) (c i)) := by
  intro s
  obtain ⟨i₀,hi⟩ := hs s
  exact ⟨i₀, fun i h => margem _ _ _ _ s (hm i) (hc i) (hi i h)⟩

theorem vetores (k m : Nat) :
    5*(k+1)+(k+1)*m = 5*(k+1)+m+k*m := by grind

-- N(N-1)M produtos para gerar os dados. A desigualdade estrita equivale a
-- uma economia menor que um terço. c agora exclui a geração das amostras.
theorem horner (k n m c : Nat) (h : 2*(k+1) ≤ n) :
    2*tabela k n m (c+n*(n-1)*m) < 3*proj k n m (c+n*(n-1)*m) := by
  obtain ⟨u,hu⟩ := Nat.exists_eq_add_of_le h
  have ident :
      3*proj k n m (c+n*(n-1)*m) =
      2*tabela k n m (c+n*(n-1)*m) +
        (c+3*n*(k+1)+m*((n+1)*u+n)) := by
    rw [hu, show 2*(k+1)+u-1=2*k+1+u by omega]
    unfold proj tabela
    grind
  rw [ident]
  have hpos : 0 < 3*n*(k+1) := Nat.mul_pos (Nat.mul_pos (show 0 < 3 by decide)
    (show 0 < n by omega)) (Nat.succ_pos k)
  omega

-- N=17=2K+1, M=4096, p=10007. O custo comum inclui a preparação.
def comum (k n m i : Nat) : Nat :=
  n*(k+1) + k*(k+1)*(k+2)/6 + n*(n-1+2*i+2*(k+1)) + n*(n-1)*m

theorem excecao :
    let c := comum 8 17 4096 20
    3*proj 8 17 4096 c < 2*tabela 8 17 4096 c := by
  decide

section Taxa
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
  [Std.IsLinearOrder R] [OrderedRing R]

-- a>0, r=√12 e 2*a*b >= a²+12 codificam a parcela dos nós na cota.
theorem nos (a r b : R) (ha : 0 < a) (hr : r^2=12)
    (hb : a^2+12 ≤ 2*a*b) : r ≤ b := by
  have hs := OrderedRing.sq_nonneg (a:=a-r)
  have h1 : 2*a*r ≤ 2*a*b := by grind
  apply Classical.byContradiction
  intro h
  have h2 := OrderedRing.mul_pos (show (0:R)<2*a by grind) (show 0<r-b by grind)
  grind

-- Uma parcela externa até 10/a, inclusive custo externo zero, cabe na
-- mesma cota b=r ao escolher a=r.
theorem atinge (r e : R) (hr : r^2=12) (he : e ≤ 10) :
    2*e ≤ 2*r*r ∧ r^2+12 = 2*r*r := by
  grind

end Taxa
end Custos
#print axioms Custos.diferenca
#print axioms Custos.uma
#print axioms Custos.varias
#print axioms Custos.fracao
#print axioms Custos.margem
#print axioms Custos.relativo
#print axioms Custos.vetores
#print axioms Custos.horner
#print axioms Custos.excecao
#print axioms Custos.nos
#print axioms Custos.atinge
