import Std

/-!
Períodos aritméticos dos parâmetros públicos da secp256k1.
A relação entre as congruências e a geometria está no README.
Só Std, sem axiomas locais ou avaliação nativa.
-/

namespace BitcoinPeriodo
def p : Nat := 2^256 - 2^32 - 977
def n : Nat := 0xfffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141
def k : Nat := (n-1)/6

/-- Exponenciação modular limitada pelo número de bits do expoente. -/
def pot (a m : Nat) : Nat → Nat → Nat
| 0, _ => 1 % m
| i+1, e =>
  let u := pot a m i (e/2)
  ((u*u)%m * (a^(e%2)))%m

theorem pot_ok (a m i e : Nat) (he : e < 2^i) : pot a m i e = a^e % m := by
  induction i generalizing e with
  | zero =>
    have h : e = 0 := by simp at he; omega
    simp [pot,h]
  | succ i ih =>
    have hd : e / 2 < 2^i := by rw [Nat.pow_succ] at he; omega
    rw [pot, ih (e/2) hd, Nat.mul_mod_mod, Nat.mod_mul_mod (a^(e/2)), Nat.mod_mul_mod,
        ← Nat.pow_add, ← Nat.pow_add, show e/2 + e/2 + e%2 = e by omega]

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

def Primo (q : Nat) : Prop := 1 < q ∧ ∀ d, d ∣ q → d = 1 ∨ d = q

def produto : List Nat → Nat
  | [] => 1
  | q :: qs => q * produto qs

private theorem coprod {xs : List Nat} {z : Nat}
    (h : ∀ q ∈ xs, Nat.Coprime q z) : Nat.Coprime (produto xs) z := by
  induction xs with
  | nil => exact Nat.coprime_one_left _
  | cons q qs ih =>
    exact Nat.Coprime.mul_left (h q (by simp))
      (ih (fun l hl => h l (List.mem_cons_of_mem _ hl)))

private theorem ret_mult {a m d j : Nat} (hm : 1 < m)
    (h : a^d % m = 1) (hdiv : d ∣ j) : a^j % m = 1 := by
  obtain ⟨b, rfl⟩ := hdiv
  rw [Nat.pow_mul, Nat.pow_mod, h, Nat.one_pow, Nat.mod_eq_of_lt hm]

private theorem ret_mdc {a m i j : Nat} (hm : 1 < m)
    (hi : a^i % m = 1) (hj : a^j % m = 1) : a^(Nat.gcd i j) % m = 1 := by
  induction i, j using Nat.gcd.induction with
  | H0 j => simpa using hj
  | H1 i j _ ih =>
    have h := ret_mult hm hi (Nat.dvd_mul_right i (j/i))
    rw [Nat.gcd_rec]
    apply ih _ hi
    rw [← Nat.mod_add_div j i, Nat.pow_add, Nat.mul_mod, h, Nat.mul_one,
        Nat.mod_mod] at hj
    exact hj

/-- O critério de ordem exata usa apenas os divisores primos do candidato. -/
theorem ordem {a m k : Nat} {xs : List Nat} (hm : 1 < m)
    (pr : ∀ q ∈ xs, Primo q) (prod : produto xs = k)
    (ok : a^k % m = 1) (exc : ∀ q ∈ xs, a^(k/q) % m ≠ 1) (j : Nat) :
    a^j % m = 1 ↔ k ∣ j := by
  refine ⟨fun hj => ?_, ret_mult hm ok⟩
  let d := Nat.gcd k j
  have hd : a^d % m = 1 := ret_mdc hm ok hj
  obtain ⟨z, hz⟩ := (Nat.gcd_dvd_left k j : d ∣ k)
  have hcop : Nat.Coprime k z := by
    rw [← prod]
    apply coprod
    intro q hq
    obtain ⟨hq1, hpr⟩ := pr q hq
    rcases hpr _ (Nat.gcd_dvd_left q z) with h1 | hqz
    · exact h1
    have hdvd := Nat.gcd_dvd_right q z
    rw [hqz] at hdvd
    obtain ⟨w, hw⟩ := hdvd
    apply False.elim
    apply exc q hq
    apply ret_mult hm hd
    rw [hz, hw, Nat.mul_left_comm, Nat.mul_div_cancel_left _ (show q > 0 by omega)]
    exact Nat.dvd_mul_right _ _
  have hz1 : z = 1 := by
    have hzdiv : z ∣ k := ⟨d, hz.trans (Nat.mul_comm d z)⟩
    exact (Nat.gcd_eq_right hzdiv).symm.trans hcop
  rw [hz, hz1, Nat.mul_one]
  exact Nat.gcd_dvd_right k j

