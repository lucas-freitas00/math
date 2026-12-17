"use strict";
// Ensaios finitos da etapa 17. Somente inteiros exatos pequenos.
function exigir(ok, contexto) {
    if (!ok) throw new Error("Falha na etapa 17: " + contexto);
}

function intervalo(n) {
    return Array.from({length: n}, (_, i) => i);
}

function mod(x, p) {
    return (x % p + p) % p;
}

// Uma classe por múltiplos não nulos, com primeiro coeficiente não nulo igual a 1.
function classes(n, p, visitar) {
    const a = Array(n).fill(0);
    function cauda(i) {
        if (i === n) return visitar(a);
        for (let x = 0; x < p; x++) {
            a[i] = x;
            cauda(i+1);
        }
        a[i] = 0;
    }
    for (let i = 0; i < n; i++) {
        a[i] = 1;
        cauda(i+1);
        a[i] = 0;
    }
}

function produto(a, b) {
    return a.flatMap(x => b.map(y => [x, y]));
}

function escalar(u, v) {
    let s = 0;
    for (let i = 0; i < u.length; i++) s += u[i]*v[i];
    return s;
}

// Normalização XY. Enumera todo H de grau ≤ r-2 em XYH.
// H arbitrário inclui todos os produtos permitidos (Δ/XY)F.
function painelXY(p, S, r) {
    const s = S.length, T = S.filter(x => x !== 0), n = T.length;
    const expoentes = [];
    for (let a = 0; a <= r-2; a++) {
        for (let b = 0; b <= r-2-a; b++) expoentes.push([a,b]);
    }
    const linhas = produto(T, T).map(([x,y]) =>
        expoentes.map(([a,b]) => x**a*y**b % p));
    let minimo = n*n, total = 0, nulos = 0;
    classes(expoentes.length, p, c => {
        let visiveis = 0;
        for (const l of linhas) visiveis += Number(escalar(c,l) % p !== 0);
        minimo = Math.min(minimo, visiveis);
        nulos += Number(visiveis === 0);
        total++;
    });
    exigir(total === (p**expoentes.length-1)/(p-1), "classes de H");
    exigir(minimo === n*Math.max(0,n-r+2), "mínimo de XYH");
    console.log("XY", p, S.join(","), r, total, minimo, nulos);
}

function painelG(p, S) {
    // det(G) vezes qualquer forma afim em quatro entradas livres.
    const linhas = [];
    for (const [a,b] of produto(S,S)) {
        for (const [c,d] of produto(S,S)) {
            if (mod(a*d-b*c,p)) linhas.push([1,a,b,c,d]);
        }
    }
    let minimo = linhas.length, total = 0;
    classes(5, p, u => {
        let contagem = 0;
        for (const v of linhas) contagem += Number(escalar(u,v) % p !== 0);
        minimo = Math.min(minimo, contagem);
        total++;
    });
    exigir(total === (p**5-1)/(p-1) && minimo > 0, "determinante genérico");
    console.log("G", p, S.join(","), linhas.length, total, minimo);
}

function controles() {
    const S = [0,1,2];
    // X(X-1)(X-2) sobre F3. A identificação de coordenadas muda a hipótese.
    exigir(S.every(x => x*(x-1)*(x-2) === 0), "univariado");
    exigir(S.some(x => x*(x-1) !== 0) && S.some(x => x-2 !== 0), "não vacuidade");
    // Sobre Q, X+Y tem dois zeros suaves com a mesma normal normalizada.
    const T = [-3,-2,1,2,8];
    const g = x => T.reduce((a,y) => a*(x-y), 1);
    const der = x => T.filter(y => y !== x).reduce((a,y) => a*(x-y),1);
    const Z = produto(T,T).filter(([x,y]) => x+y === 0);
    exigir(Z.length === 2 && Z.every(([x,y]) => der(x) === -120 && der(y) === -120),
           "normais");
    // Identidade de grau ≤ 5 em seis nós distintos.
    for (const t of intervalo(6)) exigir(g(t)+g(-t) === -12*(t*t-4)**2, "resto");
    exigir(g(0)+g(0) !== 0, "resto não nulo");
    console.log("controles", "pontos suaves", Z.length, "resto em 0", 2*g(0));
}

