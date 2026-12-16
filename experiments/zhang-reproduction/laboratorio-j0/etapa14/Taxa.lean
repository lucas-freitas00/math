import Std

/-! Comparação algébrica dos perfis publicados após limpar denominadores.
    x é log₂(Y)/X no limite. r=2 descreve a v1 e r=1 a hipótese CM.
    Estes lemas não estabelecem as hipóteses de nenhum dos artigos. -/
namespace Taxa
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
  [Std.IsLinearOrder R] [OrderedRing R]

def cobre (r x c : R) := 10*x ≤ c ∧ 24*x^2+r ≤ 4*x*c

theorem minimo (r x z c : R) (hx : 0 < x) (hz : 24*z^2 = r)
    (hc : cobre r x c) : 12*z ≤ c := by
  have hs := OrderedRing.sq_nonneg (a:=x-z)
  have hb := hc.2
  apply Classical.byContradiction
  intro h
  have hpos := OrderedRing.mul_pos hx (show 0 < 12*z-c by grind)
  grind

theorem unico (r x z : R) (hz : 24*z^2 = r)
    (hc : cobre r x (12*z)) : x = z := by
  have hb := hc.2
  apply Classical.byContradiction
  intro h
  have hpos := OrderedRing.sq_pos (show x-z ≠ 0 by grind)
  grind

theorem atinge (r z : R) (hz : 24*z^2 = r) (hp : 0 < z) :
    cobre r z (12*z) ∧ (12*z)^2 = 6*r := by
  unfold cobre
  grind

-- Trocar somente r mantendo a escala da v1. A parcela externa é maior.
theorem escala_antiga (x : R) (hx : 0 < x) (hx2 : 24*x^2 = 2) :
    (24*x^2+1 = 4*x*(9*x)) ∧ 9*x < 10*x ∧ cobre 1 x (10*x) ∧
    3*(10*x)^2 = 25 ∧ 6 < (10*x)^2 := by
  unfold cobre
  grind

-- A generalização otimista inversa também falha. Na escala da nota CM,
-- a antiga parcela dos nós excede o novo alvo se a hipótese não mudar.
theorem expoente_antigo (x : R) (hx2 : 24*x^2 = 1) :
    ¬ cobre 2 x (12*x) := by
  unfold cobre
  grind

-- Um teste de parada que consulta o exterior pode preservar o resultado
-- final e ainda assim mudar a duração. Exemplo mínimo.
def observar (exterior : Bool) : Nat × Nat := (0, if exterior then 2 else 1)
theorem mesma_saida :
    (observar false).1 = (observar true).1 ∧
    (observar false).2 ≠ (observar true).2 := by decide
end Taxa

#print axioms Taxa.minimo
#print axioms Taxa.unico
#print axioms Taxa.atinge
#print axioms Taxa.escala_antiga
#print axioms Taxa.expoente_antigo
#print axioms Taxa.mesma_saida
