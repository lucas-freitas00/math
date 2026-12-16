import Std

/-!
Contagem de raízes na sexta rodada. Usamos o anel comutativo de Lean.Grind
somente nas identidades polinomiais. O modelo de cada lista de raízes
inclui o limite de grau e a ação injetiva como hipóteses. O predicado de
aceitação pode descartar raízes, por exemplo pelo teste de caráter.

A interpretação do mapa como Frobenius, a identificação dos discriminantes
numéricos e a passagem dos dois sinais às ordenadas de um ponto da curva
são resultados externos.
-/
namespace Contagem

section Polinomios
variable {K : Type} [Lean.Grind.CommRing K]

def N (t : K) : K := t^3 - 2*t^2 + 7*t - 3
def D (t : K) : K := (t-1)^2
def H (b u t : K) : K := N (b*t) * D t - u * N t * D (b*t)
def P3 (z : K) : K := 2*z^3 + 4*z^2 + 2*z + 1
def P5 (z : K) : K := z^5 + 2*z^4 + 3*z^3 + 11*z^2 + 7*z + 3

theorem cubica (b z : K) (h : b^2+b+1=0) :
    H b b (b*z) = 3*(b-1)*P3 z := by
  unfold H N D P3
  grind

theorem quintica (b z : K) (h : b^2+b+1=0) :
    H b (b^2) (b*z) = -(b+2)*P5 z := by
  unfold H N D P5
  grind

theorem argumento_carater (b z : K) (h : b^2+b+1=0) :
    1-4*(b*z)^3 = 1-4*z^3 := by
  grind

end Polinomios

section Contar
variable {K : Type} {d : Nat}

/-- As posições representam raízes geométricas do fator de grau d.
A cota permite listas mais curtas caso haja raízes repetidas. -/
structure Raizes (K : Type) (d : Nat) where
  n : Nat
  grau : n ≤ d
  valor : Fin n → K
  σ : Fin n → Fin n
  inj : Function.Injective σ
  aceita : K → Bool

def Raizes.validas (r : Raizes K d) : List K :=
  let fixas := (List.finRange r.n).filter (fun i => decide (r.σ i = i))
  (fixas.map r.valor).filter r.aceita

/-- Basta mover uma posição. Sua imagem também se move, por injetividade. -/
theorem perde_duas {m : Nat} (σ : Fin m → Fin m)
    (inj : Function.Injective σ) (mov : ∃ i, σ i ≠ i) :
    ((List.finRange m).filter (fun i => decide (σ i = i))).length + 2 ≤ m := by
  obtain ⟨i, hi⟩ := mov
  let f := fun j => decide (σ j = j)
  let l := List.finRange m
  let outros := l.filter (fun j => !f j)
  have pertence : ∀ j, σ j ≠ j → j ∈ outros := by
    intro j hj
    exact List.mem_filter.mpr ⟨List.mem_finRange j, by simp [f, hj]⟩
  have h₁ := pertence i hi
  have h₂ := pertence (σ i) (fun e => hi (inj e))
  have pos := List.length_pos_of_mem h₁
  have diff : outros.length ≠ 1 := by
    intro um
    obtain ⟨a, ha⟩ := List.length_eq_one_iff.mp um
    rw [ha, List.mem_singleton] at h₁ h₂
    exact hi (h₂.trans h₁.symm)
  have soma := (List.filter_append_perm f l).length_eq
  rw [List.length_append, show l.length = m from List.length_finRange] at soma
  change (l.filter f).length + outros.length = m at soma
  change (l.filter f).length + 2 ≤ m
  omega

theorem cota_grau (r : Raizes K d) : r.validas.length ≤ d := by
  unfold Raizes.validas
  apply Nat.le_trans (List.length_filter_le _ _)
  rw [List.length_map]
  apply Nat.le_trans (List.length_filter_le _ _)
  rw [List.length_finRange]
  exact r.grau

theorem cota_movimento (r : Raizes K d) (mov : ∃ i, r.σ i ≠ i) :
    r.validas.length + 2 ≤ d := by
  unfold Raizes.validas
  apply Nat.le_trans (Nat.add_le_add_right (List.length_filter_le _ _) 2)
  rw [List.length_map]
  exact Nat.le_trans (perde_duas r.σ r.inj mov) r.grau

variable [DecidableEq K]

/-- Deduplicação explícita inclusive quando dois fatores têm raiz comum. -/
def unicas : List K → List K
  | [] => []
  | x :: xs => if x ∈ xs then unicas xs else x :: unicas xs

theorem mesmas_raizes (x : K) (l : List K) : x ∈ unicas l ↔ x ∈ l := by
  induction l with
  | nil => simp [unicas]
  | cons a l ih =>
    rw [unicas]
    split
    · rename_i ha
      rw [ih, List.mem_cons]
      exact ⟨Or.inr, fun h => h.elim (fun e => e.symm ▸ ha) id⟩
    · rw [List.mem_cons, ih, List.mem_cons]

theorem distintas (l : List K) : (unicas l).Nodup := by
  induction l with
  | nil => exact List.nodup_nil
  | cons a l ih =>
    rw [unicas]
    split
    · exact ih
    · rename_i ha
      exact List.nodup_cons.mpr ⟨fun h => ha ((mesmas_raizes a l).mp h), ih⟩

