// Conformidade BIP 340, chaves efêmeras. Somente dados públicos via pipe ao segundo verificador.
#include <secp256k1.h>
#include <secp256k1_extrakeys.h>
#include <secp256k1_schnorrsig.h>
#include <errno.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/random.h>
#include <unistd.h>
#include <sys/stat.h>

enum { TOTAL = 32 };
static const size_t tamanhos[] = {0, 1, 17, 32, 33, 64, 100, 255};
typedef struct {
    unsigned char pk[32], msg[255], sig[64];
    size_t n;
} Caso;

static void exigir(int cond) {
    if (!cond) { fputs("Falha no controle BIP 340\n", stderr); exit(EXIT_FAILURE); }
}

static void aleatorio(unsigned char *ptr, size_t n) {
    while (n) {
        ssize_t recebido = getrandom(ptr, n, 0);
        if (recebido < 0 && errno == EINTR) continue;
        exigir(recebido > 0);
        n -= (size_t)recebido;
        ptr += recebido;
    }
}

static void gerar(secp256k1_context *ctx, Caso *c, size_t n) {
    unsigned char segredo[32], aux[32];
    secp256k1_keypair par;
    secp256k1_xonly_pubkey ponto;
    do {
        aleatorio(segredo, sizeof segredo);
    } while (!secp256k1_ec_seckey_verify(ctx, segredo));
    exigir(secp256k1_keypair_create(ctx, &par, segredo));
    explicit_bzero(segredo, sizeof segredo);
    exigir(secp256k1_keypair_xonly_pub(ctx, &ponto, NULL, &par));
    exigir(secp256k1_xonly_pubkey_serialize(ctx, c->pk, &ponto));
    c->n = n;
    aleatorio(c->msg, n);
    aleatorio(aux, sizeof aux);
    secp256k1_schnorrsig_extraparams opt = SECP256K1_SCHNORRSIG_EXTRAPARAMS_INIT;
    opt.ndata = aux;
    exigir(secp256k1_schnorrsig_sign_custom(ctx, c->sig, c->msg, n, &par, &opt));
    explicit_bzero(&par, sizeof par);
    explicit_bzero(aux, sizeof aux);
}

static void decidir(const secp256k1_context *ctx, const Caso *c, int esperado) {
    secp256k1_xonly_pubkey pub;
    exigir(secp256k1_xonly_pubkey_parse(ctx, &pub, c->pk));
    int ok = secp256k1_schnorrsig_verify(ctx, c->sig, c->msg, c->n, &pub);
    exigir(ok == esperado);
    exigir(putchar(ok) != EOF && putchar((int)c->n) != EOF);
    exigir(fwrite(c->pk, 1, 32, stdout) == 32);
    exigir(fwrite(c->sig, 1, 64, stdout) == 64);
    exigir(fwrite(c->msg, 1, c->n, stdout) == c->n);
}

int main(void) {
    struct stat canal;
    exigir(fstat(STDOUT_FILENO, &canal) == 0 && S_ISFIFO(canal.st_mode));
    secp256k1_context *ctx = secp256k1_context_create(SECP256K1_CONTEXT_NONE);
    unsigned char seed[32];
    aleatorio(seed, sizeof seed);
    exigir(secp256k1_context_randomize(ctx, seed));
    explicit_bzero(seed, sizeof seed);
    Caso casos[TOTAL] = {0};
    for (size_t i = 0; i < TOTAL; i++)
        gerar(ctx, casos+i, tamanhos[i % (sizeof tamanhos / sizeof tamanhos[0])]);
    for (size_t i = 0; i < TOTAL; i++) {
        Caso c = casos[i];
        decidir(ctx, &c, 1);
        if (!c.n) c.n = 1;
        c.msg[0] ^= 1;
        decidir(ctx, &c, 0);
        c = casos[i];
        c.sig[63] ^= 1;
        decidir(ctx, &c, 0);
        c = casos[i];
        memcpy(c.pk, casos[(i+1)%TOTAL].pk, sizeof c.pk);
        decidir(ctx, &c, 0);
    }
    secp256k1_context_destroy(ctx);
    exigir(fflush(stdout) == 0);
    return 0;
}
