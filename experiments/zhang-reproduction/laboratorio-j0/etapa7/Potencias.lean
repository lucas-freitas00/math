import Std

/-!
Potências do produto da etapa 6. As identidades usam apenas um anel
comutativo e as equações de dois pontos. O par η, M₃ é livre, permitindo
a especialização η=x₃−x₁, M₃=y₃+y₁+a₁x₃+a₃.

P₁ e P₂ são expressões polinomiais para U W e U W² quando W=B/δ
está definido. Na diagonal, conservamos as igualdades sem divisão.
-/
namespace Potencias

open Lean.Grind

section Identidades
variable {K : Type} [CommRing K]

def curva (a₁ a₂ a₃ a₄ a₆ x y : K) : Prop :=
  y^2 + (a₁*x+a₃)*y = x^3 + a₂*x^2 + a₄*x + a₆

def P₁ (a L δ M Q B : K) : K := (M-a*δ)*Q - δ*L*B
def P₂ (a L Q B : K) : K := Q^2 - a*Q*B - L*B^2

/-- O termo quadrático de U é a chave do segundo cancelamento. -/
theorem dupla {U M δ Q B a L : K}
    (hu : U = M^2 - a*δ*M - δ^2*L) (hm : M*B = δ*Q) :
    U*B = δ*P₁ a L δ M Q B ∧ U*B^2 = δ^2*P₂ a L Q B := by
  constructor
  · calc
      _ = (M-a*δ)*(M*B) - δ^2*L*B := by grind
      _ = _ := by rw [hm]; unfold P₁; grind
  · calc
      _ = (M*B)^2 - a*δ*(M*B)*B - δ^2*L*B^2 := by grind
      _ = _ := by rw [hm]; unfold P₂; grind

/-- Dois numeradores distintos que compartilham a mesma relação
com M e δ. A expansão direta evita dividir por 2. -/
theorem polarizada {U M δ Q R B C a L : K}
    (hu : U = M^2 - a*δ*M - δ^2*L) (hb : M*B = δ*Q) (hc : M*C = δ*R) :
    U*B*C = δ^2*(Q*R - a*Q*C - L*B*C) := by
  calc
    _ = (M*B)*(M*C) - a*δ*(M*B)*C - δ^2*L*B*C := by grind
    _ = _ := by rw [hb,hc]; grind

def produto : List K → K
  | [] => 1
  | B::bs => B * produto bs

