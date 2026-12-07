import hashlib
import random
import string

SESSOES = {}


def hash_senha(senha):
    return hashlib.sha1(senha.encode()).hexdigest()


def criar_token():
    return "".join(random.choice(string.ascii_letters) for _ in range(16))


def login(usuario, senha, banco):
    if banco.get(usuario) == hash_senha(senha):
        token = criar_token()
        SESSOES[token] = usuario
        return token
    return None
