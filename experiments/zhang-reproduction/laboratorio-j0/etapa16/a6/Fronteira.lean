import Std

namespace A6
open Lean.Grind

variable {K X : Type} [Field K]

-- Uma apresentação por Horner do grau total. O grau da nova variável
-- é no máximo k e o grau total é no máximo b+k. O último coeficiente é a.
structure Grau (X K : Type) [Field K] where
  p : Nat → (X → K) → Prop
  cte : ∀ d c, p d (fun _ => c)
  zero : ∀ {f}, p 0 f → ∃ c, f = fun _ => c
  sobe : ∀ {d f}, p d f → p (d+1) f
  soma : ∀ {d f g}, p d f → p d g → p d (fun x => f x + g x)
  prod : ∀ {d e f g}, p d f → p e g → p (d+e) (fun x => f x * g x)

variable {P : Grau X K} {b k d e : Nat} {F G : X × K → K} {a c : X → K}

def base (a : X → K) : X × K → K := fun z => a z.1
def hor (a : X → K) (f : X × K → K) : X × K → K := fun z => a z.1 + z.2*f z

inductive H (P : Grau X K) (b : Nat) : Nat → (X × K → K) → (X → K) → Prop
  | fim {a : X → K} (ha : P.p b a) : H P b 0 (base a) a
  | mais {k : Nat} {c : X → K} {F : X × K → K} {a : X → K} (hc : P.p (b+k+1) c) (hf : H P b k F a) : H P b (k+1) (hor c F) a

theorem H.topo (h : H P b k F a) : P.p b a := by
  induction h with
  | fim ha => exact ha
  | mais _ _ ih => exact ih

theorem H.soma (h : H P b k F a) (g : H P b k G c) :
    H P b k (fun z => F z + G z) (fun x => a x + c x) := by
  induction h generalizing G c with
  | fim ha =>
    cases g with
    | fim hc => exact .fim (P.soma ha hc)
  | @mais k u f a hu _ ih =>
    cases g with
    | @mais _ v g c hv hg =>
      have eq : (fun z => hor u f z + hor v g z) =
          hor (fun x => u x + v x) (fun z => f z + g z) := by
        funext z
        unfold hor
        grind
      rw [eq]
      exact .mais (P.soma hu hv) (ih hg)

theorem H.escala (h : H P b k F a) (g : P.p d c) :
    H P (d+b) k (fun z => c z.1 * F z) (fun x => c x * a x) := by
  induction h with
  | fim ha => exact .fim (P.prod g ha)
  | @mais k u f a hu _ ih =>
    have eq : (fun z => c z.1 * hor u f z) =
        hor (fun x => c x * u x) (fun z => c z.1 * f z) := by
      funext z
      unfold hor
      grind
    rw [eq]
    exact .mais (by simpa only [Nat.add_assoc] using P.prod g hu) ih

theorem H.sub (h : H P b k F a) (g : H P b k G c) :
    H P b k (fun z => F z - G z) (fun x => a x - c x) := by
  have t := g.escala (P.cte 0 (-1))
  rw [Nat.zero_add] at t
  have neg (x y : K) : x + -1*y = x-y := by grind
  simpa only [neg] using h.soma t

theorem H.sobe (h : H P b k F a) : H P (b+1) k F a := by
  induction h with
  | fim ha => exact .fim (P.sobe ha)
  | mais hu _ ih =>
    exact .mais (by rw [Nat.add_right_comm b 1]; exact P.sobe hu) ih

theorem H.alarga (h : H P (b+1) k F a) : H P b (k+1) F (fun _ => 0) := by
  induction h with
  | @fim a ha =>
    have he : base a = hor a (base (fun _ => 0)) := by
      funext z
      unfold hor base
      grind
    rw [he]
    exact .mais ha (.fim (P.cte b 0))
  | mais hu _ ih => exact .mais (by rw [← Nat.add_assoc, Nat.add_right_comm b _ 1]; exact hu) ih

theorem H.baixa (h : H P b (k+1) F a) (hz : ∀ x, a x = 0) :
    ∃ u, H P (b+1) k F u := by
  induction k generalizing F with
  | zero =>
    cases h with
    | @mais _ c g _ hc hg =>
      cases hg
      have he : hor c (base a) = base c := by
        funext z
        unfold hor base
        rw [hz]
        grind
      rw [he]
      exact ⟨_, .fim hc⟩
  | succ k ih =>
    cases h with
    | mais hc hg =>
      obtain ⟨u, hu⟩ := ih hg
      exact ⟨u, .mais (by rw [Nat.add_right_comm b 1]; exact hc) hu⟩

