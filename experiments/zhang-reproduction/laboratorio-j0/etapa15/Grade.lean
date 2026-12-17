import Std

/-! Kiltz v1, §15.1. Critério de identidade após exclusão de pontos.
    As hipóteses são os dois graus totais, a existência de um valor não
    nulo de Δ e uma grade de elementos distintos num domínio. -/
namespace Grade
open Lean.Grind
variable {R I : Type} [CommRing R]

def Dominio (R : Type) [CommRing R] : Prop :=
  ∀ a b : R, a*b = 0 → a = 0 ∨ b = 0

-- Grau superior em uma variável. O quociente da diferença pelo fator
-- linear tem grau um a menos. A definição não usa divisão no anel.
def Grau : Nat → (R → R) → Prop
  | 0, f => ∀ x y, f x = f y
  | n+1, f => ∀ a, ∃ q, Grau n q ∧ ∀ x, f x = f a + (x-a)*q x

theorem constante (d : Nat) (a : R) : Grau d (fun _ => a) := by
  induction d generalizing a with
  | zero => exact fun _ _ => rfl
  | succ d ih =>
    rw [Grau]
    intro b
    exact ⟨_, ih 0, fun _ => by grind⟩

theorem soma {d : Nat} {f g : R → R} (hf : Grau d f) (hg : Grau d g) :
    Grau d (fun x => f x + g x) := by
  induction d generalizing f g with
  | zero =>
    simp only [Grau] at *
    intro x y
    rw [hf x y, hg x y]
  | succ d ih =>
    simp only [Grau] at hf hg ⊢
    intro a
    obtain ⟨u, hu, eu⟩ := hf a
    obtain ⟨v, hv, ev⟩ := hg a
    refine ⟨_, ih hu hv, ?_⟩
    intro x
    have := eu x
    have := ev x
    grind

-- Construção de Horner. Toda expressão c + x*q(x) é admitida.
theorem horner {d : Nat} {f : R → R} (hf : Grau d f) (c : R) :
    Grau (d+1) (fun x => c + x*f x) := by
  induction d generalizing f c with
  | zero =>
    rw [Grau] at hf
    change Grau (Nat.succ 0) _
    rw [Grau]
    intro a
    refine ⟨_, constante 0 (f a), ?_⟩
    intro x
    have := hf x a
    grind
  | succ d ih =>
    rw [Grau] at hf ⊢
    intro a
    obtain ⟨q,hq,eq⟩ := hf a
    refine ⟨_, ih hq (f a), ?_⟩
    intro x
    have := eq x
    grind

-- Impossível cobrir mais de d+e nós distintos com as raízes de dois
-- polinômios não nulos de graus limitados por d e por e.
theorem cobertura (dom : Dominio R) (s : List R) (hs : s.Nodup)
    (d e : Nat) (f g : R → R) (hf : Grau d f) (hg : Grau e g)
    (u v : R) (fu : f u ≠ 0) (gv : g v ≠ 0)
    (hz : ∀ x ∈ s, f x = 0 ∨ g x = 0) : s.length ≤ d+e := by
  induction s generalizing d e f g with
  | nil => simp
  | cons a t ih =>
    obtain ⟨ha, ht⟩ := List.nodup_cons.mp hs
    have htail (x) (hx : x ∈ t) := hz x (List.mem_cons_of_mem a hx)
    have diff (x) (hx : x ∈ t) : x-a ≠ 0 := by
      have h : x ≠ a := by intro eq; exact ha (eq ▸ hx)
      grind
    rcases hz a (by simp) with fa | ga
    · cases d with
      | zero =>
        rw [Grau] at hf
        exact False.elim (fu ((hf u a).trans fa))
      | succ d =>
        rw [Grau] at hf
        obtain ⟨q,hq,eq⟩ := hf a
        have qu : q u ≠ 0 := by intro h; have := eq u; grind
        have ht' (x) (hx : x ∈ t) : q x = 0 ∨ g x = 0 := by
          rcases htail x hx with h | h
          · have z : (x-a)*q x = 0 := by have := eq x; grind
            exact .inl ((dom _ _ z).resolve_left (diff x hx))
          · exact .inr h
        have := ih ht d e q g hq hg qu gv ht'
        simp only [List.length_cons]
        omega
    · cases e with
      | zero =>
        rw [Grau] at hg
        exact False.elim (gv ((hg v a).trans ga))
      | succ e =>
        rw [Grau] at hg
        obtain ⟨q,hq,eq⟩ := hg a
        have qv : q v ≠ 0 := by intro h; have := eq v; grind
        have ht' (x) (hx : x ∈ t) : f x = 0 ∨ q x = 0 := by
          rcases htail x hx with h | h
          · exact .inl h
          · have z : (x-a)*q x = 0 := by have := eq x; grind
            exact .inr ((dom _ _ z).resolve_left (diff x hx))
        have := ih ht d e f q hf hq fu qv ht'
        simp only [List.length_cons]
        omega

