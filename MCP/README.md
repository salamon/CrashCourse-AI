# MCP na prática

Uma pessoa quer saber se o pedido dela já foi enviado. Como um aplicativo de IA consulta o status registrado pela loja? Neste projeto, você vai ver como o Model Context Protocol (MCP) permite que um aplicativo descubra e chame uma ferramenta de consulta.

1. Leia os [slides](slides_mcp.pdf) para entender por que o MCP existe, onde ele se encaixa em uma aplicação e como suas peças se conectam.
2. Faça o [laboratório de consulta de pedidos](example/README.md). Você vai chamar uma ferramenta pelo MCP Inspector, consultar um pedido em SQLite e conferir como a resposta muda quando o status é atualizado no banco.
