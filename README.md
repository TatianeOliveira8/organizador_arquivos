# Organizador de Pastas Automatizado

Este script Python organiza automaticamente arquivos em uma pasta específica, movendo-os para subpastas baseadas em suas extensões.

## Configuração Padrão

O script está configurado para organizar a pasta:
`/home/tati/Downloads`

## Tipos de Arquivos Suportados

*   **Imagens**: `.jpg`, `.jpeg`, `.png`, `.svg`
*   **Documentos**: `.pdf`, `.txt`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.ppt`, `.pptx`
*   **Compactados**: `.zip`, `.rar`, `.7z`, `.tar`, `.gz`
*   **Executáveis**: `.exe`, `.msi`, `.sh`
*   **Scripts**: `.py`, `.js`, `.html`, `.css`, `.ts`, `.tsx`
*   **Áudio**: `.mp3`, `.wav`
*   **Vídeo**: `.mp4`, `.mkv`

## Como Usar

1.  **Pré-requisitos**: Python instalado.
2.  **Configuração**:
    *   Abra `organizador_arquivos.py` para alterar o caminho `PASTA_ALVO` ou adicionar novas extensões no dicionário `EXTENSOES` se necessário.
3.  **Execução**:
    ```bash
    python3 organizador_arquivos.py
    ```

## Estrutura de Pastas Gerada (Exemplo)

```text
/home/tati/Downloads/
├── Documentos/
│   ├── relatorio.pdf
│   └── notas.txt
├── Imagens/
│   ├── foto.jpg
│   └── logo.svg
├── Scripts/
│   ├── main.py
│   └── app.tsx
└── organizador_arquivos.py (O script se ignora automaticamente)
```
