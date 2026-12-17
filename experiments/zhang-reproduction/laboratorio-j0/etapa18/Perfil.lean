import Std

/-! Contabilidade dos expoentes de majorantes. As variáveis são sequências de
    inteiros não negativos. Nenhuma função recebe dados de uma curva. -/
namespace Perfil

abbrev Seq := Nat → Nat

-- Para toda precisão 1/k, k*A ≤ X a partir de certo índice.
def Menor (X A : Seq) : Prop :=
  ∀ k : Nat, ∃ i, ∀ n ≥ i, k * A n ≤ X n

-- Expoente E ≤ (p/q + 1/k) X, para cada k positivo e n bastante grande.
-- A forma sem denominadores permite trabalhar apenas com Nat.
def Teto (X E : Seq) (p q : Nat) : Prop :=
  ∀ k : Nat, ∃ i, ∀ n ≥ i, k * q * E n ≤ (k * p + q) * X n

theorem soma {X A B : Seq} (ha : Menor X A) (hb : Menor X B) :
    Menor X (fun n => A n + B n) := by
  intro k
  obtain ⟨i, hi⟩ := ha (2*k)
  obtain ⟨j, hj⟩ := hb (2*k)
  refine ⟨max i j, ?_⟩
  intro n hn
  have u := hi n (by omega)
  have v := hj n (by omega)
  rw [Nat.mul_assoc] at u v
  rw [Nat.mul_add]
  omega

theorem multiplo {X A : Seq} (ha : Menor X A) (r : Nat) :
    Menor X (fun n => r * A n) := by
  intro k
  obtain ⟨i, h⟩ := ha (k*r)
  exact ⟨i, fun n hn => by rw [← Nat.mul_assoc]; exact h n hn⟩

theorem mais {X A B : Seq} {p q : Nat} (hb : Menor X B) (ha : Teto X A p q) :
    Teto X (fun n => A n + B n) p q := by
  intro k
  obtain ⟨i, hi⟩ := ha (2*k)
  obtain ⟨j, hj⟩ := hb (2*k)
  refine ⟨max i j, ?_⟩
  intro n hn
  have u := hi n (by omega)
  have v := Nat.mul_le_mul_left q (hj n (by omega))
  have h1 : 2*(k*q*A n) ≤ 2*(k*p*X n)+q*X n := by
    rw [Nat.add_mul] at u
    simpa only [Nat.mul_assoc] using u
  have h2 : 2*(k*q*B n) ≤ q*X n := by
    rw [show 2*(k*q*B n) = q*(2*k*B n) by
      simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]]
    exact v
  rw [Nat.mul_add, Nat.add_mul]
  omega

theorem menor_teto {X A B : Seq} {p q : Nat}
    (hab : ∀ n, A n ≤ B n) (hb : Teto X B p q) : Teto X A p q := by
  intro k
  obtain ⟨i,h⟩ := hb k
  exact ⟨i,fun n hn => Nat.le_trans (Nat.mul_le_mul_left _ (hab n)) (h n hn)⟩

-- Modificações em ambos os sentidos. Cada uma tem seu próprio termo menor.
theorem equivalencia {X E F U V : Seq} (p q : Nat) (_hq : 0 < q)
    (hu : Menor X U) (hv : Menor X V)
    (h1 : ∀ n, F n ≤ E n + U n) (h2 : ∀ n, E n ≤ F n + V n) :
    Teto X E p q ↔ Teto X F p q :=
  ⟨fun h => menor_teto h1 (mais hu h), fun h => menor_teto h2 (mais hv h)⟩

-- Contagem finita da composição T+D(T+D²). São majorantes, com o mesmo
-- D escolhido grande o suficiente para cobrir os limites de cada ocorrência.
theorem composicao (T D : Nat) (ht : 1 ≤ T) (hd : 1 ≤ D) :
    T ≤ T + D*(T+D^2) ∧ T + D*(T+D^2) ≤ 3*T*D^3 := by
  have d3 : D ≤ D^3 := by
    calc
      D = D*1 := by simp
      _ ≤ D*(D*D) := Nat.mul_le_mul_left _ (Nat.mul_pos hd hd)
      _ = D^3 := by simp [Nat.pow_succ, Nat.mul_assoc]
  have u := Nat.mul_le_mul_left T d3
  have v : T ≤ T*D := Nat.le_mul_of_pos_right _ hd
  have w : D^3 ≤ T*D^3 := Nat.le_mul_of_pos_left _ ht
  rw [Nat.mul_add D, Nat.mul_comm D T, Nat.mul_comm D (D^2), ← Nat.pow_succ,
      show Nat.succ 2 = 3 by rfl, Nat.mul_assoc 3 T]
  omega

