/* O teste usa as primitivas internas da mesma revisão que bench_internal.c. */
#include "secp256k1.c"
#include "potencias.h"

struct caso { unsigned char c[32], y[32]; int existe; };
#include "campo.h"

#define N_CASOS (sizeof(amostras)/sizeof(amostras[0]))
static secp256k1_fe entradas[N_CASOS];

static int binaria(secp256k1_fe *r, const secp256k1_fe *a) {
    size_t i;
    secp256k1_fe t = *a;
    for (i = 0; i < sizeof(bits) - 1; ++i) {
        secp256k1_fe_sqr(&t, &t);
        if (bits[i] == '1') secp256k1_fe_mul(&t, &t, a);
    }
    *r = t;
    secp256k1_fe_sqr(&t, r);
    return secp256k1_fe_equal(&t, a);
}

typedef int (*raiz)(secp256k1_fe *, const secp256k1_fe *);
static const raiz metodos[] = {
    secp256k1_fe_sqrt, controle, alt1, alt2, alt3, alt4, binaria
};

void conferir_campo(void) {
    size_t i, j;
    unsigned char bytes[32];
    for (i = 0; i < N_CASOS; ++i) {
        CHECK(secp256k1_fe_set_b32_limit(&entradas[i], amostras[i].c));
        for (j = 0; j < sizeof(metodos)/sizeof(metodos[0]); ++j) {
            secp256k1_fe r;
            CHECK(metodos[j](&r, &entradas[i]) == amostras[i].existe);
            secp256k1_fe_normalize(&r);
            secp256k1_fe_get_b32(bytes, &r);
            CHECK(memcmp(bytes, amostras[i].y, 32) == 0);
        }
    }
    printf("casos_campo=%zu metodos=%zu\n", N_CASOS, sizeof(metodos)/sizeof(metodos[0]));
}

/* O cronômetro abrange só as chamadas repetidas sobre cinco entradas válidas. */
int repetir_campo(int metodo, int repeticoes) {
    int i, soma = 0;
    secp256k1_fe r;
    raiz f = metodos[metodo];
    for (i = 0; i < repeticoes; ++i) soma += f(&r, &entradas[i % 5]);
    return soma;
}