function grades() {
    console.log("XY p S r classes minimo_visivel produtos_invisiveis");
    for (const [p,S,rs] of [[3,[0,1,2],[3,4]], [5,[1,2,3],[3,4,5]],
                           [5,[0,1,2,3,4],[5]]]) {
        for (const r of rs) painelXY(p,S,r);
    }
    console.log("G p S matrizes_invertiveis classes minimo_visivel");
    for (const [p,S] of [[3,[0,1,2]], [5,[0,1,2]], [5,[1,2,3]]]) painelG(p,S);
    controles();
}

// Independência por eliminação modular, sem usar a fórmula dos cofatores.
// Uma base de linhas é suficiente. Podemos parar quando o posto chega ao teto.
function inserir(linha, base, p) {
    const v = linha.slice();
    for (let i = 0; i < v.length; i++) {
        const a = v[i];
        if (!a) continue;
        if (!base[i]) {
            let inv = 1;
            while (inv < p && (a*inv)%p !== 1) inv++;
            exigir(inv < p, "pivô não inversível");
            for (let k = i; k < v.length; k++) v[k] = v[k]*inv%p;
            base[i] = v;
            return true;
        }
        for (let k = i; k < v.length; k++) v[k] = mod(v[k]-a*base[i][k],p);
    }
    return false;
}
function combinar(n, k) {
    let a = 1;
    for (let i = 1; i <= k; i++) a = a*(n+1-i)/i;
    return a;
}
function posto(b,p,S) {
    const s = S.length, n = b*b, teto = combinar(n+s-1,s-1);
    const indices = [];
    function incluir(prefixo, inicio) {
        indices.push(prefixo);
        if (prefixo.length === s-1) return;
        for (let i = inicio; i < n; i++) incluir([...prefixo, i], i);
    }
    incluir([],0);
    exigir(indices.length === teto, "número de monômios");
    const base = [];
    let rank = 0;
    // Percorra o cubo por uma permutação afim dos índices.
    const tamanho = s**n;
    for (let j = 0; j < tamanho && rank < teto; j++) {
        let z = ((tamanho-1-j)*(s*17+1)+7)%tamanho;
        const x = [];
        for (let i = 0; i < n; i++) {
            x.push(S[z%s]);
            z = Math.floor(z/s);
        }
        const linhas = [];
        let r = 0;
        for (let i = 0; i < n; i += b) r += Number(inserir(x.slice(i,i+b),linhas,p));
        if (r !== b) continue;
        const aval = indices.map(ii => ii.reduce((a,i) => a*x[i]%p, 1));
        rank += Number(inserir(aval,base,p));
    }
    exigir(rank === teto, "posto na grade invertível");
    console.log("posto", b, p, S.join(","), rank, teto);
}
function postos() {
    console.log("posto b p S observado colunas");
    for (const dados of [[2,2,[0,1]], [2,3,[0,1,2]], [2,5,[1,2,3]],
                         [2,5,[1,2,3,4]], [2,5,[0,1,2,3,4]], [2,7,[1,2,3,4,5]],
                         [3,2,[0,1]], [3,3,[0,1,2]], [3,5,[1,2,3]], [4,2,[0,1]]]) {
        posto(...dados);
    }
}

