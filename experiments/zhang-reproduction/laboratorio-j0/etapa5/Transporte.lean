import Std

/-!
Lemas de transporte em conjuntos. X pode representar o subgrupo estudado,
com as operações já restritas a ele. A existência de isogenias, as leis da
dual e a interpretação em coordenadas são hipóteses de aplicação externas.

A descida aqui produz uma função em pontos. Afirmar que ela é um morfismo
algébrico exige um argumento adicional.
-/

namespace Transporte

variable {X Y : Type} {f : X → Y} {u : X → X} {v : Y → Y}

/-- Uma inversa à esquerda basta para refletir igualdades. -/
theorem injecao_inversa {g : Y → X} (h : Function.LeftInverse g f) :
    Function.Injective f :=
  h.injective

/-- Se a composta com a dual age por um multiplicador cancelável no
subgrupo (por exemplo [ℓ]), a aplicação restrita é injetiva. -/
theorem injecao_dual {g : Y → X} {m : X → X}
    (dual : ∀ x, g (f x) = m x) (cancela : Function.Injective m) :
    Function.Injective f := by
  intro x y h
  exact cancela ((dual x).symm.trans ((congrArg g h).trans (dual y)))

def itera (a : X → X) : Nat → X → X
  | 0, x => x
  | k + 1, x => a (itera a k x)

/-- A condição f ∘ u = v ∘ f implica a mesma igualdade em cada potência. -/
theorem transporte_iterado (h : ∀ x, f (u x) = v (f x)) (k : Nat) (x : X) :
    f (itera u k x) = itera v k (f x) := by
  induction k with
  | zero => rfl
  | succ k ih => exact (h (itera u k x)).trans (congrArg v ih)

/-- Atingir qualquer alvo y equivale a atingir sua imagem no mesmo passo. -/
theorem alvo_iff (inj : Function.Injective f) (h : ∀ x, f (u x) = v (f x))
    (k : Nat) (x y : X) : itera u k x = y ↔ itera v k (f x) = f y := by
  have e := transporte_iterado h k x
  exact ⟨fun r => e.symm.trans (congrArg f r), fun r => inj (e.trans r)⟩

theorem retorno_iff (inj : Function.Injective f) (h : ∀ x, f (u x) = v (f x))
    (k : Nat) (x : X) : itera u k x = x ↔ itera v k (f x) = f x :=
  alvo_iff inj h k x x

theorem oposto_iff {s : X → X} {t : Y → Y}
    (inj : Function.Injective f) (h : ∀ x, f (u x) = v (f x))
    (sinal : ∀ x, f (s x) = t (f x)) (k : Nat) (x : X) :
    itera u k x = s x ↔ itera v k (f x) = t (f x) := by
  have e := alvo_iff inj h k x (s x)
  exact ⟨fun r => (e.mp r).trans (sinal x), fun r => e.mpr (r.trans (sinal x).symm)⟩

/-- O período mínimo é transportado sem pressupor que tal período exista. -/
def Periodo (a : X → X) (x : X) (k : Nat) : Prop :=
  0 < k ∧ itera a k x = x ∧ ∀ j, 0 < j → j < k → itera a j x ≠ x

theorem periodo_iff (inj : Function.Injective f) (h : ∀ x, f (u x) = v (f x))
    (k : Nat) (x : X) : Periodo u x k ↔ Periodo v (f x) k := by
  have e := fun j => retorno_iff inj h j x
  constructor
  · intro ⟨pos, volta, min⟩
    exact ⟨pos, (e k).mp volta, fun j hj lt r => min j hj lt ((e j).mpr r)⟩
  · intro ⟨pos, volta, min⟩
    exact ⟨pos, (e k).mpr volta, fun j hj lt r => min j hj lt ((e j).mp r)⟩

def RespeitaFibras (q : X → Y) (a : X → X) : Prop :=
  ∀ x y, q x = q y → q (a x) = q (a y)

/-- Aplicação à diferença num grupo. A fibra de zero é o núcleo.
As identidades exigidas estão explícitas e dispensam uma biblioteca de grupos. -/
theorem criterio_nucleo {z : X} {sub : X → X → X}
    (fibra : ∀ x y, f x = f y ↔ f (sub x y) = f z)
    (zero : u z = z) (linear : ∀ x y, u (sub x y) = sub (u x) (u y)) :
    RespeitaFibras f u ↔ ∀ x, f x = f z → f (u x) = f z := by
  constructor
  · intro h x hx
    exact (h x z hx).trans (congrArg f zero)
  · intro h x y he
    exact (fibra (u x) (u y)).mpr
      ((congrArg f (linear x y)).symm.trans (h (sub x y) ((fibra x y).mp he)))

/-- Em qualquer sobrejeção, uma aplicação compatível é única ponto a ponto. -/
theorem unicidade {w : Y → Y} (sobre : Function.Surjective f)
    (hv : ∀ x, f (u x) = v (f x)) (hw : ∀ x, f (u x) = w (f x)) :
    ∀ y, v y = w y := by
  intro y
  obtain ⟨x, rfl⟩ := sobre y
  exact (hv x).symm.trans (hw x)

/-- Uma rotação que satisfaz u³ = id induz v³ = id. O período pode cair para 1. -/
theorem cubo (sobre : Function.Surjective f) (h : ∀ x, f (u x) = v (f x))
    (rot : ∀ x, itera u 3 x = x) : ∀ y, itera v 3 y = y := by
  intro y
  obtain ⟨x, rfl⟩ := sobre y
  exact (transporte_iterado h 3 x).symm.trans (congrArg f (rot x))

/-- Construção por indução sobre uma lista finita do alvo, sem escolha clássica.
A lista pode repetir elementos. -/
theorem descida [DecidableEq Y] (sobre : Function.Surjective f)
    (lista : List Y) (cobre : ∀ y, y ∈ lista) :
    RespeitaFibras f u ↔ ∃ w : Y → Y, ∀ x, f (u x) = w (f x) := by
  constructor
  · intro h
    have parcial : ∀ l : List Y,
        ∃ w : Y → Y, ∀ y, y ∈ l → ∀ x, f x = y → f (u x) = w y := by
      intro l
      induction l with
      | nil =>
        exact ⟨id, fun _ hy => False.elim (List.not_mem_nil hy)⟩
      | cons a l ih =>
        obtain ⟨w, hw⟩ := ih
        obtain ⟨b, hb⟩ := sobre a
        refine ⟨fun y => if y = a then f (u b) else w y, ?_⟩
        intro y hy x hx
        by_cases he : y = a
        · exact (h x b (hx.trans (he.trans hb.symm))).trans (if_pos he).symm
        · have hl : y ∈ l := by
            cases hy with
            | head => exact False.elim (he rfl)
            | tail _ htail => exact htail
          exact (hw y hl x hx).trans (if_neg he).symm
    obtain ⟨w, hw⟩ := parcial lista
    exact ⟨w, fun x => hw (f x) (cobre _) x rfl⟩
  · intro ⟨w, hw⟩ x y he
    exact (hw x).trans ((congrArg w he).trans (hw y).symm)

end Transporte

#print axioms Transporte.injecao_inversa
#print axioms Transporte.injecao_dual
#print axioms Transporte.transporte_iterado
#print axioms Transporte.alvo_iff
#print axioms Transporte.retorno_iff
#print axioms Transporte.oposto_iff
#print axioms Transporte.periodo_iff
#print axioms Transporte.criterio_nucleo
#print axioms Transporte.unicidade
#print axioms Transporte.cubo
#print axioms Transporte.descida