private theorem tamanho {xs ys : List Nat} (hn : xs.Nodup) (hs : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hnx, hnx'⟩ := List.nodup_cons.mp hn
    obtain ⟨hx, hxs⟩ := List.cons_subset.mp hs
    have sub : xs ⊆ ys.erase x := by
      intro u hu
      have hne : u ≠ x := by rintro rfl; contradiction
      exact (List.mem_erase_of_ne hne).mpr (hxs hu)
    have hle := ih hnx' sub
    rw [List.length_erase_of_mem hx] at hle
    have hpos : 0 < ys.length := List.length_pos_of_mem hx
    rw [List.length_cons]
    omega

-- Cada potência é invertível módulo qualquer divisor não trivial.
private theorem nao_zero {a q d i : Nat} (hd : 1 < d) (hdq : d ∣ q)
    (hi : i ≤ q-1) (ha : a^(q-1) % q = 1) : (a^i % q) % d ≠ 0 := by
  rw [Nat.mod_mod_of_dvd _ hdq]
  intro h
  have h1 : a^(q-1) % d = 1 := by
    rw [← Nat.mod_mod_of_dvd _ hdq, ha, Nat.mod_eq_of_lt hd]
  rw [← Nat.add_sub_of_le hi, Nat.pow_add, Nat.mul_mod, h, Nat.zero_mul,
      Nat.zero_mod] at h1
  contradiction

/-- Se a ordem de a módulo q é q-1, as q-1 potências são distintas e
não omitem nenhum resíduo não nulo, o que exclui um divisor próprio. -/
theorem lucas {a q : Nat} (hq : 1 < q)
    (ord : ∀ j, a^j % q = 1 ↔ q-1 ∣ j) : Primo q := by
  have ha := (ord (q-1)).mpr (Nat.dvd_refl _)
  let f := fun i => a^i % q
  let xs := (List.range (q-1)).map f
  have nd : xs.Nodup := by
    apply List.pairwise_map.mpr
    apply List.pairwise_lt_range.imp_of_mem
    intro i j _ hj hij
    have hj' := List.mem_range.mp hj
    show a^i % q ≠ a^j % q
    intro he
    have h1 : a^(j-i) % q = 1 := by
      have aux : a^(q-1+(j-i)) % q = a^(q-1) % q := by
        rw [show q-1+(j-i) = j+(q-1-i) by omega, Nat.pow_add, Nat.mul_mod,
            ← he, ← Nat.mul_mod _ _ q, ← Nat.pow_add,
            show i+(q-1-i) = q-1 by omega]
      rw [Nat.pow_add, Nat.mul_mod, ha, Nat.one_mul, Nat.mod_mod] at aux
      exact aux
    have := Nat.le_of_dvd (show 0 < j-i by omega) ((ord _).mp h1)
    omega
  have evita : ∀ d, 1 < d → d ∣ q → ∀ y ∈ xs, y % d ≠ 0 := by
    intro d hd hdq y hy
    obtain ⟨i, h, rfl⟩ := List.mem_map.mp hy
    exact nao_zero hd hdq (Nat.le_of_lt (List.mem_range.mp h)) ha
  have n0 : (0::xs).Nodup := by
    refine List.nodup_cons.mpr ⟨fun h => ?_, nd⟩
    exact evita q hq (Nat.dvd_refl _) 0 h (Nat.zero_mod _)
  refine ⟨hq, fun d hdq => ?_⟩
  have hpos := Nat.pos_of_dvd_of_pos hdq (show 0 < q by omega)
  have hle := Nat.le_of_dvd (show 0 < q by omega) hdq
  by_cases hd : 1 < d
  · right
    by_cases hlt : d < q
    · have sub : (0::xs) ⊆ (List.range q).erase d := by
        rw [List.cons_subset]
        refine ⟨(List.mem_erase_of_ne (by omega)).mpr (List.mem_range.mpr (by omega)), ?_⟩
        intro y hy
        have hne : y ≠ d := by
          rintro rfl
          exact evita y hd hdq y hy (Nat.mod_self _)
        obtain ⟨i, _, rfl⟩ := List.mem_map.mp hy
        exact (List.mem_erase_of_ne hne).mpr
          (List.mem_range.mpr (Nat.mod_lt _ (by omega)))
      have h := tamanho n0 sub
      rw [List.length_erase_of_mem (List.mem_range.mpr hlt), List.length_range,
          List.length_cons, show xs.length = q-1 by simp [xs]] at h
      omega
    · omega
  · left; omega

structure Cert where
  q : Nat
  a : Nat
  fatores : List Nat

def aceita (ja : List Nat) (c : Cert) : Bool :=
  decide (1 < c.q ∧ c.q < 2^256 ∧ produto c.fatores = c.q-1) &&
  (pot c.a c.q 256 (c.q-1) == 1) &&
  c.fatores.all (fun l => ja.contains l && pot c.a c.q 256 ((c.q-1)/l) != 1)

theorem certificado {ja : List Nat} {c : Cert} (anteriores : ∀ q ∈ ja, Primo q)
    (h : aceita ja c = true) : Primo c.q := by
  simp only [aceita, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq, List.all_eq_true,
             List.contains_iff_mem, bne_iff_ne] at h
  obtain ⟨⟨⟨hq, hb, hprod⟩,ha⟩,hf⟩ := h
  have hm : c.q-1 < 2^256 := by omega
  rw [pot_ok _ _ _ _ hm] at ha
  apply lucas hq
  apply ordem hq _ hprod ha
  · intro q hq'
    have hdiv := Nat.lt_of_le_of_lt (Nat.div_le_self (c.q-1) q) hm
    rw [← pot_ok _ _ _ _ hdiv]
    exact (hf q hq').2
  · exact fun q hq' => anteriores q (hf q hq').1

def validar (metas : List Nat) : List Cert → List Nat → Bool
  | [], ja => metas.all (fun q => ja.contains q)
  | c::cs, ja => aceita ja c && validar metas cs (c.q::ja)

theorem cadeia {metas ja : List Nat} {certs : List Cert} (hp : ∀ q ∈ ja, Primo q)
    (ok : validar metas certs ja = true) : ∀ q ∈ metas, Primo q := by
  induction certs generalizing ja with
  | nil =>
    simp only [validar, List.all_eq_true, List.contains_iff_mem] at ok
    exact fun q hq => hp q (ok q hq)
  | cons c cs ih =>
    obtain ⟨hc, ht⟩ := Bool.and_eq_true _ _ |>.mp ok
    apply ih _ ht
    intro q hq
    rcases List.mem_cons.mp hq with rfl | hq
    · exact certificado hp hc
    · exact hp q hq

-- Os mesmos 80 certificados de pratt.csv, com fatores repetidos segundo a multiplicidade.
def arvore : List Cert := [
  ⟨2, 1, []⟩,
  ⟨3, 2, [2]⟩,
  ⟨5, 2, [2, 2]⟩,
  ⟨7, 3, [2, 3]⟩,
  ⟨11, 2, [2, 5]⟩,
  ⟨13, 2, [2, 2, 3]⟩,
  ⟨17, 3, [2, 2, 2, 2]⟩,
  ⟨19, 2, [2, 3, 3]⟩,
  ⟨23, 5, [2, 11]⟩,
  ⟨29, 2, [2, 2, 7]⟩,
  ⟨31, 3, [2, 3, 5]⟩,
  ⟨37, 2, [2, 2, 3, 3]⟩,
  ⟨41, 6, [2, 2, 2, 5]⟩,
  ⟨53, 2, [2, 2, 13]⟩,
  ⟨59, 2, [2, 29]⟩,
  ⟨67, 2, [2, 3, 11]⟩,
  ⟨73, 5, [2, 2, 2, 3, 3]⟩,
  ⟨83, 2, [2, 41]⟩,
  ⟨97, 5, [2, 2, 2, 2, 2, 3]⟩,
  ⟨101, 2, [2, 2, 5, 5]⟩,
  ⟨103, 5, [2, 3, 17]⟩,
  ⟨109, 6, [2, 2, 3, 3, 3]⟩,
  ⟨113, 3, [2, 2, 2, 2, 7]⟩,
  ⟨131, 2, [2, 5, 13]⟩,
  ⟨149, 2, [2, 2, 37]⟩,
  ⟨199, 3, [2, 3, 3, 11]⟩,
  ⟨239, 7, [2, 7, 17]⟩,
  ⟨271, 6, [2, 3, 3, 3, 5]⟩,
  ⟨293, 2, [2, 2, 73]⟩,
  ⟨419, 2, [2, 11, 19]⟩,
  ⟨443, 2, [2, 13, 17]⟩,
  ⟨461, 2, [2, 2, 5, 23]⟩,
  ⟨631, 3, [2, 3, 3, 5, 7]⟩,
  ⟨797, 2, [2, 2, 199]⟩,
  ⟨887, 5, [2, 443]⟩,
  ⟨971, 6, [2, 5, 97]⟩,
  ⟨1373, 2, [2, 2, 7, 7, 7]⟩,
  ⟨1409, 3, [2, 2, 2, 2, 2, 2, 2, 11]⟩,
  ⟨1627, 3, [2, 3, 271]⟩,
  ⟨1871, 14, [2, 5, 11, 17]⟩,
  ⟨2011, 3, [2, 3, 5, 67]⟩,
  ⟨2621, 2, [2, 2, 5, 131]⟩,
  ⟨2657, 3, [2, 2, 2, 2, 2, 83]⟩,
  ⟨2731, 3, [2, 3, 5, 7, 13]⟩,
  ⟨2861, 2, [2, 2, 5, 11, 13]⟩,
  ⟨4051, 10, [2, 3, 3, 3, 3, 5, 5]⟩,
  ⟨4423, 3, [2, 3, 11, 67]⟩,
  ⟨5323, 5, [2, 3, 887]⟩,
  ⟨7723, 3, [2, 3, 3, 3, 11, 13]⟩,
  ⟨9349, 2, [2, 2, 3, 19, 41]⟩,
  ⟨13441, 11, [2, 2, 2, 2, 2, 2, 2, 3, 5, 7]⟩,
  ⟨16699, 3, [2, 3, 11, 11, 23]⟩,
  ⟨20113, 10, [2, 2, 2, 2, 3, 419]⟩,
  ⟨24809, 6, [2, 2, 2, 7, 443]⟩,
  ⟨28181, 2, [2, 2, 5, 1409]⟩,
  ⟨41201, 3, [2, 2, 2, 2, 5, 5, 103]⟩,
  ⟨85831, 3, [2, 3, 5, 2861]⟩,
  ⟨96557, 2, [2, 2, 101, 239]⟩,
  ⟨120233, 3, [2, 2, 2, 7, 19, 113]⟩,
  ⟨305873, 3, [2, 2, 2, 2, 7, 2731]⟩,
  ⟨1206781, 10, [2, 2, 3, 5, 20113]⟩,
  ⟨1627771, 3, [2, 3, 5, 29, 1871]⟩,
  ⟨4681609, 23, [2, 2, 2, 3, 97, 2011]⟩,
  ⟨7240687, 3, [2, 3, 1206781]⟩,
  ⟨13331831, 13, [2, 5, 971, 1373]⟩,
  ⟨44706919, 6, [2, 3, 797, 9349]⟩,
  ⟨107590001, 3, [2, 2, 2, 2, 5, 5, 5, 5, 7, 29, 53]⟩,
  ⟨545358713, 5, [2, 2, 2, 41, 59, 28181]⟩,
  ⟨297159362677, 2, [2, 2, 3, 3, 11, 461, 1627771]⟩,
  ⟨107361793816595537, 3, [2, 2, 2, 2, 16699, 85831, 4681609]⟩,
  ⟨173378833005251801, 6, [2, 2, 2, 5, 5, 2621, 24809, 13331831]⟩,
  ⟨174723607534414371449, 3, [2, 2, 2, 17, 59, 4051, 120233, 44706919]⟩,
  ⟨22149492674086928081353, 5, [2, 2, 2, 3, 5323, 173378833005251801]⟩,
  ⟨132896956044521568488119, 6, [2, 3, 22149492674086928081353]⟩,
  ⟨29047611873442575647497758179, 2, [2, 293, 305873, 545358713, 297159362677]⟩,
  ⟨341948486974166000522343609283189, 2, [2, 2, 3, 3, 3, 109, 29047611873442575647497758179]⟩,
  ⟨255515944373312847190720520512484175977, 3, [2, 2, 2, 7, 7, 11, 1627, 2657, 4423, 41201, 96557, 7240687, 107590001]⟩,
  ⟨205115282021455665897114700593932402728804164701536103180137503955397371, 10, [2, 3, 5, 29, 29, 31, 7723, 132896956044521568488119, 255515944373312847190720520512484175977]⟩,
  ⟨115792089237316195423570985008687907852837564279074904382605163141518161494337, 7, [2, 2, 2, 2, 2, 2, 3, 149, 631, 107361793816595537, 174723607534414371449, 341948486974166000522343609283189]⟩,
  ⟨115792089237316195423570985008687907853269984665640564039457584007908834671663, 3, [2, 3, 7, 13441, 205115282021455665897114700593932402728804164701536103180137503955397371]⟩]

def fatoresK : List Nat := [2,2,2,2,2,149,631,107361793816595537,
  174723607534414371449,341948486974166000522343609283189]

set_option maxHeartbeats 8000000 in
theorem primos : ∀ q ∈ p::n::fatoresK, Primo q := by
  apply cadeia (ja := []) (certs := arvore) (by simp)
  decide +kernel

theorem parametros : p%24=7 ∧ n%24=1 ∧ k*6+1=n ∧ Nat.gcd k 6=2 := by decide +kernel

-- Testemunho da norma, do traço e dos caracteres que identificam a classe c = 7.
def A : Nat := 367917413016453100223835821029139468249
def B : Nat := 303414439467246543595250775667605759171

theorem classe_sete :
    A^2 + B^2 = p + A*B ∧ 2*A+n = p+1+B ∧ (A+B)%3 = 2 ∧ A%2 = 1 ∧ B%2 = 1 ∧
    0 < B ∧ B < p ∧ A < p ∧ 7^((p-1)/2) % p = p-1 ∧
    (B * (1+7^((p-1)/3) % p)) % p = A := by
  rw [← pot_ok 7 p 256 ((p-1)/2) (by decide +kernel),
      ← pot_ok 7 p 256 ((p-1)/3) (by decide +kernel)]
  decide +kernel

theorem sem_coincidencia : Nat.gcd n (p^6-1) = 1 := by decide +kernel

theorem retorno : p^k % n = 1 := by
  rw [← pot_ok p n 256 k (by decide +kernel)]
  decide +kernel

theorem sinal : p^(k/2) % n = n-1 := by
  rw [← pot_ok p n 256 (k/2) (by decide +kernel)]
  decide +kernel

theorem decomposicao : produto fatoresK = k := by decide +kernel

theorem residuos : ∀ q ∈ fatoresK, p^(k/q) % n ≠ 1 := by
  have h : ∀ d ∈ fatoresK, pot p n 256 (k/d) ≠ 1 := by
    simp only [fatoresK, List.forall_mem_cons]
    decide +kernel
  intro q hq
  have hk : k/q < 2^256 := Nat.lt_of_le_of_lt (Nat.div_le_self k q) (by decide +kernel)
  rw [← pot_ok p n 256 _ hk]
  exact h q hq

theorem periodo (j : Nat) : p^j % n = 1 ↔ k ∣ j :=
  ordem (by decide +kernel) (fun q hq => primos q (by simp [hq]))
    decomposicao retorno residuos j

theorem periodo_x (j : Nat) : p^(2*j) % n = 1 ↔ k/2 ∣ j := by
  rw [periodo]
  conv => lhs; lhs; rw [show k = 2*(k/2) by decide +kernel]
  exact Nat.mul_dvd_mul_iff_left (by decide : 0 < 2)

theorem periodo_x3 (j : Nat) : p^(6*j) % n = 1 ↔ k/2 ∣ j := by
  rw [show 6*j = 2*(3*j) by omega, periodo_x]
  have h : Nat.Coprime (k/2) 3 := by decide +kernel
  exact ⟨fun hdiv => h.dvd_of_dvd_mul_left hdiv, fun hdiv =>
    Nat.dvd_trans hdiv (Nat.dvd_mul_left _ _)⟩

theorem sem_rotacao (j : Nat) : p^(3*j) % n = 1 ↔ p^j % n = 1 := by
  rw [periodo, periodo]
  have h : Nat.Coprime k 3 := by decide +kernel
  exact ⟨fun hdiv => h.dvd_of_dvd_mul_left hdiv, fun hdiv =>
    Nat.dvd_trans hdiv (Nat.dvd_mul_left _ _)⟩

end BitcoinPeriodo