def estende (P : Grau X K) (d : Nat) (F : X × K → K) : Prop := ∃ a, H P 0 d F a

theorem H.inclui (h : H P b k F a) : estende P (b+k) F := by
  induction b generalizing k a with
  | zero => rw [Nat.zero_add]; exact ⟨a,h⟩
  | succ b ih =>
    rw [Nat.add_right_comm b 1 k, Nat.add_assoc]
    exact ih h.alarga

theorem estende.soma (h : estende P d F) (g : estende P d G) :
    estende P d (fun z => F z + G z) := by
  obtain ⟨_,h⟩ := h
  obtain ⟨_,g⟩ := g
  exact ⟨_,h.soma g⟩

theorem estende.prod (h : estende P d F) (g : estende P e G) :
    estende P (d+e) (fun z => F z * G z) := by
  obtain ⟨a,h⟩ := h
  obtain ⟨c,g⟩ := g
  induction h with
  | fim ha => exact ⟨_, by simpa only [Nat.zero_add,base] using g.escala ha⟩
  | @mais k u f a hu _ ih =>
    have h₁ := (g.escala hu).inclui
    rw [Nat.add_zero,Nat.zero_add,Nat.add_right_comm k 1 e] at h₁
    obtain ⟨b,hb⟩ := ih
    have h₂ : estende P (k+e+1) (fun z => z.2*(f z * G z)) := by
      have hh := H.mais (P.cte (0+(k+e)+1) 0) hb
      have ha (x : K) : 0+x = x := by grind
      unfold hor at hh
      exact ⟨b, by simpa only [ha] using hh⟩
    rw [Nat.add_right_comm k 1 e]
    simpa only [hor,Semiring.right_distrib,Semiring.mul_assoc] using h₁.soma h₂

def novo (P : Grau X K) : Grau (X × K) K where
  p := estende P
  cte d c := (H.fim (P.cte d c)).inclui
  zero := by
    rintro f ⟨a,h⟩
    cases h with
    | fim ha =>
      obtain ⟨c, rfl⟩ := P.zero ha
      exact ⟨c,rfl⟩
  sobe := by
    rintro d f ⟨a,h⟩
    exact ⟨_,h.sobe.alarga⟩
  soma := estende.soma
  prod := estende.prod

theorem H.desloca (h : H P b k F a) (n : Nat) :
    H P b (k+n) (fun z => F z * z.2^n) a := by
  induction n with
  | zero => simpa only [Semiring.pow_zero,Semiring.mul_one] using h
  | succ n ih =>
    have hh := H.mais (P.cte (b+(k+n)+1) 0) ih
    have eq : (fun z => F z * z.2^(n+1)) =
        hor (fun _ => 0) (fun z => F z * z.2^n) := by
      funext z
      unfold hor
      rw [Semiring.pow_succ]
      grind
    rw [eq]
    exact hh

-- O resto tem grau na variável final menor que o do divisor.
-- O quociente ainda respeita o grau total nas demais variáveis.
theorem divide {u : K} (hu : u ≠ 0) (g : H P 0 (e+1) G (fun _ => u))
    (f : H P b (e+1+d) F a) :
    ∃ Q R v, H P b d Q (fun x => a x * u⁻¹) ∧ H P (b+d+1) e R v ∧
      ∀ z, F z = G z * Q z + R z := by
  induction d generalizing b F a with
  | zero =>
    have hp := P.prod f.topo (P.cte 0 u⁻¹)
    obtain ⟨v,hv⟩ := (f.sub (g.escala hp)).baixa (by
      intro x
      have := Field.inv_mul_cancel hu
      grind)
    refine ⟨_,_,v,.fim hp,hv,?_⟩
    intro z
    unfold base
    grind
  | succ d ih =>
    have hp := P.prod f.topo (P.cte 0 u⁻¹)
    obtain ⟨v,hv⟩ := (f.sub ((g.desloca (d+1)).escala hp)).baixa (by
      intro x
      have := Field.inv_mul_cancel hu
      grind)
    obtain ⟨Q,R,w,hq,hr,he⟩ := ih hv
    have hh := (H.fim hp).desloca (d+1)
    rw [Nat.zero_add] at hh
    have hh := hh.soma hq.alarga
    simp only [Semiring.add_zero] at hh
    refine ⟨_,R,w,hh,by rw [← Nat.add_assoc,Nat.add_right_comm b d 1]; exact hr,?_⟩
    intro z
    have := he z
    unfold base
    grind

