import Std

/- Custos naturais em uma mesma unidade. A meta é G * novo ≤ antigo.
   Tempo em série usa soma. Picos de fases disjuntas usam máximo. -/
namespace Recursos

-- Cancelamento aritmético sem depender de extensionalidade proposicional.
private theorem cancelar {a b c : Nat} (h : a + b ≤ a + c) : b ≤ c :=
  Nat.le_of_not_gt fun hcb => Nat.not_le_of_lt (Nat.add_lt_add_left hcb a) h

private theorem separar (G U R V : Nat) (hG : 2 ≤ G) :
    G * (U + (R + V)) = U + ((G - 1) * U + G * (R + V)) := by
  cases G with
  | zero => exact False.elim (Nat.not_succ_le_zero 1 hG)
  | succ k =>
    rw [Nat.mul_add, Nat.succ_mul k U, Nat.succ_sub_one, Nat.add_comm (k * U) U,
        Nat.add_assoc]

/-- Condição necessária e suficiente para atingir ao menos G vezes. -/
theorem metaTempo (G U L R V : Nat) (hG : 2 ≤ G) :
    G * (U + (R + V)) ≤ U + L ↔ (G - 1) * U + G * (R + V) ≤ L := by
  rw [separar G U R V hG]
  exact ⟨cancelar, fun h => Nat.add_le_add_left h U⟩

/-- A igualdade do orçamento equivale ao fator exato, sem arredondamento. -/
theorem igualdadeTempo (G U L R V : Nat) (hG : 2 ≤ G) :
    G * (U + (R + V)) = U + L ↔ (G - 1) * U + G * (R + V) = L := by
  rw [separar G U R V hG]
  exact ⟨fun h => Nat.le_antisymm (cancelar (Nat.le_of_eq h))
             (cancelar (Nat.le_of_eq h.symm)), congrArg (U + ·)⟩

/-- Havendo parte intocada ou sobrecusto, o ganho local precisa superar a meta. -/
theorem exigeMargemLocal (G U L R V : Nat) (hG : 2 ≤ G) (hUV : 0 < U + V)
    (h : G * (U + (R + V)) ≤ U + L) : G * R < L := by
  have hu : 1 * U ≤ (G - 1) * U := Nat.mul_le_mul_right U (Nat.sub_le_sub_right hG 1)
  have hv : 1 * V ≤ G * V := Nat.mul_le_mul_right V (Nat.le_trans (by decide : 1 ≤ 2) hG)
  rw [Nat.one_mul] at hu hv
  have hp := Nat.lt_of_lt_of_le hUV (Nat.add_le_add hu hv)
  have hl := (metaTempo G U L R V hG).mp h
  rw [Nat.mul_add G R V, Nat.add_left_comm] at hl
  exact Nat.lt_of_lt_of_le (Nat.add_lt_add_left hp (G * R)) hl

/-- Todo ganho global precisa respeitar o custo intocado. -/
theorem limiteIntocado (G U L R V : Nat) (h : G * (U + (R + V)) ≤ U + L) :
    G * U ≤ U + L :=
  Nat.le_trans (Nat.mul_le_mul_left G (Nat.le_add_right U (R + V))) h

/-- Com mais de 10% intocados, a meta de 10 vezes é impossível. -/
theorem acimaDez (U L R V : Nat) (h : U + L < 10 * U) :
    ¬ (10 * (U + (R + V)) ≤ U + L) :=
  fun hmeta => Nat.not_le_of_lt h (limiteIntocado 10 U L R V hmeta)

/-- Na fronteira, todo o custo residual tem de desaparecer. -/
theorem fronteira (G U L R V : Nat) (hG : 0 < G) (h : G * U = U + L) :
    G * (U + (R + V)) ≤ U + L ↔ R = 0 ∧ V = 0 := by
  constructor
  · intro hmeta
    have ht : U + (R + V) ≤ U + 0 :=
      Nat.le_of_mul_le_mul_left (Nat.le_trans hmeta (Nat.le_of_eq h.symm)) hG
    have hz : R + V ≤ 0 := cancelar ht
    exact ⟨Nat.eq_zero_of_le_zero (Nat.le_trans (Nat.le_add_right R V) hz),
           Nat.eq_zero_of_le_zero (Nat.le_trans (Nat.le_add_left V R) hz)⟩
  · rintro ⟨rfl, rfl⟩
    exact Nat.le_of_eq h

/-- Com exatos 10% intocados, atingir 10 vezes também implica igualdade. -/
theorem fronteiraDez (U L R V : Nat) (h : 10 * U = U + L) :
    10 * (U + (R + V)) ≤ U + L ↔
      R = 0 ∧ V = 0 ∧ 10 * (U + (R + V)) = U + L := by
  constructor
  · intro hmeta
    obtain ⟨rfl, rfl⟩ := (fronteira 10 U L R V (by decide) h).mp hmeta
    exact ⟨rfl, rfl, h⟩
  · exact fun hv => Nat.le_of_eq hv.2.2

/-- O custo R + V ocorre numa única fase, disjunta do pico intocado U. -/
theorem metaPico (G U L R V : Nat) :
    G * max U (R + V) ≤ max U L ↔
      G * U ≤ max U L ∧ G * (R + V) ≤ max U L := by
  cases Nat.lt_or_ge (R + V) U with
  | inl h =>
    have e : max U (R + V) = U := if_neg (Nat.not_le_of_lt h)
    rw [e]
    exact ⟨fun hu => ⟨hu, Nat.le_trans (Nat.mul_le_mul_left G (Nat.le_of_lt h)) hu⟩,
           And.left⟩
  | inr h =>
    rw [Nat.max_eq_right h]
    exact ⟨fun hr => ⟨Nat.le_trans (Nat.mul_le_mul_left G h) hr, hr⟩, And.right⟩

/-- Uma reserva B constante durante todas as fases soma-se ao pico de ambas as versões. -/
theorem metaPicoComBase (G B U L R V : Nat) (hG : 2 ≤ G) :
    G * (B + max U (R + V)) ≤ B + max U L ↔
      (G - 1) * B + G * max U (R + V) ≤ max U L :=
  metaTempo G B (max U L) (max U (R + V)) 0 hG

-- As mesmas quatro magnitudes abstratas não dão critérios intercambiáveis.
theorem somaSemPico :
    10 * (40 + (1 + 1) : Nat) = 40 + 380 ∧
    ¬ (10 * max (40 : Nat) (1 + 1) ≤ max 40 380) := by decide

theorem picoSemSoma :
    10 * max (10 : Nat) (8 + 2) = max 10 100 ∧
    ¬ (10 * (10 + (8 + 2) : Nat) ≤ 10 + 100) := by decide

theorem reducaoLocalPicoInalterado :
    10 * (9 + 1 : Nat) = 100 ∧ max (100 : Nat) (9 + 1) = max 100 100 ∧
    ¬ (10 * (100 + (9 + 1) : Nat) ≤ 100 + 100) := by decide

end Recursos

#print axioms Recursos.metaTempo
#print axioms Recursos.igualdadeTempo
#print axioms Recursos.exigeMargemLocal
#print axioms Recursos.limiteIntocado
#print axioms Recursos.acimaDez
#print axioms Recursos.fronteira
#print axioms Recursos.fronteiraDez
#print axioms Recursos.metaPico
#print axioms Recursos.metaPicoComBase
#print axioms Recursos.somaSemPico
#print axioms Recursos.picoSemSoma
#print axioms Recursos.reducaoLocalPicoInalterado
