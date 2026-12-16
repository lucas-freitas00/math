/* Teste de conformidade e medição de operações sobre vetores públicos fixos. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <secp256k1.h>
#include <secp256k1_extrakeys.h>
#include <secp256k1_schnorrsig.h>

struct vetor {
    unsigned char x[32], sig[64], msg[100];
    size_t n;
    int ponto, aceita;
};
#include "publicos.h"

void conferir_campo(void);
int repetir_campo(int metodo, int repeticoes);

static secp256k1_xonly_pubkey prontas[5];
#ifndef SO_API
static const char *const nomes[] = {
    "oficial", "controle", "alt1", "alt2", "alt3", "alt4", "binaria",
    "ponto", "verificar", "completa"
};
enum { N = sizeof(nomes) / sizeof(nomes[0]) };
#endif

static void conferir_bip(void) {
    const secp256k1_context *ctx = secp256k1_context_static;
    int pontos = 0, aceitas = 0;
    size_t i;
    for (i = 0; i < sizeof(bip)/sizeof(bip[0]); ++i) {
        const struct vetor *v = &bip[i];
        secp256k1_xonly_pubkey pk;
        int p = secp256k1_xonly_pubkey_parse(ctx, &pk, v->x);
        int ok = p && secp256k1_schnorrsig_verify(ctx, v->sig, v->msg, v->n, &pk);
        if (p != v->ponto || ok != v->aceita) {
            fprintf(stderr, "Divergência no vetor %zu\n", i);
            exit(1);
        }
        if (i < 5) prontas[i] = pk;
        pontos += p;
        aceitas += ok;
        printf("vetor=%02zu ponto=%d aceita=%d bytes=%zu\n", i, p, ok, v->n);
    }
    printf("vetores=%zu pontos=%d aceitas=%d\n", i, pontos, aceitas);
}

static int repetir(int k, int n) {
    const secp256k1_context *ctx = secp256k1_context_static;
    int i, total = 0;
#ifndef SO_API
    if (k < 7) return repetir_campo(k, n);
#endif
    for (i = 0; i < n; ++i) {
        const struct vetor *v = &bip[i % 5];
        secp256k1_xonly_pubkey pk;
        if (k == 7) {
            total += secp256k1_xonly_pubkey_parse(ctx, &pk, v->x);
        } else if (k == 8) {
            total += secp256k1_schnorrsig_verify(ctx, v->sig, v->msg, v->n, &prontas[i % 5]);
        } else {
            total += secp256k1_xonly_pubkey_parse(ctx, &pk, v->x)
                  && secp256k1_schnorrsig_verify(ctx, v->sig, v->msg, v->n, &pk);
        }
    }
    return total;
}

static int64_t agora(void) {
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC, &t) != 0) exit(1);
    return (int64_t)t.tv_sec * 1000000000 + t.tv_nsec;
}

#ifdef SO_API
int main(void) {
    int k;
    conferir_bip();
    for (k = 7; k <= 9; ++k) if (repetir(k, 250) != 250) return 1;
    for (k = 7; k <= 9; ++k) {
        int n = k == 7 ? 6000 : 2000;
        int64_t inicio = agora();
        int ok = repetir(k, n);
        int64_t duracao = agora() - inicio;
        if (ok != n || duracao <= 0) return 1;
        printf("%lld\n", (long long)duracao);
    }
    return 0;
}
#else
int main(int argc, char **argv) {
    int r, j;
    conferir_campo();
    conferir_bip();
    if (argc == 1) return 0;
    if (argc != 2 || strcmp(argv[1], "--medir") != 0) return 2;
    for (j = 0; j < N; ++j) if (repetir(j, 250) != 250) return 1;
    printf("rodada,posicao,metodo,chamadas,total_ns\n");
    for (r = 0; r < 2*N; ++r) {
        for (j = 0; j < N; ++j) {
            int k = (r + (r < N ? j : N - j)) % N;
            int n = k < 8 ? 6000 : 2000;
            int64_t inicio = agora();
            int ok = repetir(k, n);
            int64_t duracao = agora() - inicio;
            if (ok != n || duracao <= 0) return 1;
            printf("%d,%d,%s,%d,%lld\n", r + 1, j + 1, nomes[k], n, (long long)duracao);
        }
    }
    return 0;
}
#endif
