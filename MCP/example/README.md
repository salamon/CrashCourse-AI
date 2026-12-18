# MCP na prática: consultando pedidos da loja

**Meu pedido 42 já foi enviado?** Nesta prática, você vai descobrir uma ferramenta
MCP, consultar o pedido e verificar como a resposta muda quando o dado muda no SQLite.

O server expõe uma ferramenta, `consultar_pedido(numero)`, que consulta o banco
SQLite `loja.db`. O banco já vem pronto. Todos os dados são fictícios.

O laboratório cobre a primeira pergunta do cenário da loja, sobre o status de
um pedido. A consulta de estoque, a busca na política de trocas e a criação de
uma troca são exemplos conceituais dos slides.

| Número | Produto | Tamanho | Status |
| --- | --- | --- | --- |
| 42 | Camiseta azul | M | enviado |
| 43 | Camiseta preta | G | em separação |
| 44 | Camiseta branca | P | entregue |

## 1. Preparar o ambiente

Você precisa do Git e pode usar qualquer versão do Python a partir da 3.11.
Para usar o [MCP Inspector](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector),
instale também uma versão compatível do Node.js (22.23.4+, 24.22.1+ ou 26.12.1+
nas linhas suportadas), que inclui `npx`. A instalação das dependências Python
e a primeira execução do Inspector precisam de internet.

Se ainda não tiver uma cópia do repositório, clone-o com o Git.

```bash
git clone https://github.com/salamon/CrashCourse-AI.git
```

Abra um terminal na pasta `CrashCourse-AI/MCP/example` e escolha uma das opções
abaixo.

### Opção A — Conda

No Windows, use o Anaconda Prompt ou um terminal já configurado para o Conda.
Se ainda não tiver um ambiente para o repositório, crie um com Python 3.13.
Você pode reutilizá-lo nos demais tópicos.

```powershell
conda create -n crashcourse-ai python=3.13
```

Ative o ambiente e instale as dependências do laboratório:

```bash
conda activate crashcourse-ai
python -m pip install -r requirements.txt
```

### Opção B — venv

Crie um ambiente na pasta `.venv`. Em macOS ou Linux, use `python3` para
criá-lo caso o comando `python` ainda não esteja disponível.

```bash
python -m venv .venv
```

No Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Se o PowerShell bloquear a ativação, use o Prompt de Comando do Windows:

