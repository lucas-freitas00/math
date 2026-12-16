import Std

/-!
Contagem de uma convolução escolar densa de séries truncadas.
Os graus que motivam os parâmetros 38, 10 e 8 são hipóteses externas.
Contamos produtos de coeficientes, mesmo se algum deles for zero.
A lista serve à prova. A memória por série conta só os coeficientes.
-/
namespace Custo

/-- Pares de índices que contribuem ao coeficiente de grau k. -/
def diagonal (k : Nat) : List (Nat × Nat) :=
  (List.range (k+1)).map (fun i => (i,k-i))

/-- Os primeiros n coeficientes, do grau n−1 ao grau zero. -/
def pares : Nat → List (Nat × Nat)
  | 0 => []
  | n+1 => diagonal n ++ pares n

private theorem na_diagonal (i j k : Nat) :
    (i,j) ∈ diagonal k ↔ i+j = k := by
  simp only [diagonal, List.mem_map, List.mem_range, Prod.mk.injEq]
  constructor
  · rintro ⟨a, ha, h, h'⟩
    omega
  · intro h
    exact ⟨i, by omega, rfl, by omega⟩

theorem cobertura (i j n : Nat) :
    (i,j) ∈ pares n ↔ i+j < n := by
  induction n with
  | zero => simp [pares]
  | succ n ih =>
    rw [pares, List.mem_append, na_diagonal, ih]
    omega

theorem sem_repeticao (n : Nat) : (pares n).Nodup := by
  induction n with
  | zero => simp [pares]
  | succ n ih =>
    rw [pares, List.nodup_append]
    refine ⟨?_,ih,?_⟩
    · unfold diagonal List.Nodup
      rw [List.pairwise_map]
      exact List.Pairwise.imp (fun {_ _} h eq => h (congrArg Prod.fst eq)) List.nodup_range
    · rintro ⟨i,j⟩ ha ⟨k,l⟩ hb h
      have := (na_diagonal i j n).mp ha
      have := (cobertura k l n).mp hb
      cases h
      omega

theorem contagem (n : Nat) : 2 * (pares n).length = n * (n+1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [pares, List.length_append, diagonal, List.length_map, List.length_range,
      Nat.mul_add, ih]
    grind

def celulas (g r : Nat) := g*r+1
def produtos (g r : Nat) := (pares (celulas g r)).length

theorem exato (g r : Nat) :
    produtos g r = celulas g r * (celulas g r+1) / 2 := by
  unfold produtos
  rw [← contagem, Nat.mul_div_cancel_left _ (by decide : 0 < 2)]

theorem polinomio (g r : Nat) :
    2 * produtos g r = g^2*r^2 + 3*g*r + 2 := by
  unfold produtos celulas
  rw [contagem]
  grind

/-- Para g fixo positivo, as células crescem linearmente em r e a
quantidade de produtos cresce quadraticamente. -/
theorem escalas (g r : Nat) (hr : 0 < r) :
    (g*r ≤ celulas g r ∧ celulas g r ≤ (g+1)*r) ∧
    (g^2*r^2 ≤ 2*produtos g r ∧ 2*produtos g r ≤ (g+1)*(g+2)*r^2) := by
  have h1 : g*r+1 ≤ (g+1)*r := by rw [Nat.add_mul, Nat.one_mul]; omega
  have h2 : g*r+2 ≤ (g+2)*r := by rw [Nat.add_mul]; omega
  refine ⟨⟨Nat.le_succ _, h1⟩, ?_, ?_⟩
  · rw [polinomio]
    omega
  · unfold produtos celulas
    rw [contagem, show (g+1)*(g+2)*r^2 = ((g+1)*r)*((g+2)*r) by grind]
    exact Nat.mul_le_mul h1 h2

/-- A diferença é escrita sem subtração truncada. O corte maior tem
grau (b+d)r e o menor tem grau br. -/
theorem diferenca (b d r : Nat) :
    2*produtos (b+d) r = 2*produtos b r + d*r*((2*b+d)*r+3) := by
  rw [polinomio, polinomio]
  grind

/-- k convoluções com o mesmo corte mais um custo comum e, em unidades
de produto. k e e podem variar com r, mas não entre os dois cortes. -/
def total (g r k e : Nat) := e + k*produtos g r

private theorem dobro (g r k e : Nat) :
    2*total g r k e = 2*e + k*(g^2*r^2 + 3*g*r + 2) := by
  unfold total
  rw [Nat.mul_add, Nat.mul_left_comm 2 k, polinomio]

theorem razao (b d r k e : Nat) (hd : 0 < d) (hk : 0 < k) :
    b^2 * total (b+d) r k e < (b+d)^2 * total b r k e := by
  have h : 2*((b+d)^2 * total b r k e) =
      2*(b^2 * total (b+d) r k e) +
        d*((2*b+d)*(2*e+2*k)+3*k*b*(b+d)*r) := by
    rw [Nat.mul_left_comm 2 ((b+d)^2), Nat.mul_left_comm 2 (b^2), dobro, dobro]
    grind
  have hp := Nat.mul_pos hd (Nat.add_pos_left
    (Nat.mul_pos (show 0 < 2*b+d by omega) (show 0 < 2*e+2*k by omega))
    (3*k*b*(b+d)*r))
  omega

/-- Uma exigência independente de corte f pode absorver toda a economia. -/
def comPiso (g r f : Nat) := (pares (max (g*r) f + 1)).length

private theorem cresce {a b : Nat} (h : a < b) :
    (pares a).length < (pares b).length := by
  have hp : a*(a+1) < b*(b+1) := by
    exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right h (Nat.succ_pos a))
      (Nat.mul_le_mul_left b (by omega))
  rw [← contagem, ← contagem] at hp
  omega

theorem piso (a b r f : Nat) (hab : b < a) (hr : 0 < r) :
    comPiso a r f = comPiso b r f ↔ a*r ≤ f := by
  have hp := Nat.mul_lt_mul_of_pos_right hab hr
  unfold comPiso
  constructor
  · intro h
    by_cases h' : a*r ≤ f
    · exact h'
    have := cresce (show max (b*r) f + 1 < max (a*r) f + 1 by omega)
    omega
  · intro h
    rw [Nat.max_eq_right h, Nat.max_eq_right (show b*r ≤ f by omega)]

theorem perfis (r : Nat) :
    produtos 38 r = 722*r^2 + 57*r + 1 ∧
    produtos 10 r = 50*r^2 + 15*r + 1 ∧
    produtos 8 r = 32*r^2 + 12*r + 1 := by
  have h₁ := polinomio 38 r
  have h₂ := polinomio 10 r
  have h₃ := polinomio 8 r
  simp only [Nat.reducePow, Nat.reduceMul] at h₁ h₂ h₃
  omega

end Custo

#print axioms Custo.cobertura
#print axioms Custo.sem_repeticao
#print axioms Custo.contagem
#print axioms Custo.exato
#print axioms Custo.polinomio
#print axioms Custo.escalas
#print axioms Custo.diferenca
#print axioms Custo.razao
#print axioms Custo.piso
#print axioms Custo.perfis