theorem binario (a b : Nat) :
    2^a + 2^b * (2^a + (2^b)^2) ≤ 2^(a + 3*b + 2) := by
  have h := (composicao (2^a) (2^b) (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide))).2
  apply Nat.le_trans h
  rw [Nat.pow_add, Nat.pow_add, Nat.mul_comm 3 b, Nat.pow_mul, Nat.mul_assoc 3,
      Nat.mul_comm _ (2^2)]
  exact Nat.mul_le_mul_right _ (show 3 ≤ 2^2 by decide)

-- Se X tende ao infinito e b é desprezível, os dois expoentes certificados
-- a e a + 3b + 2 admitem exatamente os mesmos tetos racionais.
theorem mesmo_perfil {X a b : Seq} (p q : Nat) (hq : 0 < q)
    (hx : ∀ k : Nat, ∃ i, ∀ n ≥ i, k ≤ X n) (hb : Menor X b) :
    Teto X a p q ↔ Teto X (fun n => a n + 3*b n + 2) p q := by
  have dois : Menor X (fun _ => 2) := fun k => hx (k*2)
  have resto := soma (multiplo hb 3) dois
  exact equivalencia p q hq resto resto (fun _ => by omega) (fun _ => by omega)

-- Ter apenas um teto comum é mais fraco. Os expoentes X e 2X cabem no
-- mesmo teto 2, mas só o primeiro admite o teto 1 quando X é sempre positivo.
theorem teto_comum (X : Seq) (pos : ∀ n, 0 < X n) :
    Teto X X 1 1 ∧ Teto X X 2 1 ∧ Teto X (fun n => 2 * X n) 2 1 ∧
      ¬Teto X (fun n => 2 * X n) 1 1 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro k
    refine ⟨0,fun n _ => ?_⟩
    exact Nat.mul_le_mul_right _ (by omega)
  · intro k
    refine ⟨0,fun n _ => ?_⟩
    exact Nat.mul_le_mul_right _ (by omega)
  · intro k
    refine ⟨0,fun n _ => ?_⟩
    rw [← Nat.mul_assoc]
    exact Nat.mul_le_mul_right _ (by omega)
  · intro h
    obtain ⟨i, hi⟩ := h 2
    have v := hi i (by omega)
    have hx := pos i
    change 2 * (2 * X i) ≤ 3 * X i at v
    omega

-- O painel da etapa 13 tem N≥L=K+1 e geração N(N-1)M.
-- Mesmo zerando o restante, uma substituição com custo ≥ C satisfaz
-- (N−1) T ≤ 2N C. Não se supõe que essa substituição exista.
theorem piso_comum (L N M C R : Nat) (hn : 2 ≤ N) (hl : L ≤ N)
    (hc : N*(N-1)*M ≤ C) :
    (N-1)*(C + (N+1)*L*M) ≤ 2*N*(C+R) := by
  have h : (N-1)*(N+1)*L*M ≤ (N+1)*C := by
    calc
      _ = (N+1)*(L*(N-1)*M) := by
        simp only [Nat.mul_comm, Nat.mul_left_comm]
      _ ≤ (N+1)*C := Nat.mul_le_mul_left _ (Nat.le_trans
        (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hl)) hc)
  calc
    _ = (N-1)*C + (N-1)*(N+1)*L*M := by rw [Nat.mul_add]; simp only [Nat.mul_assoc]
    _ ≤ (N-1)*C + (N+1)*C := Nat.add_le_add_left h _
    _ = 2*N*C := by rw [← Nat.add_mul, show N-1+(N+1)=2*N by omega]
    _ ≤ _ := Nat.mul_le_mul_left _ (Nat.le_add_right _ _)

theorem sem_dez (L N M C R : Nat) (hn : 2 ≤ N) (hl : L ≤ N)
    (hc : N*(N-1)*M ≤ C) (pos : 0 < C) :
    C + (N+1)*L*M < 10*(C+R) := by
  have h1 := piso_comum L N M C R hn hl hc
  have h2 := Nat.mul_lt_mul_of_pos_right (show 2*N < (N-1)*10 by omega)
    (show 0 < C+R by omega)
  rw [Nat.mul_assoc (N-1) 10] at h2
  exact Nat.lt_of_mul_lt_mul_left (Nat.lt_of_le_of_lt h1 h2)

end Perfil
#print axioms Perfil.soma
#print axioms Perfil.multiplo
#print axioms Perfil.mais
#print axioms Perfil.menor_teto
#print axioms Perfil.equivalencia
#print axioms Perfil.composicao
#print axioms Perfil.binario
#print axioms Perfil.mesmo_perfil
#print axioms Perfil.teto_comum
#print axioms Perfil.piso_comum
#print axioms Perfil.sem_dez
