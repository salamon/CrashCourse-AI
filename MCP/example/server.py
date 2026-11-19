import sqlite3
from contextlib import closing
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

mcp = MCPServer("pedidos", version="1.0.0")
BANCO = Path(__file__).resolve().with_name("loja.db")


@mcp.tool()
def consultar_pedido(numero: int) -> dict[str, str | int]:
    """Consulta produto, tamanho e status de um pedido pelo número."""
    with closing(sqlite3.connect(f"{BANCO.as_uri()}?mode=ro", uri=True)) as conexao:
        conexao.row_factory = sqlite3.Row
        pedido = conexao.execute(
            "SELECT numero, produto, tamanho, status FROM pedidos WHERE numero = ?",
            (numero,),
        ).fetchone()

    if pedido is None:
        raise ToolError(f"Pedido {numero} não encontrado. Confira o número do pedido.")

    return dict(pedido)


if __name__ == "__main__":
    mcp.run(transport="stdio")
