import Std

/-! Kiltz v1, §§18–19. A entrada da identidade de reindexação é uma tabela
    arbitrária no mesmo referencial. A descida e a existência desse referencial
    são hipóteses externas. Só usamos aritmética de índices e somas finitas. -/
namespace Composicao
open Lean.Grind

abbrev Ind (r : Nat) := Fin (2*r+1)

def dobro {r : Nat} (x : Ind r) : Ind r :=
  if h : 2*x.val < 2*r+1 then ⟨2*x.val,h⟩ else ⟨2*x.val-(2*r+1),by omega⟩

def metade {r : Nat} (x : Ind r) : Ind r :=
  if x.val % 2 = 0 then ⟨x.val / 2, by omega⟩
  else ⟨(x.val + (2*r+1)) / 2, by omega⟩

theorem modulo {r : Nat} (x : Ind r) : (dobro x).val = (2*x.val) % (2*r+1) := by
  unfold dobro
  split
  · rw [Nat.mod_eq_of_lt (by omega)]
  · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]

theorem ida {r : Nat} (x : Ind r) : metade (dobro x) = x := by
  apply Fin.ext
  unfold metade dobro
  split <;> split <;> simp only at * <;> omega

theorem volta {r : Nat} (x : Ind r) : dobro (metade x) = x := by
  apply Fin.ext
  by_cases h : x.val % 2 = 0
  · simp only [metade, if_pos h, dobro]
    split <;> simp only <;> omega
  · simp only [metade, if_neg h, dobro]
    split <;> simp only <;> omega

private theorem unico {n : Nat} (x : Fin n) (l : List (Fin n))
    (h : l.Nodup) (hm : x ∈ l) : l.count x = 1 := by
  induction l with
  | nil => simp at hm
  | cons y ys ih =>
    obtain ⟨hne,hn⟩ := List.nodup_cons.mp h
    by_cases he : y = x
    · subst y
      rw [List.count_cons_self, List.count_eq_zero_of_not_mem hne]
    · rw [List.count_cons_of_ne he]
      exact ih hn ((List.mem_cons.mp hm).resolve_left (Ne.symm he))

private theorem sem_repeticao (r : Nat) : (List.finRange (2*r+1)).Nodup := by
    apply List.pairwise_iff_getElem.mpr
    intro i j hi hj hij
    simp only [List.getElem_finRange]
    intro hab
    have : i = j := congrArg Fin.val hab
    omega