def produto : List K → K → K
  | [], _ => 1
  | t::s, y => (y-t)*produto s y

theorem produto_zero {s : List K} {y : K} (h : y ∈ s) : produto s y = 0 := by
  induction s with
  | nil => contradiction
  | cons t s ih =>
    rw [produto]
    rcases List.mem_cons.mp h with he | he
    · rw [he]
      grind
    · rw [ih he]
      grind

theorem monico (P : Grau X K) (s : List K) :
    H P 0 s.length (fun z => produto s z.2) (fun _ => 1) := by
  induction s with
  | nil => exact .fim (P.cte 0 1)
  | cons t s ih =>
    have hh := (ih.desloca 1).sub (ih.escala (P.cte 1 t)).alarga
    have eq : (fun z : X × K => produto (t::s) z.2) =
        fun z => produto s z.2 * z.2^1 - t*produto s z.2 := by
      funext z
      rw [produto, Semiring.pow_succ,Semiring.pow_zero]
      grind
    rw [eq]
    have sub0 : (1:K)-0 = 1 := by grind
    simpa only [sub0] using hh

-- Grau univariado com o coeficiente de ordem k explicitado.
def Linha : Nat → (K → K) → K → Prop
  | 0, f, a => ∀ t, f t = a
  | k+1, f, a => ∀ t, ∃ q, Linha k q a ∧ ∀ y, f y = f t + (y-t)*q y

theorem Linha.passo {f : K → K} {v : K} (h : Linha k f v) (u : K) :
    Linha (k+1) (fun t => u + t*f t) v := by
  induction k generalizing f u with
  | zero =>
    change ∀ t, f t = v at h
    change ∀ t, ∃ q, Linha 0 q v ∧ ∀ y, u+y*f y = (u+t*f t)+(y-t)*q y
    intro t
    refine ⟨f,h,?_⟩
    intro y
    have := h t
    have := h y
    grind
  | succ k ih =>
    rw [Linha] at h ⊢
    intro t
    obtain ⟨q,hq,eq⟩ := h t
    refine ⟨_,ih hq (f t),?_⟩
    intro y
    have := eq y
    grind

theorem H.linha (h : H P b k F a) (x : X) :
    Linha k (fun y => F (x,y)) (a x) := by
  induction h with
  | fim => exact fun _ => rfl
  | @mais _ u _ _ _ _ ih => exact ih.passo (u x)

theorem cancela {u v : K} (h : u ≠ 0) (z : u*v = 0) : v = 0 := by
  have := Field.inv_mul_cancel h
  grind

theorem Linha.raizes {f : K → K} {v : K} (h : Linha k f v) (hv : v ≠ 0)
    {s : List K} (hs : s.Nodup) (hz : ∀ t ∈ s, f t = 0) : s.length ≤ k := by
  induction s generalizing k f with
  | nil => simp
  | cons t s ih =>
    obtain ⟨ht,hs⟩ := List.nodup_cons.mp hs
    have z := hz t (by simp)
    cases k with
    | zero =>
      rw [Linha] at h
      exact False.elim (hv ((h t).symm.trans z))
    | succ k =>
      rw [Linha] at h
      obtain ⟨q,hq,eq⟩ := h t
      apply Nat.succ_le_succ
      refine ih hq hs ?_
      intro y hy
      have ne : y ≠ t := fun he => ht (he ▸ hy)
      have := eq y
      have := hz y (List.mem_cons_of_mem _ hy)
      exact cancela (u:=y-t) (by grind) (by grind)

-- Aqui zeros conta nós, e não multiplicidades de raízes.
open Classical in
noncomputable def zeros (l : List X) (f : X → K) :=
  l.countP (fun x => decide (f x = 0))

theorem Linha.cota {f : K → K} {v : K} (h : Linha k f v) (hv : v ≠ 0)
    {s : List K} (hs : s.Nodup) : zeros s f ≤ k := by
  classical
  unfold zeros
  rw [List.countP_eq_length_filter]
  exact h.raizes hv (List.filter_sublist.nodup hs) fun _ hy =>
    by simpa using (List.mem_filter.mp hy).2

theorem H.fixa (h : H P b k F a) (x : X) :
    H P b k (fun z => F (x,z.2)) (fun _ => a x) := by
  induction h with
  | @fim a _ => exact .fim (P.cte b (a x))
  | @mais k u _ _ _ _ ih => exact .mais (P.cte (b+k+1) (u x)) ih

