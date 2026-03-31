Quero que você implemente, em Python, um projeto DIDÁTICO de RSA para criptografar e descriptografar uma mensagem simples: "ab".

Objetivo:
- Demonstrar o funcionamento do algoritmo RSA de forma clara.
- Trabalhar com uma implementação educacional usando números pequenos, com foco em entendimento.
- O projeto deve mostrar geração de chaves, criptografia, descriptografia e explicação prática das partes do algoritmo.

Requisitos técnicos:
1. Linguagem:
   - Python 3.
   - Código simples, limpo e modularizado.

2. Estrutura do projeto:
   - Separe o código em módulos/arquivos.
   - Exemplo de organização aceitável:
     - main.py
     - rsa_core.py
     - utils.py
     - README.md
     - tests/ ou arquivo de teste separado
   - Não deixar tudo em um único arquivo gigante.

3. Funcionalidade:
   - O programa deve permitir interação pelo terminal.
   - Deve possuir menu simples, por exemplo:
     1 - Gerar chaves RSA
     2 - Criptografar mensagem
     3 - Descriptografar mensagem
     4 - Demonstrar exemplo completo com "ab"
     5 - Sair
   - O fluxo deve ser fácil de entender para fins acadêmicos.

4. RSA didático:
   - Usar uma implementação educacional de RSA com valores pequenos.
   - O projeto deve deixar claro que isso NÃO é seguro para uso real.
   - Quero foco em explicar:
     - escolha de p e q
     - cálculo de n
     - cálculo de phi(n)
     - escolha de e
     - cálculo de d
     - chave pública
     - chave privada
   - Mostrar esses valores no terminal durante a demonstração.

5. Mensagem:
   - A mensagem principal de demonstração deve ser "ab".
   - Pode converter cada caractere para inteiro via ASCII/Unicode básico.
   - Criptografar e descriptografar corretamente.
   - Mostrar no terminal:
     - mensagem original
     - representação numérica
     - mensagem criptografada
     - mensagem descriptografada

6. Sobre “16 bits”:
   - Faça uma versão didática compatível com a ideia de trabalhar com números pequenos.
   - Se houver limitação matemática do tamanho do bloco/mensagem em relação ao módulo n, trate isso corretamente.
   - Se necessário, criptografe caractere por caractere ou em blocos pequenos.
   - Explique isso no README e nos comentários do código.

7. Qualidade do código:
   - Criar funções bem separadas, por exemplo:
     - verificar_primo(...)
     - mdc(...)
     - inverso_modular(...)
     - gerar_chaves(...)
     - texto_para_blocos(...)
     - blocos_para_texto(...)
     - criptografar(...)
     - descriptografar(...)
   - Código legível, com nomes bons e comentários objetivos.
   - Evite complexidade desnecessária.

8. README:
   - Criar um README.md simples e direto.
   - Explicar:
     - o que o projeto faz
     - como executar
     - como usar pelo terminal
     - observação de que é uma implementação educacional/insegura para produção
     - resumo rápido de como o RSA funciona nesse projeto

9. Testes obrigatórios:
   - SEMPRE teste todo código que implementar dentro do meu repositório.
   - Após criar ou alterar arquivos, execute os testes/local checks antes de finalizar.
   - Crie testes automáticos simples para validar:
     - geração de chaves
     - criptografia e descriptografia de "ab"
     - descriptografia retornando exatamente a mensagem original
   - Se não houver framework configurado, pode usar unittest do Python.
   - Também pode incluir um teste de execução principal, se fizer sentido.

10. Validação obrigatória antes de concluir:
   - Execute os testes.
   - Corrija qualquer erro encontrado.
   - Só finalize quando o projeto estiver rodando corretamente.
   - No fim, informe exatamente:
     - arquivos criados
     - como executar
     - quais testes foram rodados
     - resultado dos testes

11. Entrega esperada:
   - Projeto completo no repositório.
   - Código modularizado.
   - Interação via terminal.
   - README simples.
   - Testes funcionando.
   - Demonstração real da mensagem "ab" sendo criptografada e descriptografada.

Importante:
- Não quero apenas explicação teórica.
- Quero implementação funcional.
- Não pule a etapa de teste.
- Teste tudo que você escrever dentro do repositório antes de encerrar.
- Se encontrar qualquer problema de modelagem do RSA didático com 16 bits, resolva da forma mais correta possível e documente claramente a decisão.