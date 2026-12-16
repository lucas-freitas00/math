import Std

/-!
O fator comum do numerador de U W na interpolação da sexta rodada.

As identidades até `numerador` são polinomiais. Valem também na diagonal
x₂ = x₁ e não dependem da característica. A divisão exige uma unidade
no anel considerado ou uma diferença não nula no caso de um corpo.

Na aplicação de interpolacao.py, Z = 2Y₁ + a₁x₁ + a₃,
A = 3x₁² + 2a₂x₁ + a₄ − a₁Y₁, η = x₃ − x₁ e M₃ = Y₁ + Y₃ + a₁x₃ + a₃.
A fatoração é válida para parâmetros Z, A, η, M₃ arbitrários.
-/
namespace Cancelamento

section Anel
variable {K : Type} [Lean.Grind.CommRing K]

def curva (a₁ a₂ a₃ a₄ a₆ x y : K) : Prop :=
  y^2 + (a₁*x+a₃)*y = x^3 + a₂*x^2 + a₄*x + a₆

def C (a₁ a₂ a₄ x₁ x₂ y₁ : K) : K :=
  x₂^2 + x₂*x₁ + x₁^2 + a₂*(x₂+x₁) + a₄ - a₁*y₁

variable {a₁ a₂ a₃ a₄ a₆ x₁ x₂ y₁ y₂ : K}

theorem diferenca (h₁ : curva a₁ a₂ a₃ a₄ a₆ x₁ y₁) (h₂ : curva a₁ a₂ a₃ a₄ a₆ x₂ y₂) :
    (y₂-y₁)*(y₂+y₁+a₁*x₂+a₃) = (x₂-x₁)*C a₁ a₂ a₄ x₁ x₂ y₁ := by
  unfold curva at h₁ h₂
  unfold C
  grind

/-- A diferença entre o produto e a expressão fatorada é um múltiplo
explícito do erro na identidade das ordenadas. -/
theorem residuo (δ dy M₂ c Z A η M₃ : K) :
    let U := Z*M₂ + δ*A
    let B := δ*M₃ + η*dy
    let P := U*M₃ + η*(Z*c + A*dy)
    U*B - δ*P = η*Z*(dy*M₂ - δ*c) := by
  grind

theorem produto (h₁ : curva a₁ a₂ a₃ a₄ a₆ x₁ y₁) (h₂ : curva a₁ a₂ a₃ a₄ a₆ x₂ y₂)
    (Z A η M₃ : K) :
    let δ := x₂-x₁
    let U := Z*(y₂+y₁+a₁*x₂+a₃) + δ*A
    let B := δ*M₃ + η*(y₂-y₁)
    let P := U*M₃ + η*(Z*C a₁ a₂ a₄ x₁ x₂ y₁ + A*(y₂-y₁))
    U*B = δ*P := by
  have h := residuo (x₂-x₁) (y₂-y₁) (y₂+y₁+a₁*x₂+a₃) (C a₁ a₂ a₄ x₁ x₂ y₁) Z A η M₃
  dsimp only at h
  rw [diferenca h₁ h₂] at h
  grind

/-- O numerador após multiplicação pelo fator R é D*P, com D = R*δ. -/
theorem numerador (h₁ : curva a₁ a₂ a₃ a₄ a₆ x₁ y₁) (h₂ : curva a₁ a₂ a₃ a₄ a₆ x₂ y₂)
    (Z A η M₃ R : K) :
    let δ := x₂-x₁
    let U := Z*(y₂+y₁+a₁*x₂+a₃) + δ*A
    let B := δ*M₃ + η*(y₂-y₁)
    let P := U*M₃ + η*(Z*C a₁ a₂ a₄ x₁ x₂ y₁ + A*(y₂-y₁))
    let D := R*δ
    R*U*B = D*P := by
  dsimp only
  rw [Lean.Grind.Semiring.mul_assoc, produto h₁ h₂ Z A η M₃, Lean.Grind.Semiring.mul_assoc]

/-- Válido em particular em anéis de séries onde δ tem inverso v. -/
theorem unidade {U B δ P v : K} (h : U*B = δ*P) (hv : δ*v = 1) :
    U*(B*v) = P := by
  rw [← Lean.Grind.Semiring.mul_assoc, h]
  grind

end Anel

section Corpo
variable {K : Type} [Lean.Grind.Field K] {a₁ a₂ a₃ a₄ a₆ x₁ x₂ y₁ y₂ : K}

theorem quociente (h₁ : curva a₁ a₂ a₃ a₄ a₆ x₁ y₁) (h₂ : curva a₁ a₂ a₃ a₄ a₆ x₂ y₂)
    (hδ : x₂-x₁ ≠ 0) (Z A η M₃ : K) :
    let δ := x₂-x₁
    let U := Z*(y₂+y₁+a₁*x₂+a₃) + δ*A
    let B := δ*M₃ + η*(y₂-y₁)
    let P := U*M₃ + η*(Z*C a₁ a₂ a₄ x₁ x₂ y₁ + A*(y₂-y₁))
    U*(B/δ) = P := by
  dsimp only
  rw [Lean.Grind.Field.div_eq_mul_inv]
  exact unidade (produto h₁ h₂ Z A η M₃) (Lean.Grind.Field.mul_inv_cancel hδ)

end Corpo