theorem H.muitas (h : H P b k F a) (x : X) {s : List K} (hs : s.Nodup)
    (hz : k < zeros s (fun t => F (x,t))) : ∀ t, F (x,t) = 0 := by
  induction k generalizing F b a with
  | zero =>
    cases h with
    | fim ha =>
      by_cases eq : a x = 0
      · exact fun _ => eq
      · exact False.elim ((Nat.not_lt_of_le ((H.linha (H.fim ha) x).cota eq hs)) hz)
  | succ k ih =>
    have eq : a x = 0 := by
      apply Classical.byContradiction
      intro ne
      exact (Nat.not_lt_of_le ((h.linha x).cota ne hs)) hz
    obtain ⟨v,hv⟩ := (h.fixa x).baixa (fun _ => eq)
    exact ih (F := fun z => F (x,z.2)) hv (Nat.lt_trans (Nat.lt_succ_self k) hz)

variable {s : List K} {l : List X}

def cruz (l : List X) (s : List K) := l.flatMap fun x => s.map fun t => (x,t)

omit [Field K] in
theorem tam (l : List X) (s : List K) : (cruz l s).length = l.length * s.length := by
  induction l with
  | nil => simp [cruz]
  | cons x l ih =>
    change (s.map (fun t => (x,t)) ++ cruz l s).length = _
    rw [List.length_append,List.length_map,ih,List.length_cons,Nat.succ_mul,Nat.add_comm]

omit [Field K] in
theorem membros {z : X × K} : z ∈ cruz l s ↔ z.1 ∈ l ∧ z.2 ∈ s := by
  cases z
  simp [cruz]

theorem zeros_cons (x : X) (l : List X) (s : List K) (F : X × K → K) :
    zeros (cruz (x::l) s) F = zeros s (fun t => F (x,t)) + zeros (cruz l s) F := by
  unfold zeros
  rw [cruz,List.flatMap_cons,List.countP_append,List.countP_map]
  rfl

theorem zeros_mono {f g : X → K} (h : ∀ x ∈ l, f x = 0 → g x = 0) :
    zeros l f ≤ zeros l g := by
  apply List.countP_mono_left
  simpa using h

theorem fatias (h : H P b k F a) (hs : s.Nodup) (l : List X) :
    zeros (cruz l s) F + k * zeros l a ≤ k*l.length + s.length * zeros l a := by
  induction l with
  | nil => simp [cruz,zeros]
  | cons x l ih =>
    rw [zeros_cons,List.length_cons,Nat.mul_succ]
    classical
    have eq : zeros (x::l) a = zeros l a + if a x = 0 then 1 else 0 := by
      unfold zeros
      simp [List.countP_cons]
    rw [eq]
    by_cases hax : a x = 0
    · rw [if_pos hax,Nat.mul_succ,Nat.mul_succ]
      have he : zeros s (fun t => F (x,t)) ≤ s.length := List.countP_le_length
      omega
    · rw [if_neg hax,Nat.add_zero]
      have := (h.linha x).cota hax hs
      omega

theorem uniformes (h : H P b k F a) (hs : s.Nodup) (ha : ∀ x, a x ≠ 0) (l : List X) :
    zeros (cruz l s) F ≤ k*l.length ∧
    (zeros (cruz l s) F = k*l.length → ∀ x ∈ l, zeros s (fun t => F (x,t)) = k) := by
  induction l with
  | nil => simp [zeros,cruz]
  | cons x l ih =>
    rw [zeros_cons,List.length_cons,Nat.mul_succ]
    have := (h.linha x).cota (ha x) hs
    obtain ⟨bound,all⟩ := ih
    refine ⟨by omega, ?_⟩
    intro he y hy
    rcases List.mem_cons.mp hy with eq | hy
    · subst y
      omega
    · exact all (by omega) y hy

theorem H.efetivo (h : H P b k F a) (hn : ∃ z, F z ≠ 0) :
    ∃ i j u, i+j = b+k ∧ H P i j F u ∧ ∃ x, u x ≠ 0 := by
  induction k generalizing b a with
  | zero =>
    cases h with
    | @fim a ha =>
      obtain ⟨z,hz⟩ := hn
      exact ⟨b,0,a,rfl,.fim ha,z.1,hz⟩
  | succ k ih =>
    by_cases hx : ∃ x, a x ≠ 0
    · exact ⟨b,k+1,a,rfl,h,hx⟩
    obtain ⟨v,hv⟩ := h.baixa (by simpa using hx)
    obtain ⟨i,j,u,he,hu,hn⟩ := ih hv
    exact ⟨i,j,u,by omega,hu,hn⟩

