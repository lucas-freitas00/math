import Std

/-! Fórmulas externas para o número de produtos em duas rotas do ensaio.
h indica a potência r = 2^h e b indica os produtos de uma inversão.
A prova é sobre o modelo, sem uma semântica para o programa C++. -/
namespace Limiar

def pares (K : Nat) := (K+1)*(K+2)/2

def reduzida (h b K : Nat) :=
  10*b + 86 + 96*(K+1) + (45+8*h)*pares K

def delta (h b : Nat) :=
  11*b + 73 + h + 72*(10*2^h + 1) + (37+8*h)*pares (10*2^h)

theorem monotona (h b x y : Nat) (hxy : x ≤ y) :
    reduzida h b x ≤ reduzida h b y := by
  have hab : pares x ≤ pares y :=
    Nat.div_le_div_right (Nat.mul_le_mul (by omega) (by omega))
  unfold reduzida
  exact Nat.add_le_add (by omega) (Nat.mul_le_mul_left _ hab)

def janela (h k : Nat) : Prop :=
  reduzida h 18 k < delta h 18 ∧ delta h 47 < reduzida h 47 (k+1)

theorem fronteiras :
    janela 0 8 ∧ janela 1 18 ∧ janela 2 36 ∧
    janela 3 74 ∧ janela 4 151 ∧ janela 5 304 := by
  unfold janela
  decide

theorem lados (h k b K : Nat) (p : janela h k) (l : 18 ≤ b) (u : b ≤ 47) :
    (K ≤ k → reduzida h b K < delta h b) ∧
    (k < K → delta h b < reduzida h b K) := by
  obtain ⟨a, z⟩ := p
  constructor
  · intro q
    apply Nat.lt_of_le_of_lt (monotona h b K k q)
    unfold reduzida delta at a ⊢
    omega
  · intro q
    apply Nat.lt_of_lt_of_le _ (monotona h b (k+1) K q)
    unfold reduzida delta at z ⊢
    omega

theorem criterio (h k b K : Nat) (p : janela h k) (l : 18 ≤ b) (u : b ≤ 47) :
    reduzida h b K < delta h b ↔ K ≤ k := by
  obtain ⟨a, z⟩ := lados h k b K p l u
  exact ⟨fun t => Nat.le_of_not_lt (fun e => Nat.lt_asymm t (z e)), a⟩

end Limiar

#print axioms Limiar.monotona
#print axioms Limiar.fronteiras
#print axioms Limiar.lados
#print axioms Limiar.criterio