// Corte sintético de (P¹)^4. Matrizes de multiplicação na torre mônica.
// Para cada raiz ordenada, o novo módulo tem N cópias do anterior.
function zero(n) {
    return Array.from({length:n}, () => Array(n).fill(0));
}
function unidade(n) {
    const I = zero(n);
    for (let i = 0; i < n; i++) I[i][i] = 1;
    return I;
}
function elevar(A, vezes) {
    const n = A.length, B = zero(n*vezes);
    for (let r = 0; r < vezes; r++) {
        for (let i = 0; i < n; i++) {
            for (let j = 0; j < n; j++) B[r*n+i][r*n+j] = A[i][j];
        }
    }
    return B;
}
function mult(A, B, p) {
    const n = A.length, C = zero(n);
    for (let i = 0; i < n; i++) {
        for (let k = 0; k < n; k++) {
            const x = A[i][k];
            if (!x) continue;
            for (let j = 0; j < n; j++) C[i][j] += x*B[k][j];
        }
        for (let j = 0; j < n; j++) C[i][j] %= p;
    }
    return C;
}
function somar(A, B, p) {
    return A.map((r,i) => r.map((x,j) => (x+B[i][j])%p));
}
function igual(A, B) {
    return A.every((r,i) => r.every((x,j) => x === B[i][j]));
}
function quartica(raizes, p) {
    let coef = [1];
    for (const x of raizes) {
        const c = Array(coef.length+1).fill(0);
        coef.forEach((a,i) => { c[i] -= x*a; c[i+1] += a; });
        coef = c.map(v => mod(v,p));
    }
    return coef;
}

function matrizes(coef, p) {
    let a = coef.map(c => [[c]]), xs = [];
    for (let n = 4; n > 0; n--) {
        const r = a[0].length;
        exigir(igual(a[n],unidade(r)), "mônico");
        const X = zero(n*r);
        for (let i = 0; i < (n-1)*r; i++) X[i+r][i] = 1;
        for (let k = 0; k < n; k++) {
            for (let i = 0; i < r; i++) {
                for (let j = 0; j < r; j++) X[k*r+i][(n-1)*r+j] = mod(-a[k][i][j],p);
            }
        }
        xs = xs.map(Y => elevar(Y,n));
        xs.push(X);
        // Divisão sintética por T-X. O resto deve zerar como operador.
        const q = Array(n);
        q[n-1] = unidade(n*r);
        for (let j = n-1; j >= 1; j--) q[j-1] = somar(elevar(a[j],n), mult(X,q[j],p),p);
        exigir(igual(somar(elevar(a[0],n), mult(X,q[0],p),p), zero(n*r)), "divisão");
        a = q;
    }
    exigir(xs.length === 4 && xs.every(X => X.length === 24), "posto");
    for (let i = 0; i < 4; i++) {
        for (let j = 0; j < i; j++) {
            exigir(igual(mult(xs[i],xs[j],p),mult(xs[j],xs[i],p)), "comutação");
        }
    }
    return xs;
}

function permutacoes(v) {
    if (v.length === 0) return [[]];
    return v.flatMap((x,i) => permutacoes(v.filter((_,j) => j !== i)).map(t => [x,...t]));
}

function fibra(raizes, p) {
    const X = matrizes(quartica(raizes,p),p);
    const rotuladas = permutacoes(raizes);
    const distintas = [...new Map(rotuladas.map(x => [x.join(","),x])).values()];
    const mu = 24 / distintas.length;
    let repeticoes = 1;
    for (let i = 0; i < 4; i++) {
        repeticoes *= 1 + raizes.slice(0,i).filter(x => x === raizes[i]).length;
    }
    exigir(mu === repeticoes, "multiplicidade");
    let difere = false, algum = false, testes = 0;
    // Os 24 monômios da base da torre têm expoentes <4,<3,<2,<1.
    function base(i, M, exp) {
        if (i === 4) {
            const tr = M.reduce((a,r,j) => a+r[j],0)%p;
            const avaliar = pontos => pontos.reduce((s,x) => {
                let valor = 1;
                for (let j = 0; j < 4; j++) valor *= x[j]**exp[j];
                return s+valor;
            },0)%p;
            const d = avaliar(distintas);
            exigir(tr === avaliar(rotuladas) && tr === mu*d%p, "traço");
            difere = difere || tr !== d;
            algum = algum || tr !== 0;
            testes++;
            return;
        }
        for (let e = 0; e < 4-i; e++) {
            base(i+1, M, [...exp,e]);
            if (e+1 < 4-i) M = mult(M, X[i], p);
        }
    }
    base(0,unidade(24),[]);
    exigir(testes === 24 && difere === (mu%p !== 1) && algum === (mu%p !== 0),
           "funcionais");
    return [mu !== 1, difere, !algum];
}