theorem permuta (r : Nat) :
    ((List.finRange (2*r+1)).map dobro).Perm (List.finRange (2*r+1)) := by
  have hn := sem_repeticao r
  have hn' : ((List.finRange (2*r+1)).map dobro).Nodup := by
    apply List.pairwise_map.mpr
    exact List.Pairwise.imp (fun h eq => h (by simpa only [ida] using congrArg metade eq)) hn
  apply List.perm_iff_count.mpr
  intro x
  rw [unico x _ hn (List.mem_finRange x), unico x _ hn']
  exact List.mem_map.mpr ⟨metade x, List.mem_finRange _, volta x⟩

variable {R : Type} [CommRing R] {r : Nat}

private theorem soma_perm {s t : List R} (e : s.Perm t) : s.sum = t.sum := by
  induction e with
  | nil => rfl
  | cons _ _ ih => simp only [List.sum_cons, ih]
  | swap => simp only [List.sum_cons]; grind
  | trans _ _ h k => exact h.trans k

def soma (f : Ind r → R) : R := ((List.finRange (2*r+1)).map f).sum

theorem soma_dobro (f : Ind r → R) : soma (fun i => f (dobro i)) = soma f := by
  have h := soma_perm ((permuta r).map f)
  rw [List.map_map] at h
  exact h

-- O rótulo externo pode ser um vetor. D é sua duplicação.
def interna {A : Type} (D : A → A) (H : A → Ind r → Ind r → R) (a : A) (k : Ind r) :=
  soma fun j => H (D a) (dobro j) (dobro k)

theorem duas_somas {A : Type} (D : A → A) (H : A → Ind r → Ind r → R) (a : A) :
    soma (fun k => interna D H (D a) (dobro k)) =
    soma (fun k => soma (fun j => H (D (D a)) j k)) := by
  let f := fun k => soma (fun j => H (D (D a)) j k)
  have h (k : Ind r) : interna D H (D a) (dobro k) = f (dobro (dobro k)) :=
    soma_dobro (fun j => H (D (D a)) j (dobro (dobro k)))
  simp only [h]
  exact (soma_dobro (fun k => f (dobro k))).trans (soma_dobro f)

-- Contagem formal de expoentes de (18.3) e (19.5), inclusive índices negativos.
theorem expoentes (k a : Int) :
    (2*k) + (2*k)*(2*k-1) = 4*k^2 ∧ (2*k)*(2*a) = 4*k*a := by grind

private theorem atomo (l : List (Ind r)) (hl : l.Nodup) (i : Ind r) (a : R) :
    (l.map (fun k => if k=i then a else 0)).sum = if i ∈ l then a else 0 := by
  induction l with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hx, hs⟩ := List.nodup_cons.mp hl
    simp only [List.map_cons, List.sum_cons, ih hs, List.mem_cons]
    by_cases eq : x = i
    · subst x
      simp only [hx, or_false, if_false]
      grind
    · simp only [eq, Ne.symm eq, false_or, if_false]
      grind

private theorem par (w : Ind r → R) (i j : Ind r) :
    soma (fun k => w k * ((if k=i then 1 else 0) - (if k=j then 1 else 0))) =
      w i - w j := by
  have par' (l : List (Ind r)) :
      (l.map (fun k => w k * ((if k=i then 1 else 0) - (if k=j then 1 else 0)))).sum =
      (l.map (fun k => if k=i then w i else 0)).sum -
      (l.map (fun k => if k=j then w j else 0)).sum := by
    induction l with
    | nil => simp only [List.map_nil, List.sum_nil]; grind
    | cons x xs ih =>
      simp only [List.map_cons, List.sum_cons, ih]
      split <;> split <;> grind
  unfold soma
  rw [par', atomo _ (sem_repeticao r), atomo _ (sem_repeticao r)]
  simp only [List.mem_finRange, if_true]

-- Todas as somas nulas continuam nulas se e somente se os multiplicadores
-- são constantes. Isso vale para erros residuais após o transporte ideal.
theorem preserva (w : Ind r → R) :
    (∀ f : Ind r → R, soma f = 0 → soma (fun k => w k * f k) = 0) ↔
    (∀ i j, w i = w j) := by
  constructor
  · intro h i j
    let f := fun k => ((if k=i then 1 else 0) - (if k=j then 1 else 0) : R)
    have hz : soma f = 0 := by
      have h1 := par (fun _ => (1:R)) i j
      simp only [Semiring.one_mul] at h1
      exact h1.trans (by grind)
    have b := h f hz
    unfold f at b
    rw [par] at b
    grind
  · intro h f hf
    let j : Ind r := ⟨0, by omega⟩
    have aux (l : List (Ind r)) :
        (l.map (fun k => w k * f k)).sum = w j * (l.map f).sum := by
      induction l with
      | nil => simp only [List.map_nil, List.sum_nil]; grind
      | cons x xs ih =>
        simp only [List.map_cons, List.sum_cons, ih]
        rw [h x j]
        grind
    exact (aux (List.finRange (2*r+1))).trans (show w j * soma f = 0 by rw [hf]; grind)

-- Se o referencial varia com a linha, o cancelamento pode desaparecer.
theorem escalas : (1 : Int) + (-1) + 0 = 0 ∧ 1 + 2*(-1 : Int) + 0 ≠ 0 := by decide

-- Uma divisão em Z. v é uma unidade módulo p^u, com inverso w.
theorem divisao (p v w t x y : Int) (u e : Nat) (hp : p ≠ 0)
    (hv : w*v = 1 + t*p^u)
    (h : p^(e+u) ∣ p^e*v*(x-y)) : p^u ∣ x-y := by
  rw [Int.pow_add, Int.mul_assoc] at h
  obtain ⟨b, hb⟩ := Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero hp) h
  refine ⟨w*b-t*(x-y), ?_⟩
  grind

-- Duas divisões no modelo inteiro. A hipótese h registra a congruência
-- antes da primeira divisão. O mesmo inverso serve nas duas precisões.
theorem duas_divisoes (p v w t x y : Int) (e : Nat) (hp : p ≠ 0)
    (hv : w*v = 1 + t*p^(e+1))
    (h : p^(1+2*e) ∣ p^e*v*(p^e*v*(x-y))) : p ∣ x-y := by
  rw [show 1+2*e = e+(e+1) by omega] at h
  have h1 := divisao p v w t (p^e*v*(x-y)) 0 (e+1) e hp hv (by simpa using h)
  rw [Int.sub_zero] at h1
  have hw : w*v = 1 + (t*p^e)*p^1 := by rw [Int.pow_add] at hv; grind
  have h2 := divisao p v w (t*p^e) x y 1 e hp hw h1
  simpa only [Int.pow_one] using h2

-- Se o peso é aplicado duas vezes, uma unidade a menos de precisão já
-- permite confundir 0 e 1. Aqui o peso é exatamente p^e.
theorem falta_um (p : Int) (e : Nat) (hp : 1 < p) :
    p^(2*e) ∣ p^e*(p^e*(1-0)) ∧ ¬p ∣ (1-0) := by
  constructor
  · rw [show 2*e = e+e by omega, Int.pow_add]
    simp
  · rw [Int.dvd_iff_emod_eq_zero, Int.emod_eq_of_lt (by omega) (by omega)]
    decide
end Composicao

#print axioms Composicao.modulo
#print axioms Composicao.ida
#print axioms Composicao.volta
#print axioms Composicao.permuta
#print axioms Composicao.soma_dobro
#print axioms Composicao.duas_somas
#print axioms Composicao.expoentes
#print axioms Composicao.preserva
#print axioms Composicao.escalas
#print axioms Composicao.divisao
#print axioms Composicao.duas_divisoes
#print axioms Composicao.falta_um