private theorem comprimento (l : List K) : (unicas l).length ≤ l.length := by
  induction l with
  | nil => exact Nat.le_refl 0
  | cons a l ih =>
    rw [unicas, List.length_cons]
    split
    · exact Nat.le_succ_of_le ih
    · exact Nat.succ_le_succ ih

def C (r : Raizes K 3) (s : Raizes K 5) : Nat :=
  2 * (unicas (r.validas ++ s.validas)).length

theorem cota_soma (r : Raizes K 3) (s : Raizes K 5) :
    C r s ≤ 2 * (r.validas.length + s.validas.length) := by
  rw [← List.length_append]
  exact Nat.mul_le_mul_left 2 (comprimento _)

theorem dezesseis (r : Raizes K 3) (s : Raizes K 5) : C r s ≤ 16 := by
  have := cota_soma r s
  have h := cota_grau r
  have k := cota_grau s
  omega

end Contar

section Discriminante
variable {K : Type} [OfNat K 1] [Mul K] [Sub K] {d : Nat}

def vand : List K → K
  | [] => 1
  | x :: xs => xs.foldr (fun y a => (x-y)*a) 1 * vand xs

/-- Se os fatores são fixos, o produto de Vandermonde também é fixo. -/
theorem vand_fixo (F : K → K) (um : F 1 = 1)
    (mul : ∀ a b, F (a*b) = F a * F b) (sub : ∀ a b, F (a-b) = F a - F b)
    (l : List K) (fixa : ∀ x ∈ l, F x = x) : F (vand l) = vand l := by
  induction l with
  | nil => exact um
  | cons x xs ih =>
    have hx := fixa x (List.mem_cons_self)
    have resto : ∀ y ∈ xs, F y = y := fun y hy => fixa y (List.mem_cons_of_mem _ hy)
    rw [vand, mul, ih resto]
    apply congrArg (· * vand xs)
    clear ih fixa
    induction xs with
    | nil => exact um
    | cons y ys h =>
      rw [List.foldr_cons, mul, sub, hx, resto y List.mem_cons_self]
      exact congrArg ((x-y) * ·) (h (fun a ha => resto a (List.mem_cons_of_mem _ ha)))

/-- Para um polinômio separável de grau d com coeficiente líder a,
o fator de escala esperado é a^(d-1). A igualdade com Δ é hipótese. -/
def NaoQuadrado (r : Raizes K d) (Δ : K) : Prop :=
  ∃ (F : K → K) (escala : K),
    F 1 = 1 ∧ (∀ a b, F (a*b) = F a * F b) ∧ (∀ a b, F (a-b) = F a - F b) ∧
    F escala = escala ∧ (∀ i, F (r.valor i) = r.valor (r.σ i)) ∧
    (let v := escala * vand ((List.finRange r.n).map r.valor)
     v*v = Δ) ∧
    ∀ x, F x = x → x*x ≠ Δ

theorem move (r : Raizes K d) {Δ : K} (h : NaoQuadrado r Δ) :
    ∃ i, r.σ i ≠ i := by
  obtain ⟨F, escala, um, mul, sub, he, hs, hv, hn⟩ := h
  by_cases mov : ∃ i, r.σ i ≠ i
  · exact mov
  · have fixa : ∀ x ∈ (List.finRange r.n).map r.valor, F x = x := by
      intro x hx
      obtain ⟨i, _, rfl⟩ := List.mem_map.mp hx
      have hi : r.σ i = i := by
        by_cases eq : r.σ i = i
        · exact eq
        · exact False.elim (mov ⟨i, eq⟩)
      exact (hs i).trans (congrArg r.valor hi)
    apply False.elim
    apply hn (escala * vand ((List.finRange r.n).map r.valor)) _ hv
    rw [mul, he, vand_fixo F um mul sub _ fixa]

variable [DecidableEq K]

theorem doze (r : Raizes K 3) (s : Raizes K 5) {δ ε : K}
    (h : NaoQuadrado r δ ∨ NaoQuadrado s ε) : C r s ≤ 12 := by
  have := cota_soma r s
  have hr := cota_grau r
  have hs := cota_grau s
  rcases h with h | h
  · have := cota_movimento r (move r h)
    omega
  · have := cota_movimento s (move s h)
    omega

theorem oito (r : Raizes K 3) (s : Raizes K 5) {δ ε : K}
    (hr : NaoQuadrado r δ) (hs : NaoQuadrado s ε) : C r s ≤ 8 := by
  have := cota_soma r s
  have h := cota_movimento r (move r hr)
  have k := cota_movimento s (move s hs)
  omega

end Discriminante
end Contagem

#print axioms Contagem.cubica
#print axioms Contagem.quintica
#print axioms Contagem.argumento_carater
#print axioms Contagem.perde_duas
#print axioms Contagem.cota_grau
#print axioms Contagem.cota_movimento
#print axioms Contagem.mesmas_raizes
#print axioms Contagem.distintas
#print axioms Contagem.cota_soma
#print axioms Contagem.dezesseis
#print axioms Contagem.vand_fixo
#print axioms Contagem.move
#print axioms Contagem.doze
#print axioms Contagem.oito