function segre() {
    console.log("Segre p fibras repetidas soma_distinta_falhou traco_nulo comparacoes");
    for (const p of [2,3,5,7]) {
        const totais = [0,0,0];
        let n = 0;
        for (let a = 0; a < p; a++)
            for (let b = a; b < p; b++)
                for (let c = b; c < p; c++)
                    for (let d = c; d < p; d++) {
                        const info = fibra([a,b,c,d],p);
                        info.forEach((v,i) => totais[i] += Number(v));
                        n++;
                    }
        exigir(n === p*(p+1)*(p+2)*(p+3)/24, "quarticas cindidas");
        console.log("Segre", p, n, ...totais, n*24);
    }
}

function deformacao() {
    // f=((T-1)²-t)(T-2)(T-3). Não usamos raízes para construir os operadores.
    const p = 101;
    let naoCindidas = 0, repetidas = 0;
    for (let t = 0; t < p; t++) {
        const coef = [6-6*t,5*t-17,17-t,-7,1].map(v => mod(v,p));
        const X = matrizes(coef,p)[0];
        const X2 = mult(X,X,p);
        const tr = X2.reduce((s,row,i) => s+row[i],0)%p;
        exigir(tr === (90+12*t)%p, "traço deformado");
        const r = intervalo(p).find(x => (x*x-t)%p === 0);
        if (r === undefined) {
            naoCindidas++;
            continue;
        }
        const a = [mod(1-r,p),mod(1+r,p),2,3];
        exigir(quartica(a,p).every((v,i) => v === coef[i]), "coeficientes");
        repetidas += Number(new Set(a).size < 4);
        const ps = permutacoes(a);
        exigir(ps.reduce((s,x) => s+x[0]**2,0)%p === tr, "deformação cindida");
        if (t === 0) {
            const unicas = [...new Map(ps.map(x => [x.join(","),x])).values()];
            const d = unicas.reduce((s,x) => s+x[0]**2,0);
            exigir(unicas.length === 12 && d === 45 && tr === 90, "fibra dupla");
            console.log("t=0 pontos", unicas.length, "traco", tr, "distinta", d);
        }
    }
    exigir(naoCindidas === 50 && repetidas === 3, "família");
    console.log("deformacao", p, "nao_cindidas", naoCindidas, "repetidas", repetidas);
}

// Arcos formais sobre Q. Cada vetor [a,b,c] significa at+bt²+ct³.
function conv(A,B) {
    const C = Array(A.length+B.length-1).fill(0);
    for (let i = 0; i < A.length; i++) {
        for (let j = 0; j < B.length; j++) C[i+j] += A[i]*B[j];
    }
    return C;
}
function ordem(A) {
    const i = A.findIndex(x => x !== 0);
    return i < 0 ? Infinity : i;
}
function arcos() {
    const v = [-2,-1,0,1,2];
    const curvas = produto(v,v).flatMap(([a,b]) => v.map(c => [0,a,b,c]));
    let n = 0;
    for (const x of curvas) {
        for (const y of curvas) {
            const m = Math.min(ordem(x), ordem(y));
            if (!Number.isFinite(m)) continue;
            const x2 = conv(x,x), y2 = conv(y,y);
            const H = x2.map((a,i) => a+y2[i]);
            exigir(ordem(H) === 2*m && ordem(conv(x2,x)) > ordem(H), "arco real");
            n++;
        }
    }
    // Arco complexo x=t, y=it+t³ sobre Q[i], em partes real e imaginária.
    const x = [0,1,0,0], u = [0,0,0,1], vIm = x;
    const re = conv(u,u), im = conv(u,vIm).map(a => 2*a);
    const h = conv(x,x).map((a,i) => a+re[i]-conv(vIm,vIm)[i]);
    const polo = Math.min(ordem(h),ordem(im))-ordem(conv(conv(x,x),x));
    exigir(n === 15624 && polo === 1, "arco complexo");
    console.log("arcos_reais", n, "ordem_do_polo_complexo", polo);
}

grades();
postos();
segre();
deformacao();
arcos();