-- Uma restrição a qualquer reta afim preserva a cota de grau total.
def Linhas (d : Nat) (F : (I → R) → R) : Prop :=
  ∀ u v : I → R, Grau d (fun t => F (fun i => u i + t*v i))

variable {F G : (I → R) → R} {d e : Nat}

-- Uma coordenada de cada vez. A lista pode conter qualquer número finito
-- de índices. Fora dela a hipótese inicial já exige a cobertura.
theorem estender (dom : Dominio R) (s : List R) (hs : s.Nodup)
    (h : d+e < s.length) (hf : Linhas d F) (hg : Linhas e G)
    (coords : List I) (hc : coords.Nodup)
    (hz : ∀ x, (∀ i ∈ coords, x i ∈ s) → F x = 0 ∨ G x = 0) :
    ∀ x, F x = 0 ∨ G x = 0 := by
  classical
  induction coords with
  | nil => exact fun x => hz x (by simp)
  | cons i js ih =>
    obtain ⟨hi,hjs⟩ := List.nodup_cons.mp hc
    apply ih hjs
    intro x hx
    let u := fun j => if j = i then (0:R) else x j
    let v := fun j => if j = i then (1:R) else 0
    let l := fun t j => u j + t*v j
    have he : l (x i) = x := by
      funext j
      by_cases a : j = i <;> simp only [l,u,v] <;> split <;> grind
    have hl (t : R) (ht : t ∈ s) : F (l t) = 0 ∨ G (l t) = 0 := by
      apply hz (l t)
      intro j hj
      rcases List.mem_cons.mp hj with eq | hj
      · subst j
        have : l t i = t := by simp only [l,u,v]; grind
        rwa [this]
      · have ne : j ≠ i := fun eq => hi (eq ▸ hj)
        have : l t j = x j := by simp only [l,u,v,if_neg ne]; grind
        rw [this]
        exact hx j hj
    by_cases fx : F x = 0
    · exact .inl fx
    by_cases gx : G x = 0
    · exact .inr gx
    have b := cobertura dom s hs d e (fun t => F (l t)) (fun t => G (l t))
      (hf u v) (hg u v) (x i) (x i) (by simpa only [he] using fx) (by simpa only [he] using gx) hl
    omega

-- F é a diferença após limpar denominadores. G representa Δ.
-- A conclusão também vale nos pontos descartados, onde G se anula.
theorem exclusao (dom : Dominio R) (s : List R) (hs : s.Nodup)
    (h : d+e < s.length) (hf : Linhas d F) (hg : Linhas e G)
    (coords : List I) (hc : coords.Nodup) (w : I → R) (hw : G w ≠ 0)
    (hz : ∀ x, (∀ i ∈ coords, x i ∈ s) → G x ≠ 0 → F x = 0) :
    ∀ x, F x = 0 := by
  have all := estender dom s hs h hf hg coords hc (by
    intro x hx
    by_cases b : G x = 0
    · exact .inr b
    · exact .inl (hz x hx b))
  intro x
  let v := fun i => w i - x i
  let l := fun t i => x i + t*v i
  have ha : l 0 = x := by funext i; simp only [l]; grind
  have hb : l 1 = w := by funext i; simp only [l, v]; grind
  apply Classical.byContradiction
  intro ne
  have b := cobertura dom s hs d e (fun t => F (l t)) (fun t => G (l t))
    (hf x v) (hg x v) 0 1 (by simpa only [ha] using ne) (by simpa only [hb] using hw)
    (fun t _ => all (l t))
  omega

-- À igualdade d+e = 2, uma reta com os nós 0 e 1 não basta.
-- O único nó admitido é 0. Mesmo lá Δ é não nulo.
theorem igualdade :
    (∀ x ∈ ([0,1] : List Int), 1-x ≠ 0 → x = 0) ∧
    (1-(0:Int) ≠ 0) ∧ (2 : Int) ≠ 0 := by
  simp
  <;> omega
end Grade

#print axioms Grade.constante
#print axioms Grade.soma
#print axioms Grade.horner
#print axioms Grade.cobertura
#print axioms Grade.estender
#print axioms Grade.exclusao
#print axioms Grade.igualdade
