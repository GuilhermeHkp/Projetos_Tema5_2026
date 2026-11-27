"""Reescreve descrições antigas do HISTORICO (que tinham cor=, score=, ...).

Uso (dentro de Back-End):  python -m database.padronizar_historico
Linhas com cor, score, formato antigo, tipo= ou comprimento= na descrição
passam a usar a descrição padronizada da peça (tamanho= e formato=).
"""
from database.connection import get_connection
from services.descricao_padrao import descricao_por_nome


def padronizar() -> int:
    con = get_connection()
    cur = con.cursor()
    try:
        cur.execute(
            "SELECT historico_id, nome_peca FROM HISTORICO "
            "WHERE descricao LIKE %s OR descricao LIKE %s OR descricao LIKE %s "
            "OR descricao LIKE %s OR descricao LIKE %s",
            ("%cor=%", "%score%", "%formato=alto%", "%tipo=%", "%comprimento=%"),
        )
        linhas = cur.fetchall()
        for historico_id, nome in linhas:
            cur.execute(
                "UPDATE HISTORICO SET descricao = %s WHERE historico_id = %s",
                (descricao_por_nome(nome) or None, historico_id),
            )
        con.commit()
        print(f"[OK] {len(linhas)} linha(s) do histórico padronizada(s).")
        return 0
    except Exception as exc:
        con.rollback()
        print(f"[ERRO] {exc}")
        return 1
    finally:
        cur.close()
        con.close()


if __name__ == "__main__":
    raise SystemExit(padronizar())
