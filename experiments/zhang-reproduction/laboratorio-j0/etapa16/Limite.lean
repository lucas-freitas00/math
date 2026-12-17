import Std

/-! Auditoria posterior de A5-C. Custos inteiros multiplicados por b.
    a/b é a fração da geração de amostras cobrada a ambas as rotas.
    l = K+1. A meta de ganho é g+2. O custo fixo c não inclui a geração. -/
namespace Limite
open Lean.Grind

def tabela (a b l n m c : Nat) :=
  a*n*(n-1)*m + b*(c+(n+1)*l*m)

def proj (a b l n m c : Nat) :=
  a*n*(n-1)*m + b*(c+n*(l+m))

theorem superior (a b l n m c g : Nat)
    (hb : 0 < b) (hl : 0 < l) (hn : l ≤ n) (h : b ≤ (g+1)*a) :
    tabela a b l n m c < (g+2)*proj a b l n m c := by
  obtain ⟨u,hu⟩ := Nat.exists_eq_add_of_le hn
  obtain ⟨v,hv⟩ := Nat.exists_eq_add_of_le h
  have h1 : (g+2)*proj a b l n m c =
      tabela a b l n m c + b*((g+1)*c+(g+2)*n*l) +
        m*(v*n*(n-1)+b*g*n+b*(n+1)*u) := by
    have zn : n-1+1 = n := by omega
    have aux := congrArg (fun z => m*z*n*(n-1)) hv
    have aux2 := congrArg (fun z => m*b*n*z) zn
    have aux3 := congrArg (fun z => m*b*(n+1)*z) hu
    unfold tabela proj
    grind
  have hp := Nat.mul_pos hb (Nat.add_pos_right (a := (g+1)*c)
    (Nat.mul_pos (Nat.mul_pos (show 0 < g+2 by omega) (show 0 < n by omega)) hl))
  rw [h1]
  omega

-- Abaixo do limiar a meta pode ser ultrapassada. Esta é uma família de
-- contagens abstratas, sem impor a disponibilidade dos tamanhos numa aplicação.
theorem testemunha (a b g : Nat) (h : (g+1)*a < b) (c : Nat → Nat) :
    ∃ n m, 2 ≤ n ∧ 0 < m ∧
      (g+2)*proj a b n n m (c n) < tabela a b n n m (c n) := by
  let n := b*g+2
  let w := b*((g+1)*c n+(g+2)*n*n)
  let m := w+1
  refine ⟨n, m, by unfold n; omega, by unfold m; omega, ?_⟩
  obtain ⟨v,hv⟩ := Nat.exists_eq_add_of_le (show (g+1)*a+1 ≤ b by omega)
  have eq : tabela a b n n m (c n) + w =
      (g+2)*proj a b n n m (c n) + m*n*(1+v*(n-1)) := by
    have hn : n-1 = b*g+1 := by unfold n; omega
    have zn : n-1+1 = n := by unfold n; omega
    have aux := congrArg (fun z => m*n*(n-1)*z) hv
    have aux2 := congrArg (fun z => m*b*n*z) zn
    have aux3 := congrArg (fun z => m*n*z) hn
    unfold tabela proj w
    grind
  have pos : w < m*n*(1+v*(n-1)) := by
    have h1 : 0 < n*(1+v*(n-1)) := Nat.mul_pos (by unfold n; omega) (by omega)
    rw [Nat.mul_assoc]
    exact Nat.le_trans (show w+1 ≤ m by omega) (Nat.le_mul_of_pos_right _ h1)
  omega

theorem dois (l n m c : Nat) (hl : 0 < l) (hn : l ≤ n) :
    tabela 1 1 l n m c < 2*proj 1 1 l n m c :=
  superior 1 1 l n m c 0 (by decide) hl hn (by decide)

theorem dez (a b l n m c : Nat) (hb : 0 < b) (hl : 0 < l) (hn : l ≤ n)
    (h : b ≤ 9*a) : tabela a b l n m c < 10*proj a b l n m c :=
  superior a b l n m c 8 hb hl hn h

end Limite
#print axioms Limite.superior
#print axioms Limite.testemunha
#print axioms Limite.dois
#print axioms Limite.dez
