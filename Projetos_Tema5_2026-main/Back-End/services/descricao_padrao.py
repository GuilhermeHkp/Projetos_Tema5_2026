"""Descrição padronizada das peças no histórico.

Não usa cor, score nem medidas tiradas da imagem (área da caixa no frame),
que mudavam com a iluminação e a distância da câmera. A descrição vem sempre
do catálogo, em português, no formato:

    tamanho=grande, formato=alongado, ponta em cruz

- tamanho: pelo "NNcm" do nome da classe do modelo
           (até 2 cm = pequeno, até 5 cm = médio, acima = grande)
- formato: fixo para cada tipo de peça (tabela FORMATO_POR_TIPO abaixo)

Para mudar os valores, edite as constantes abaixo.
"""
import re

# Prefixo do nome técnico da classe -> formato da peça.
FORMATO_POR_TIPO = {
    "chave_fenda": "alongado, ponta chata",
    "chave_phillips": "alongado, ponta em cruz",
    "chave_inglesa": "alongado, com mandíbula ajustável",
    "prego": "cilíndrico, com ponta e cabeça",
    "parafuso": "cilíndrico, com rosca",
    "porca": "sextavado",
}

_CM_RE = re.compile(r"(\d+(?:_\d+)?)cm$")


def tamanho_por_cm(cm):
    if cm <= 2:
        return "pequeno"
    if cm <= 5:
        return "médio"
    return "grande"


def _cm_do_nome(raw_name):
    """'parafuso_3_5cm' -> 3.5 ; sem 'cm' no nome -> None."""
    m = _CM_RE.search(str(raw_name).strip().casefold())
    return float(m.group(1).replace("_", ".")) if m else None


def _formato_do_nome(raw_name):
    chave = str(raw_name).strip().casefold()
    for prefixo, formato in FORMATO_POR_TIPO.items():
        if chave.startswith(prefixo):
            return formato
    return None


def descricao_padrao(raw_name, grupo=None):
    """Monta a descrição padronizada a partir do nome técnico da classe.

    Classe desconhecida (sem tamanho nem formato no catálogo) devolve string
    vazia; o nome da peça já aparece na coluna própria do histórico.
    O parâmetro ``grupo`` é mantido só por compatibilidade e não é usado.
    """
    partes = []
    cm = _cm_do_nome(raw_name)
    if cm is not None:
        partes.append(f"tamanho={tamanho_por_cm(cm)}")
    formato = _formato_do_nome(raw_name)
    if formato:
        partes.append(f"formato={formato}")
    return ", ".join(partes)


# Nome exibido -> classe técnica representativa. Usado só para reescrever
# linhas antigas do histórico (database/padronizar_historico.py).
REPRESENTANTE_POR_NOME = {
    "Chave de fenda": "chave_fenda_15cm",
    "Chave Phillips": "chave_phillips",  # nome antigo, sem medida
    "Chave Phillips 19cm": "chave_phillips_19cm",
    "Chave Phillips 21cm": "chave_phillips_21cm",
    "Chave inglesa": "chave_inglesa_15cm",
    "Prego": "prego_3cm",
    "Parafuso": "parafuso_3_5cm",
    "Porca sextavada": "porca_1cm",
}


def descricao_por_nome(nome_exibido):
    raw = REPRESENTANTE_POR_NOME.get(nome_exibido)
    return descricao_padrao(raw) if raw else ""