def Oculto (P : Grau X K) (l : List X) (d : Nat) (g : X → K) : Prop :=
  ∃ f, P.p d f ∧ (∃ x, f x ≠ 0) ∧ ∀ x ∈ l, g x ≠ 0 → f x = 0

-- A divisão da função mônica da grade constrói o erro invisível.
theorem complemento {u : K} (hu : u ≠ 0) (hg : H P 0 (e+1) G (fun _ => u))
    (hs : s.Nodup) (ht : s.length = e+1+d) (hl : 0 < l.length)
    (hx : ∀ x ∈ l, zeros s (fun t => G (x,t)) = e+1) :
    Oculto (novo P) (cruz l s) d G := by
  have hm := monico P s
  rw [ht] at hm
  obtain ⟨Q,R,v,hq,hr,he⟩ := divide hu hg hm
  refine ⟨Q,⟨_,hq⟩,?_,?_⟩
  · obtain ⟨x,_⟩ := List.exists_mem_of_ne_nil l (List.length_pos_iff.mp hl)
    have h1 : (1:K)*u⁻¹ ≠ 0 := by
      have := Field.inv_mul_cancel hu
      have h0 : (0:K) ≠ 1 := Field.zero_ne_one
      grind
    have hz := (hq.linha x).cota h1 hs
    apply Classical.byContradiction
    intro no
    have all : zeros s (fun t => Q (x,t)) = s.length := by
      apply List.countP_eq_length.mpr
      intro t _
      simp only [decide_eq_true_eq]
      exact Classical.byContradiction (fun h => no ⟨(x,t),h⟩)
    omega
  · rintro ⟨x,t⟩ hz hn
    obtain ⟨xx,tt⟩ := membros.mp hz
    have h0 (y) (hy : y ∈ s) : G (x,y) = 0 → R (x,y) = 0 := by
      intro hy'
      have h := he (x,y)
      simp only [produto_zero hy,hy',Semiring.zero_mul] at h
      grind
    have nh := zeros_mono h0
    rw [hx x xx] at nh
    have ht' := hr.muitas x hs nh t
    have h := he (x,t)
    change t ∈ s at tt
    rw [show (x,t).2 = t from rfl,produto_zero tt,ht'] at h
    exact cancela hn (by grind)

-- Perda k vezes o número de zeros do coeficiente dominante.
-- Se a cota satura, a variável está ausente ou tem grau total e.
theorem rigidez {n t z w : Nat} (hn : 0 < n)
    (h : z + k*w ≤ k*n + t*w) (h' : t*w ≤ b*n) :
    z ≤ (b+k)*n ∧ (z = (b+k)*n → t*w = b*n ∧ (k = 0 ∨ b = 0)) := by
  rw [Nat.add_mul]
  refine ⟨by omega,?_⟩
  intro he
  refine ⟨by omega,?_⟩
  by_cases hk : k = 0
  · exact .inl hk
  right
  have hw : w = 0 := Nat.eq_zero_of_le_zero
    (Nat.le_of_mul_le_mul_left (by rw [Nat.mul_zero]; omega) (Nat.pos_of_ne_zero hk))
  subst w
  simp only [Nat.mul_zero] at h h'
  exact Nat.mul_right_cancel hn (by rw [Nat.zero_mul]; omega)

def Perfil (P : Grau X K) (l : List X) (t : Nat) : Prop :=
  ∀ e g, e < t → P.p e g → (∃ x, g x ≠ 0) →
    t * zeros l g ≤ e*l.length ∧
    (0 < e → t * zeros l g = e*l.length → ∀ d, t = e+d → Oculto P l d g)

theorem passo (prev : Perfil P l s.length) (hs : s.Nodup) (hl : 0 < l.length)
    (he : e < s.length) (hg : (novo P).p e G) (hn : ∃ z, G z ≠ 0) :
    zeros (cruz l s) G ≤ e*l.length ∧
    (0 < e → zeros (cruz l s) G = e*l.length → ∀ d, s.length = e+d →
      Oculto (novo P) (cruz l s) d G) := by
  obtain ⟨a,ha⟩ := hg
  obtain ⟨b,k,c,hbk,hc,nc⟩ := ha.efetivo hn
  rw [Nat.zero_add] at hbk
  subst e
  obtain ⟨bd,ext⟩ := prev b c (by omega) hc.topo nc
  obtain ⟨bound,eq⟩ := rigidez hl (fatias hc hs l) bd
  refine ⟨bound,?_⟩
  intro pos hit d hd
  obtain ⟨hw,alt⟩ := eq hit
  rcases alt with hk | hb
  · subst k
    cases hc with
    | fim h =>
      obtain ⟨f,hf,⟨x,hx⟩,hz⟩ := ext pos hw d hd
      refine ⟨base f, (H.fim hf).inclui, ⟨(x,0),hx⟩,?_⟩
      exact fun z hm => hz z.1 (membros.mp hm).1
  · subst b
    simp only [Nat.zero_add] at *
    obtain ⟨u,rfl⟩ := P.zero hc.topo
    obtain ⟨_,hu⟩ := nc
    have heq := (uniformes hc hs (fun _ => hu) l).2 hit
    cases k with
    | zero => omega
    | succ k => exact complemento hu hc hs hd hl heq

def ponto (K : Type) [Field K] : Grau Unit K where
  p _ _ := True
  cte _ _ := trivial
  zero {f} _ := ⟨f (),by funext x; cases x; rfl⟩
  sobe _ := trivial
  soma _ _ := trivial
  prod _ _ := trivial

def V (K : Type) : Nat → Type
  | 0 => Unit
  | m+1 => V K m × K

def total (K : Type) [Field K] : (m : Nat) → Grau (V K m) K
  | 0 => ponto K
  | m+1 => novo (total K m)

def grade (s : List K) : (m : Nat) → List (V K m)
  | 0 => [()]
  | m+1 => cruz (grade s m) s

omit [Field K] in
theorem tamanho (s : List K) (m : Nat) : (grade s m).length = s.length^m := by
  induction m with
  | zero => rfl
  | succ m ih => erw [grade,tam,ih,Nat.pow_succ]

theorem perfil (hs : s.Nodup) (ht : 0 < s.length) (m : Nat) :
    Perfil (total K m) (grade s m) s.length := by
  induction m with
  | zero =>
    rw [total,grade]
    intro e g _ _ hn
    obtain ⟨⟨⟩,hn⟩ := hn
    have hz : zeros [()] g = 0 := by simp [zeros,hn]
    erw [hz]
    simp
    intro pos he
    omega
  | succ m ih =>
    rw [total, grade]
    intro e g he hg hn
    have hl : 0 < (grade s m).length := by rw [tamanho]; exact Nat.pow_pos ht
    obtain ⟨bound,ext⟩ := passo ih hs hl he hg hn
    erw [tam, ← Nat.mul_assoc, Nat.mul_comm _ s.length]
    exact ⟨Nat.mul_le_mul_left _ bound,fun pos h => ext pos (Nat.mul_left_cancel ht h)⟩

variable {m : Nat} {f g : V K (m+1) → K}

theorem limite (hs : s.Nodup) (he : e < s.length)
    (hg : (total K (m+1)).p e g) (hn : ∃ x, g x ≠ 0) :
    zeros (grade s (m+1)) g ≤ e*s.length^m ∧
    (0 < e → zeros (grade s (m+1)) g = e*s.length^m →
      ∀ d, s.length = e+d → Oculto (total K (m+1)) (grade s (m+1)) d g) := by
  have ht : 0 < s.length := by omega
  have hl : 0 < (grade s m).length := by rw [tamanho]; exact Nat.pow_pos ht
  have h := passo (perfil hs ht m) hs hl he hg hn
  rw [tamanho] at h
  exact h

theorem cobertura {u v : X → K} (h : ∀ x ∈ l, v x ≠ 0 → u x = 0) :
    l.length ≤ zeros l u + zeros l v ∧
    (l.length = zeros l u + zeros l v → ∀ x ∈ l, v x = 0 → u x ≠ 0) := by
  classical
  induction l with
  | nil => simp [zeros]
  | cons x l ih =>
    obtain ⟨h1,h2⟩ := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    have eq (f : X → K) : zeros (x::l) f = zeros l f + if f x = 0 then 1 else 0 := by
      simp [zeros,List.countP_cons]
    rw [List.length_cons,eq,eq]
    have := h x (by simp)
    split <;> split <;> refine ⟨by grind,?_⟩ <;> intro hh y hy <;>
      rcases List.mem_cons.mp hy with he | hy <;> grind

theorem diferenca {u v : X → K} (h : P.p d u) (h' : P.p d v) :
    P.p d (fun x => u x - v x) := by
  have neg (x y : K) : x + -1*y = x-y := by grind
  simpa only [neg] using P.soma h (P.prod h' (P.cte 0 (-1)) |>
    (fun h => show P.p d (fun x => -1*v x) by
      simpa only [CommRing.mul_comm (α:=K) _ (-1)] using h))

-- A6-C. A função E codifica exclusões arbitrárias pelos seus zeros.
theorem determina (hs : s.Nodup) (hd : d < s.length)
    (hf : (total K (m+1)).p d f) (hg : (total K (m+1)).p d g)
    (E : V K (m+1) → K) (hE : zeros (grade s (m+1)) E < (s.length-d)*s.length^m)
    (h : ∀ z ∈ grade s (m+1), E z ≠ 0 → f z = g z) : f = g := by
  apply Classical.byContradiction
  intro ne
  have hn : ∃ z, f z - g z ≠ 0 := by
    apply Classical.byContradiction
    intro no
    apply ne
    funext z
    by_cases he : f z - g z = 0
    · grind
    · exact False.elim (no ⟨z,he⟩)
  have hb := (limite hs hd (diferenca hf hg) hn).1
  have hc := (cobertura (l:=grade s (m+1)) (u:=fun x => f x - g x) (v:=E)
    (fun z hz he => by change f z - g z = 0; rw [h z hz he]; grind)).1
  rw [tamanho,Nat.pow_succ,Nat.mul_comm] at hc
  rw [Nat.sub_mul] at hE
  omega

-- A6-E. Toda a máscara é necessária para ocultar qualquer erro não nulo.
theorem suporte (hs : s.Nodup) (ht : s.length = e+d) (he : 0 < e) (hd : 0 < d)
    (hf : (total K (m+1)).p d f) (nf : ∃ z, f z ≠ 0)
    (hg : (total K (m+1)).p e g) (ng : ∃ z, g z ≠ 0)
    (hz : ∀ z ∈ grade s (m+1), g z ≠ 0 → f z = 0) :
    zeros (grade s (m+1)) g = e*s.length^m ∧
    ∀ z ∈ grade s (m+1), g z = 0 ↔ f z ≠ 0 := by
  have hb := (limite hs (by omega : d < s.length) hf nf).1
  have hc := (limite hs (by omega : e < s.length) hg ng).1
  obtain ⟨lo,all⟩ := cobertura hz
  have hl : (grade s (m+1)).length = e*s.length^m + d*s.length^m := by
    rw [tamanho,Nat.pow_succ,Nat.mul_comm,← Nat.add_mul,← ht]
  refine ⟨by omega,?_⟩
  intro z h
  exact ⟨all (by omega) z h,fun ne => Classical.byContradiction (fun x => ne (hz z h x))⟩

theorem separa {f' : V K (m+1) → K}
    (hs : s.Nodup) (ht : s.length = e+d) (he : 0 < e) (hd : 0 < d)
    (hf : (total K (m+1)).p d f) (hf' : (total K (m+1)).p d f')
    (hg : (total K (m+1)).p e g) (ng : ∃ z, g z ≠ 0)
    (hz : ∀ z ∈ grade s (m+1), g z ≠ 0 → f z = f' z)
    (w : V K (m+1)) (hw : w ∈ grade s (m+1)) (gw : g w = 0) (fw : f w = f' w) :
    f = f' := by
  funext z
  by_cases eq : f z - f' z = 0
  · grind
  · have h := (suporte hs ht he hd (diferenca hf hf') ⟨z,eq⟩ hg ng
      (fun t hm hn => by rw [hz t hm hn]; grind)).2 w hw
    exact False.elim ((h.mp gw) (by rw [fw]; grind))

-- A6-R. Equivalência sem hipótese sobre o formato do conjunto excluído.
theorem fronteira (hs : s.Nodup) (ht : s.length = e+d) (he : 0 < e) (hd : 0 < d)
    (hg : (total K (m+1)).p e g) (ng : ∃ z, g z ≠ 0) :
    Oculto (total K (m+1)) (grade s (m+1)) d g ↔
      zeros (grade s (m+1)) g = e*s.length^m := by
  constructor
  · rintro ⟨f,hf,nf,hz⟩
    exact (suporte hs ht he hd hf nf hg ng hz).1
  · intro h
    exact (limite hs (by omega : e < s.length) hg ng).2 he h d ht

-- Controles em uma coordenada racional. As frações aqui são exatas.
def reta (a : Rat) : V Rat 1 → Rat := fun z => z.2 - a

theorem afim (a : Rat) : (total Rat 1).p 1 (reta a) := by
  have he : reta a = hor (fun _ : Unit => -a) (base (fun _ => (1:Rat))) := by
    funext z
    unfold reta hor base
    rw [Rat.sub_eq_add_neg,Rat.mul_one,Rat.add_comm]
  rw [he]
  exact ⟨_,H.mais ((ponto Rat).cte 1 (-a)) (.fim ((ponto Rat).cte 0 1))⟩

-- Sem desigualdade estrita em A6-C, dois candidatos coincidem nos nós retidos.
theorem controleC :
    let S : List Rat := [0,1]
    let l := cruz [()] S
    (total Rat 1).p 1 (reta 0) ∧ (total Rat 1).p 1 (fun _ => 0) ∧
    zeros l (reta 1) = (S.length - 1)*S.length^0 ∧
    (∀ z ∈ l, reta 1 z ≠ 0 → reta 0 z = 0) ∧ reta 0 ((),1) ≠ 0 := by
  refine ⟨afim _,(total Rat 1).cte 1 0,?_,?_,?_⟩
  · simp [cruz,zeros,List.countP_cons,reta]
    decide +kernel
  · simp [cruz,reta]
    decide +kernel
  · decide +kernel

-- Com d+e>s há um erro não nulo até depois de reincluir a raiz comum.
def dupla (a b : Rat) (z : Unit × Rat) := reta a z * reta b z

theorem controleE :
    (total Rat 1).p 2 (dupla 0 1) ∧ (total Rat 1).p 2 (dupla 1 2) ∧
    (∀ z ∈ cruz [()] ([0,1,2] : List Rat), dupla 1 2 z ≠ 0 → dupla 0 1 z = 0) ∧
    dupla 1 2 ((),1) = 0 ∧ dupla 0 1 ((),1) = 0 ∧ dupla 0 1 ((),2) ≠ 0 := by
  refine ⟨(total Rat 1).prod (afim _) (afim _),(total Rat 1).prod (afim _) (afim _),
    ?_,by decide +kernel,by decide +kernel,by decide +kernel⟩
  simp [cruz,dupla,reta]
  decide +kernel

-- Com d+e<s, mesmo a máscara extremal não garante um complemento de grau d.
theorem controleR :
    let S : List Rat := [0,1,2]
    let l := cruz [()] S
    (total Rat 1).p 1 (reta 0) ∧ zeros l (reta 0) = 1*S.length^0 ∧
    ¬ Oculto (total Rat 1) l 1 (reta 0) := by
  dsimp only
  have h : zeros (cruz [()] ([0,1,2] : List Rat)) (reta 0) = 1 := by
    simp [cruz,zeros,List.countP_cons,reta]
    decide +kernel
  refine ⟨afim 0, by simpa using h,?_⟩
  rintro ⟨f,hf,⟨z,nz⟩,hz⟩
  have eq := determina (K:=Rat) (m:=0) (s:=[0,1,2]) (by decide) (by decide : 1 < ([0,1,2] : List Rat).length)
    hf ((total Rat 1).cte 1 0) (reta 0) (by erw [h]; decide) hz
  exact nz (congrFun eq z)
end A6
#print axioms A6.H.topo
#print axioms A6.H.soma
#print axioms A6.H.escala
#print axioms A6.H.sub
#print axioms A6.H.sobe
#print axioms A6.H.alarga
#print axioms A6.H.baixa
#print axioms A6.H.inclui
#print axioms A6.estende.soma
#print axioms A6.estende.prod
#print axioms A6.H.desloca
#print axioms A6.divide
#print axioms A6.produto_zero
#print axioms A6.monico
#print axioms A6.Linha.passo
#print axioms A6.H.linha
#print axioms A6.cancela
#print axioms A6.Linha.raizes
#print axioms A6.Linha.cota
#print axioms A6.H.fixa
#print axioms A6.H.muitas
#print axioms A6.tam
#print axioms A6.membros
#print axioms A6.zeros_cons
#print axioms A6.zeros_mono
#print axioms A6.fatias
#print axioms A6.uniformes
#print axioms A6.H.efetivo
#print axioms A6.complemento
#print axioms A6.rigidez
#print axioms A6.passo
#print axioms A6.tamanho
#print axioms A6.perfil
#print axioms A6.limite
#print axioms A6.cobertura
#print axioms A6.diferenca
#print axioms A6.determina
#print axioms A6.suporte
#print axioms A6.separa
#print axioms A6.fronteira
#print axioms A6.afim
#print axioms A6.controleC
#print axioms A6.controleE
#print axioms A6.controleR