```cmd
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

Em macOS ou Linux (Bash ou Zsh):

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Mantenha o ambiente escolhido ativado nos próximos comandos.

O exemplo usa o SDK Python MCP **2.3.0** e tem como referência a especificação
**2026-07-28**. A compatibilidade com versões anteriores depende do host e do SDK.

## 2. Descobrir e chamar a ferramenta no Inspector

Abra [server.py](server.py) e localize `consultar_pedido`. Para conferir a
inicialização, execute `python server.py`. O servidor aguarda mensagens por
`stdio`. Pressione Ctrl+C para encerrar esse processo antes de iniciar o
Inspector, que abre sua própria conexão com o servidor.

Inicie o MCP Inspector para chamar a ferramenta diretamente, sem modelo ou chave
de API.

```bash
npx @modelcontextprotocol/inspector@2.16.0 python server.py --protocol-era modern
```

Se o `npx` pedir confirmação para instalar o Inspector pela primeira vez,
confirme. Abra o endereço exibido no terminal. Na aba **Servers**, ative a
conexão **python**. Em **Tools**, selecione `consultar_pedido`, informe `42`
no campo do número do pedido e clique em **Execute Tool**.

Em **Servers → Connection Info**, confira a revisão `2026-07-28` e as
capacidades recebidas na descoberta do servidor. No painel **Protocol**, expanda
uma chamada `tools/call` para ver o campo `_meta` da requisição.

O resultado estruturado esperado é:

```json
{
  "numero": 42,
  "produto": "Camiseta azul",
  "tamanho": "M",
  "status": "enviado"
}
```

Consulte também o pedido `43`. Depois, consulte `999`: a ferramenta retorna
um erro com `isError: true` e informa que o pedido não foi encontrado.

## 3. Alterar o pedido e consultar de novo

Com o Inspector ainda aberto, use outro terminal na pasta `MCP/example` e
ative o ambiente escolhido no passo 1. Altere o status do pedido 42 no banco:

```bash
python -c "import sqlite3; c = sqlite3.connect('loja.db'); c.execute('UPDATE pedidos SET status = ? WHERE numero = ?', ('entregue', 42)); c.commit(); c.close()"
```

No Inspector, chame `consultar_pedido` novamente com `numero` igual a `42`.
O campo `status` agora deve mostrar `entregue`. O server consulta o SQLite a cada
chamada, então você pode repetir a consulta sem reiniciá-lo.

**O que observar:** o valor novo veio do SQLite. O MCP permitiu que o Inspector
descobrisse e chamasse a mesma ferramenta nas duas consultas.

Em um clone do repositório, execute o comando abaixo na raiz para restaurar a
cópia versionada de `loja.db`. O comando descarta as alterações locais no banco
de demonstração.

```bash
git restore -- MCP/example/loja.db
```

## Como as peças se conectam

O Inspector atua como client MCP. Ele lista a ferramenta e envia o número do
pedido ao server. O server executa um `SELECT` parametrizado no SQLite e devolve
os dados do pedido.

O número do pedido é um parâmetro. O SQL fica definido no server.
O caminho do banco é relativo a `server.py`, independentemente da pasta de onde o host inicia o processo.
O server abre o banco apenas para leitura. As alterações da demonstração são feitas pelo terminal.

Este exemplo tem apenas dados fictícios e não implementa autenticação.
Na loja real, o server também precisaria verificar se o usuário pode acessar o pedido solicitado.

## Extensão opcional: consultar usando um modelo

O **host MCP** é o aplicativo em que você conversa com o modelo. Aqui vamos usar
o **VS Code com GitHub Copilot**. O VS Code inicia `server.py` na sua máquina e
conecta o chat à ferramenta `consultar_pedido`. Com `stdio`, o client MCP do
aplicativo troca mensagens com o processo Python pela entrada e saída padrão.
A configuração usa um comando para iniciar o processo.

### Configurar no VS Code

1. Abra a pasta do repositório clonado no VS Code e entre no GitHub Copilot.
   [Configuração do Copilot no VS Code](https://code.visualstudio.com/docs/setup/copilot).
2. No terminal com o ambiente escolhido no passo 1 ativado, obtenha o caminho
   completo do Python que tem o SDK MCP instalado:

   ```bash
   python -c "import sys; print(sys.executable)"
   ```

3. No VS Code, abra o arquivo de configuração pessoal do Copilot,
   `~/.copilot/mcp-config.json`. No Windows, abra a pasta
   `%USERPROFILE%\.copilot` no Explorador de Arquivos. Crie a pasta e o arquivo
   se ainda não existirem. Se você configurou `COPILOT_HOME`, use essa pasta
   para localizar `mcp-config.json`.
   [Referência da configuração MCP do Copilot](https://code.visualstudio.com/docs/agents/reference/mcp-configuration#configuration-file).
4. Cole o JSON abaixo e substitua os dois caminhos pelos da sua máquina.
   Use em `command` o caminho mostrado no passo 2 e em `args` o caminho completo
   de `MCP/example/server.py`. Com `venv`, o executável costuma ficar em
   `MCP/example/.venv/Scripts/python.exe` no Windows ou em
   `MCP/example/.venv/bin/python` no macOS e no Linux. No Windows, você pode
   escrever os caminhos com `/` no JSON, como no exemplo. Se o arquivo já tem
   um objeto `mcpServers`, acrescente a entrada `pedidos` dentro dele.

   ```json
   {
     "mcpServers": {
       "pedidos": {
         "type": "stdio",
         "command": "C:/caminho/anaconda3/envs/crashcourse-ai/python.exe",
         "args": ["C:/caminho/CrashCourse-AI/MCP/example/server.py"],
         "tools": ["consultar_pedido"]
       }
     }
   }
   ```

### Fazer a consulta no chat

Abra uma nova sessão de chat que execute na sua máquina e selecione **Copilot**.
Para conferir a configuração, abra a Paleta de Comandos (`Ctrl+Shift+P` ou
`Cmd+Shift+P` no macOS), execute `Chat: Open Customizations` e procure
`pedidos` em **MCP Servers**. [Gerenciar servidores MCP no VS Code](https://code.visualstudio.com/docs/agent-customization/mcp-servers#manage-an-existing-server).

Pergunte no chat:

> Qual é o status atual do pedido 42? Use a ferramenta MCP `consultar_pedido`
> do servidor `pedidos`.

Se o Copilot pedir aprovação para a chamada, confirme a consulta. Expanda a
chamada no chat e confira se ela usou `consultar_pedido` com `numero: 42`.
O resultado deve mostrar `enviado` com o banco restaurado, ou `entregue` se
você manteve a alteração do passo 3.

## Referências

- [Primeiros passos com o SDK Python v2](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/)
- [Execução e MCP Inspector](https://py.sdk.modelcontextprotocol.io/run/)
- [Erros de ferramentas](https://py.sdk.modelcontextprotocol.io/servers/handling-errors/)
- [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
