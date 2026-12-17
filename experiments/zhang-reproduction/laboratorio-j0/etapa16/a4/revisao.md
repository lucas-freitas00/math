# Revisão independente de A3

**Sem divergência no domínio declarado.** A3-C vale para subespaços lineares. Em A3-E, comparar os termos de índices 0 e 1 basta porque a translação conserva índices distintos. A3-R precisa de $V=V^\perp$.

Para verificar A3-R sem a matriz sistemática, use as colunas $(u_i,v_i)$ de uma base por linhas. O sistema nas diagonais tem colunas $(u_i^2,u_iv_i,v_i^2)$. Cada menor de ordem três é, a menos de sinal, o produto dos três menores de ordem dois originais. Logo há $\ell$ soluções se aparecem três direções projetivas ou mais, e $\ell^2$ se aparecem só duas. Coluna nula implicaria que um vetor coordenado pertence a $V^\perp=V$, absurdo.

No segundo caso uma mudança de base dá duas linhas de suportes disjuntos. Cada suporte tem pelo menos dois índices por isotropia. Há três partições em pares e duas escolhas de raiz de $-1$ por par se $\ell\equiv1\bmod4$. Assim **exatamente 12** planos têm duas fases livres nesse caso, e nenhum se $\ell\equiv3\bmod4$.

O total é $2(\ell+1)$. Na base hiperbólica do §16 a forma é $2(xz+yw)$, o dobro do determinante de uma matriz com linhas $(x,y)$ e $(-w,z)$. Duas matrizes de posto um com soma singular compartilham imagem ou núcleo, pois de outro modo a soma seria invertível. Fixar a imagem ou o núcleo dá duas famílias de $\ell+1$ planos.

Enumerei pares de pontos projetivos isotrópicos ortogonais, dedupliquei pelos seis menores normalizados e conferi $\ell(\ell+1)/2$ pares em cada plano. Para $\ell=5,7,11,13,17,19,23,29$ obtive respectivamente 12, 0, 0, 12, 12, 0, 0, 12 planos com duas fases livres. Em 13 sobram 16 com uma fase livre.

**Fronteira.** No plano coordenado $\langle e_1,e_2\rangle$ da base usual, o grafo vazio sugeriria $\ell^4$ escolhas. A igualdade das somas impõe $s_1=s_2=0$ e deixa só $\ell^2$. Esse plano não é auto-ortogonal. As contagens acima abrangem todos os planos auto-ortogonais, enquanto a família parametrizada no §16 contém apenas parte deles.
