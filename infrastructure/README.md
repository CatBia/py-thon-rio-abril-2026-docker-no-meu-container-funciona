# Scripts de suporte

Esta pasta contém arquivos auxiliares para o tutorial:

- **`.dockerignore`** — exemplo de arquivo para excluir do contexto de build (venv, cache, etc.). Copie para a raiz do projeto ou para cada `steps/XX-...` conforme necessário.

Em cada passo, você pode criar um `.dockerignore` na mesma pasta do `Dockerfile` para acelerar o build e evitar vazamento de arquivos desnecessários.