/-- Uma lista arbitrária de numeradores, inclusive com repetições.
Cada cópia de U permite retirar duas cópias de δ do produto. -/
theorem lista {U M δ a L : K} (hu : U = M^2 - a*δ*M - δ^2*L)
    (r : Nat) (bs : List K) (hb : ∀ B ∈ bs, ∃ Q, M*B = δ*Q)
    (hs : bs.length ≤ 2*r) :
    ∃ R, U^r * produto bs = δ^bs.length * R := by
  induction r generalizing bs with
  | zero =>
    have h : bs = [] := List.eq_nil_of_length_eq_zero (by omega)
    subst bs
    exact ⟨1, by simp [produto, Semiring.pow_zero]⟩
  | succ r ih =>
    match bs with
    | [] => exact ⟨U^(r+1), by simp [produto, Semiring.pow_zero, Semiring.mul_one, Semiring.one_mul]⟩
    | [B] =>
      obtain ⟨Q,hb'⟩ := hb B (by simp)
      refine ⟨U^r*P₁ a L δ M Q B, ?_⟩
      simp only [produto, List.length_cons, List.length_nil,
        Semiring.pow_succ, Semiring.pow_zero, Semiring.mul_one, Semiring.one_mul]
      rw [Semiring.mul_assoc, (dupla hu hb').1]
      grind
    | B::C::cs =>
      obtain ⟨Q,hb'⟩ := hb B (by simp)
      obtain ⟨R,hc'⟩ := hb C (by simp)
      have hs' : cs.length ≤ 2*r := by simp only [List.length_cons] at hs; omega
      obtain ⟨P,hp⟩ := ih cs (fun X hx => hb X (by simp [hx])) hs'
      refine ⟨P*(Q*R - a*Q*C - L*B*C), ?_⟩
      simp only [produto, List.length_cons, Semiring.pow_succ]
      calc
        _ = (U^r*produto cs)*(U*B*C) := by grind
        _ = _ := by rw [hp, polarizada hu hb' hc']; grind

variable {a₁ a₂ a₃ a₄ a₆ x₁ x₂ y₁ y₂ : K}

theorem weierstrass (h₁ : curva a₁ a₂ a₃ a₄ a₆ x₁ y₁)
    (h₂ : curva a₁ a₂ a₃ a₄ a₆ x₂ y₂) (η M₃ : K) :
    let δ := x₂-x₁
    let d := y₂-y₁
    let M := y₂+y₁+a₁*x₂+a₃
    let Z := 2*y₁+a₁*x₁+a₃
    let A := 3*x₁^2+2*a₂*x₁+a₄-a₁*y₁
    let L := x₂+2*x₁+a₂
    let C := A+δ*L
    let U := Z*M+δ*A
    let B := δ*M₃+η*d
    let Q := M*M₃+η*C
    U*B = δ*P₁ a₁ L δ M Q B ∧ U*B^2 = δ^2*P₂ a₁ L Q B := by
  unfold curva at h₁ h₂
  apply dupla
  · grind
  · grind

/-- A especialização de P₂ na antidiagonal é −η² vezes a expressão
de ψ₃. A identificação desta expressão com o polinômio de divisão
é externa. Nenhuma divisão ou hipótese sobre a característica é usada. -/
theorem antidiagonal (h : curva a₁ a₂ a₃ a₄ a₆ x₁ y₁) (η : K) :
    let L₁ := a₁*x₁+a₃
    let N₁ := x₁^3+a₂*x₁^2+a₄*x₁+a₆
    let Z := 2*y₁+L₁
    let F := 3*x₁^2+2*a₂*x₁+a₄
    let A := F-a₁*y₁
    let L := 3*x₁+a₂
    let ψ₃ := L*(L₁^2+4*N₁)-F^2-a₁*L₁*F+a₁^2*N₁
    P₂ a₁ L (η*A) (η*(-Z)) = -(η^2)*ψ₃ := by
  unfold curva at h
  unfold P₂
  grind

private theorem pot_dobro (x : K) (n : Nat) : x^(2*n) = (x^2)^n := by
  rw [Nat.two_mul, Semiring.pow_add, Semiring.pow_two, CommSemiring.mul_pow]

/-- A primeira faixa usa U e P₁. A segunda usa P₁ e P₂.
Após s=2r, o excesso de B fica no numerador. -/
def resto (U B V₁ V₂ : K) (r s : Nat) : K :=
  U^(r-s) * V₁^(min s (2*r-s)) * V₂^(min r (s-r)) * B^(s-2*r)

theorem potencias {U B δ V₁ V₂ : K}
    (hu : U*B = δ*V₁) (hv : U*B^2 = δ^2*V₂) (r s : Nat) :
    U^r * B^s = δ^(min s (2*r)) * resto U B V₁ V₂ r s := by
  let i := r-s
  let j := min s (2*r-s)
  let k := min r (s-r)
  let l := s-2*r
  have hr : r=i+j+k := by omega
  have hs : s=j+2*k+l := by omega
  have hm : min s (2*r)=j+2*k := by omega
  calc
    _ = U^(i+j+k)*B^(j+2*k+l) := by rw [← hr, ← hs]
    _ = U^i*(U*B)^j*(U*B^2)^k*B^l := by
      rw [Semiring.pow_add, Semiring.pow_add, Semiring.pow_add, Semiring.pow_add,
          pot_dobro, CommSemiring.mul_pow, CommSemiring.mul_pow]
      grind
    _ = _ := by
      rw [hu, hv, hm, Semiring.pow_add, pot_dobro, CommSemiring.mul_pow, CommSemiring.mul_pow]
      change U^i * (δ^j*V₁^j) * ((δ^2)^k*V₂^k) * B^l =
        δ^j*(δ^2)^k * (U^i * V₁^j * V₂^k * B^l)
      grind

theorem sem_denominador {U B δ V₁ V₂ : K}
    (hu : U*B = δ*V₁) (hv : U*B^2 = δ^2*V₂) {r s : Nat} (hs : s ≤ 2*r) :
    U^r*B^s = δ^s * resto U B V₁ V₂ r s := by
  rw [potencias hu hv, Nat.min_eq_left hs]

theorem unidade {U B δ V₁ V₂ v : K}
    (hu : U*B = δ*V₁) (hv : U*B^2 = δ^2*V₂) (hinv : δ*v=1)
    {r s : Nat} (hs : s ≤ 2*r) :
    U^r*(B*v)^s = resto U B V₁ V₂ r s := by
  rw [CommSemiring.mul_pow, ← Semiring.mul_assoc, sem_denominador hu hv hs,
    Semiring.mul_assoc, CommSemiring.mul_left_comm, ← CommSemiring.mul_pow,
    hinv, Semiring.one_pow, Semiring.mul_one]

end Identidades

/-- Contraexemplo polinomial com parâmetro t. Os dois cofatores
4t−3 e −2(t−1)² são não nulos em t=0 sobre os racionais. -/
theorem familia {K : Type} [CommRing K] (t : K) :
    let a₂ := 4-5*t
    let a₄ := 4*t^2-3*t-2
    let y₂ := t-1
    let y₃ := 2-2*t
    let U := 2*(y₂+1)+t*a₄
    let B := t*(y₃+1)+(y₂-1)
    curva 0 a₂ 0 a₄ 1 0 1 ∧ curva 0 a₂ 0 a₄ 1 t y₂ ∧
      curva 0 a₂ 0 a₄ 1 1 y₃ ∧ U=t^2*(4*t-3) ∧ B=(-2)*(t-1)^2 := by
  unfold curva
  grind

/-- Divisibilidade entre todos os anéis comutativos para três pontos
satisfazendo a equação de Weierstrass. A testemunha pode depender dos dados. -/
def Sempre (r s : Nat) : Prop :=
  ∀ (K : Type) [CommRing K] (a₁ a₂ a₃ a₄ a₆ x₁ x₂ x₃ y₁ y₂ y₃ : K),
    curva a₁ a₂ a₃ a₄ a₆ x₁ y₁ → curva a₁ a₂ a₃ a₄ a₆ x₂ y₂ →
    curva a₁ a₂ a₃ a₄ a₆ x₃ y₃ →
    let δ := x₂-x₁
    let Z := 2*y₁+a₁*x₁+a₃
    let A := 3*x₁^2+2*a₂*x₁+a₄-a₁*y₁
    let U := Z*(y₂+y₁+a₁*x₂+a₃)+δ*A
    let B := δ*(y₃+y₁+a₁*x₃+a₃)+(x₃-x₁)*(y₂-y₁)
    ∃ R : K, U^r*B^s = δ^s*R

/-- Em t=5 temos δ=5, U=425=5²·17 e B=−32. A divisibilidade
pelo excesso de potências de 5 falha já nos inteiros. -/
theorem cinco {r s : Nat} (h : (5 : Int)^s ∣ 425^r*(-32)^s) : s ≤ 2*r := by
  have h' := Int.natAbs_dvd_natAbs.mpr h
  rw [Int.natAbs_pow, Int.natAbs_mul, Int.natAbs_pow, Int.natAbs_pow] at h'
  change 5^s ∣ 425^r*32^s at h'
  rw [show (425 : Nat)=5^2*17 from by decide, Nat.mul_pow, ← Nat.pow_mul,
    Nat.mul_assoc] at h'
  have hcop : Nat.Coprime (5^s) (17^r*32^s) :=
    Nat.Coprime.mul_right (Nat.Coprime.pow _ _ (by decide : Nat.Coprime 5 17))
      (Nat.Coprime.pow _ _ (by decide : Nat.Coprime 5 32))
  exact (Nat.pow_dvd_pow_iff_le_right (by decide : 1 < 5)).mp
    (hcop.dvd_of_dvd_mul_right h')

/-- O limiar é ótimo para uma afirmação universal. Em anéis
ou pontos escolhidos pode haver cancelamento adicional. -/
theorem limiar (r s : Nat) : Sempre r s ↔ s ≤ 2*r := by
  constructor
  · intro h
    have h' := h Int 0 (-21) 0 83 1 0 5 1 1 4 (-8)
      (by unfold curva; decide) (by unfold curva; decide) (by unfold curva; decide)
    obtain ⟨R,hR⟩ := h'
    apply cinco
    exact ⟨R,hR⟩
  · intro hs K _ a₁ a₂ a₃ a₄ a₆ x₁ x₂ x₃ y₁ y₂ y₃ h₁ h₂ _
    obtain ⟨hu,hv⟩ := weierstrass h₁ h₂ (x₃-x₁) (y₃+y₁+a₁*x₃+a₃)
    exact ⟨_,sem_denominador hu hv hs⟩

end Potencias

#print axioms Potencias.dupla
#print axioms Potencias.polarizada
#print axioms Potencias.lista
#print axioms Potencias.weierstrass
#print axioms Potencias.antidiagonal
#print axioms Potencias.potencias
#print axioms Potencias.sem_denominador
#print axioms Potencias.unidade
#print axioms Potencias.familia
#print axioms Potencias.cinco
#print axioms Potencias.limiar
