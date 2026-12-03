# Introdução:

O **White_Rectangle** foi pensado para quem quer montar interfaces em Python sobre o [Flet](https://github.com/flet-dev/flet) escrevendo menos código repetitivo de estrutura e focando mais no comportamento das telas.

Em vez de ficar passando referências de controles por todo o código ou montando árvores de layout verbosas, o fluxo gira em torno de poucos pontos claros:

- **Janelas e blocos (`set`):** você define o que existe na tela e onde cada elemento mora.
- **Identificação por nome (`name`):** cada componente ou janela recebe um nome para ser alterado (`mod`) ou consultado (`get`) quando algo acontece.
- **Pilha de telas (`open` e `close`):** você trata fluxos como abrir um modal, avançar etapas ou voltar direto para a janela inicial sem perder o controle do estado.
- **Iniciar e parar o seu aplicativo (`start` e `stop`):** você controla a forma que seu aplicativo abre e fecha 

Nesta seção do guia, você vai ver como instalar o pacote, criar sua primeira janela e estruturar fluxos reais de aplicação passo a passo.


# Instalação:

- Instale a ultima versão do [White_Rectangle](https://github.com/MuriloBataioli/White-Rectangle/releases)

```python
# Passe o caminho correto do arquivo .whl
pip install white_rectangle.whl
```

<p align="right">
  <a href="../comandos" style="display: inline-block; padding: 8px 16px; border: 1px solid #d0d7de; border-radius: 6px; text-decoration: none; font-weight: 600;">
    Próxima parte &gt;
  </a>
</p>