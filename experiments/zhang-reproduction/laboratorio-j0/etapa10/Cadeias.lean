import Std

/-! Cadeias de adição, fator comum nos ramos e custos de convolução.
Os operandos de um passo são expoentes, não posições na lista. -/
namespace Cadeias
open Lean.Grind

abbrev Passo := Nat × Nat

/-- Os dois operandos precisam estar disponíveis antes de inserir a soma.
Aceitamos também cadeias com recálculo ou com expoentes fora de ordem. -/
def valida (S : List Nat) : List Passo → Nat → Bool
  | [], s => decide (s ∈ S)
  | (a,b)::cs, s => decide (a ∈ S) && decide (b ∈ S) && valida ((a+b)::S) cs s

section Potencias
variable {K : Type} [Semiring K]

/-- Uma multiplicação por passo. A validade exclui leituras fora do domínio ativo. -/
def executar (v : Nat → K) : List Passo → Nat → K
  | [], s => v s
  | (a,b)::cs, s =>
    executar (fun i => if i = a+b then v a * v b else v i) cs s

theorem invariante (x : K) (cs : List Passo) (s : Nat)
    (S : List Nat) (v : Nat → K) (ok : valida S cs s)
    (hv : ∀ i ∈ S, v i = x^i) : executar v cs s = x^s := by
  induction cs generalizing S v with
  | nil =>
    simp only [valida, decide_eq_true_eq] at ok
    exact hv s ok
  | cons p cs ih =>
    obtain ⟨a,b⟩ := p
    simp only [valida, Bool.and_eq_true, decide_eq_true_eq] at ok
    obtain ⟨⟨ha,hb⟩,h⟩ := ok
    rw [executar]
    apply ih _ _ h
    intro i hi
    simp only [List.mem_cons] at hi
    by_cases he : i = a+b
    · rw [if_pos he, hv a ha, hv b hb, he, Semiring.pow_add]
    · rw [if_neg he, hv i (hi.resolve_left he)]

theorem resultado (x : K) (cs : List Passo) (s : Nat) (ok : valida [1] cs s) :
    executar (fun _ => x) cs s = x^s := by
  apply invariante x cs s [1] _ ok
  simp [Semiring.pow_one]
end Potencias

/-- Mesmo a partir de uma tabela parcial, a cada passo o maior expoente
pode no máximo duplicar. -/
theorem limite (cs : List Passo) (s : Nat) (S : List Nat) (M : Nat)
    (ok : valida S cs s) (h : ∀ i ∈ S, i ≤ M) : s ≤ 2^cs.length * M := by
  induction cs generalizing S M with
  | nil =>
    simp only [valida, decide_eq_true_eq] at ok
    simpa using h s ok
  | cons p cs ih =>
    obtain ⟨a,b⟩ := p
    simp only [valida, Bool.and_eq_true, decide_eq_true_eq] at ok
    obtain ⟨⟨ha,hb⟩,hc⟩ := ok
    rw [List.length_cons, Nat.pow_succ, Nat.mul_assoc]
    apply ih _ _ hc
    intro i hi
    rcases List.mem_cons.mp hi with rfl | hi
    · have := h a ha
      have := h b hb
      omega
    · have := h i hi
      omega

theorem duplicacoes (cs : List Passo) (s : Nat) (ok : valida [1] cs s) :
    s ≤ 2^cs.length := by
  simpa using limite cs s [1] 1 ok (by simp)

def passos79 : List Passo :=
  [(1,1),(1,2),(1,3),(3,4),(4,7),(7,11),(18,18),(7,36),(36,43)]

def passos80 : List Passo :=
  [(1,1),(2,2),(1,4),(5,5),(10,10),(20,20),(40,40)]

theorem exemplos :
    (valida [1] passos79 79 ∧ passos79.length = 9) ∧
    (valida [1] passos80 80 ∧ passos80.length = 7) := by
  decide

theorem minimo80 (cs : List Passo) (ok : valida [1] cs 80) :
    passos80.length ≤ cs.length := by
  rw [exemplos.2.2]
  by_cases h : cs.length ≤ 6
  · have h1 := duplicacoes cs 80 ok
    have h2 := Nat.pow_le_pow_right (show 0 < 2 by decide) h
    omega
  · omega

section Ramos
variable {K : Type} [CommRing K]

def projetar (w x y : K) := y + w*(x-y)

theorem fator (w z x y : K) :
    projetar w (z*x) (z*y) = z * projetar w x y := by
  unfold projetar
  grind

/-- É permitido projetar primeiro na variável em que o fator é comum. -/
theorem ordem (u v a b c d : K) :
    projetar u (projetar v a b) (projetar v c d) =
    projetar v (projetar u a c) (projetar u b d) := by
  unfold projetar
  grind

theorem par (w U x y : K) (cs : List Passo) (s : Nat) (ok : valida [1] cs s) :
    projetar w (U^s*x) (U^s*y) =
    executar (fun _ => U) cs s * projetar w x y := by
  rw [resultado U cs s ok, fator]
end Ramos

/-- b é o custo fora da potência. t é o custo de uma multiplicação truncada. -/
def custo (b r l t : Nat) := b + r*l*t

theorem quatro_pares (b l t : Nat) :
    custo b 8 l t = custo b 4 l t + 4*l*t := by
  unfold custo
  grind

/-- A nova parcela compartilhada não muda a diferença absoluta das duas rotas. -/
theorem diferenca (a b d r l t : Nat) (h : a = b+d) :
    custo a r l t = custo b r l t + d := by
  unfold custo
  omega

/-- A economia por retirar k passos e compartilhar o restante entre pares. -/
theorem conjunta (b l k t : Nat) :
    custo b 8 (l+k) t = custo b 4 l t + (4*l+8*k)*t := by
  unfold custo
  grind

end Cadeias

#print axioms Cadeias.invariante
#print axioms Cadeias.resultado
#print axioms Cadeias.limite
#print axioms Cadeias.duplicacoes
#print axioms Cadeias.exemplos
#print axioms Cadeias.minimo80
#print axioms Cadeias.fator
#print axioms Cadeias.ordem
#print axioms Cadeias.par
#print axioms Cadeias.quatro_pares
#print axioms Cadeias.diferenca
#print axioms Cadeias.conjunta