section Pesos
variable {K : Type} [Lean.Grind.CommRing K]

/-- Pertencer ao nível n significa ter peso no máximo n.
A filtragem é crescente e a multiplicação soma os pesos. -/
structure Filtro (K : Type) [Lean.Grind.CommRing K] where
  cabe : Nat → K → Prop
  sobe : ∀ {m n : Nat} {u : K}, m ≤ n → cabe m u → cabe n u
  soma : ∀ {m : Nat} {u v : K}, cabe m u → cabe m v → cabe m (u+v)
  dif : ∀ {m : Nat} {u v : K}, cabe m u → cabe m v → cabe m (u-v)
  prod : ∀ {m n : Nat} {u v : K}, cabe m u → cabe n v → cabe (m+n) (u*v)

/-- A substituição de uma potência Y² por N − L Y preserva a cota
de peso m+4 do termo cujo outro fator tem peso no máximo m. -/
theorem passo_reducao (F : Filtro K) {m : Nat} {u N L Y : K}
    (hu : F.cabe m u) (hn : F.cabe 3 N) (hl : F.cabe 2 L) (hy : F.cabe 2 Y) :
    F.cabe (m+4) (u*(N - L*Y)) := by
  exact F.prod hu (F.dif (F.sobe (m:=3) (n:=4) (by decide) hn) (F.prod hl hy))

/-- Na aplicação, S tem peso 1 e as ordenadas peso 2. A prova não
pressupõe uma representação específica de anéis de polinômios. -/
theorem peso_seis (F : Filtro K) {a₁ a₂ a₃ a₄ x₁ x₂ x₃ y₁ y₂ y₃ : K}
    (ha₁ : F.cabe 1 a₁) (ha₂ : F.cabe 1 a₂) (ha₃ : F.cabe 1 a₃) (ha₄ : F.cabe 1 a₄)
    (hx₁ : F.cabe 1 x₁) (hx₂ : F.cabe 1 x₂) (hx₃ : F.cabe 1 x₃)
    (hy₁ : F.cabe 2 y₁) (hy₂ : F.cabe 2 y₂) (hy₃ : F.cabe 2 y₃) :
    let Z := 2*y₁ + a₁*x₁ + a₃
    let A := 3*x₁*x₁ + 2*a₂*x₁ + a₄ - a₁*y₁
    let M₂ := y₂+y₁+a₁*x₂+a₃
    let M₃ := y₃+y₁+a₁*x₃+a₃
    let U := Z*M₂ + (x₂-x₁)*A
    let P := U*M₃ + (x₃-x₁)*(Z*C a₁ a₂ a₄ x₁ x₂ y₁ + A*(y₂-y₁))
    F.cabe 6 P := by
  have dobro {x : K} {m : Nat} (h : F.cabe m x) : F.cabe m (2*x) := by
    rw [show 2*x=x+x from by grind]
    exact F.soma h h
  have triplo : F.cabe 1 (3*x₁) := by
    rw [show 3*x₁=x₁+x₁+x₁ from by grind]
    exact F.soma (F.soma hx₁ hx₁) hx₁
  have quadrado {x : K} (h : F.cabe 1 x) : F.cabe 2 (x^2) := by
    rw [show x^2=x*x from by grind]
    exact F.prod h h
  have acima {x : K} (h : F.cabe 1 x) : F.cabe 2 x := F.sobe (by decide) h
  have maior {x : K} (h : F.cabe 2 x) : F.cabe 3 x := F.sobe (by decide) h
  have hz := F.soma (F.soma (dobro hy₁) (F.prod ha₁ hx₁)) (acima ha₃)
  have ha := F.dif (maior (F.soma (F.soma (F.prod triplo hx₁)
    (F.prod (dobro ha₂) hx₁)) (acima ha₄))) (F.prod ha₁ hy₁)
  have hm {x y : K} (hx : F.cabe 1 x) (hy : F.cabe 2 y) :
      F.cabe 2 (y+y₁+a₁*x+a₃) :=
    F.soma (F.soma (F.soma hy hy₁) (F.prod ha₁ hx)) (acima ha₃)
  have hu := F.soma (F.prod hz (hm hx₂ hy₂)) (F.prod (m:=1) (n:=3) (F.dif hx₂ hx₁) ha)
  have hc : F.cabe 3 (C a₁ a₂ a₄ x₁ x₂ y₁) := by
    have quad := F.soma (F.soma (quadrado hx₂) (F.prod hx₂ hx₁)) (quadrado hx₁)
    exact F.dif (maior (F.soma (F.soma quad (F.prod ha₂ (F.soma hx₂ hx₁)))
      (acima ha₄))) (F.prod ha₁ hy₁)
  exact F.soma (F.prod hu (hm hx₃ hy₃)) (F.prod (m:=1) (n:=5) (F.dif hx₃ hx₁)
    (F.soma (F.prod hz hc) (F.prod (m:=3) (n:=2) ha (F.dif hy₂ hy₁))))

end Pesos

end Cancelamento

#print axioms Cancelamento.diferenca
#print axioms Cancelamento.residuo
#print axioms Cancelamento.produto
#print axioms Cancelamento.numerador
#print axioms Cancelamento.unidade
#print axioms Cancelamento.quociente
#print axioms Cancelamento.passo_reducao
#print axioms Cancelamento.peso_seis
