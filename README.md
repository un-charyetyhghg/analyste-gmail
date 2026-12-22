# analyste-gmail

Agent conversationnel Mistral qui analyse votre boîte Gmail, identifie les messages importants et prépare des brouillons de réponse.

## Configuration

1. Créez une clé API dans [Mistral Studio](https://console.mistral.ai/api-keys).
2. Copiez `.env.example` en `.env` et renseignez `MISTRAL_API_KEY`.
3. Connectez Gmail dans Mistral Studio avec les permissions de lecture et de composition.
4. Installez les dépendances avec `uv sync --frozen`.

## Utilisation locale

```bash
uv run --env-file .env agents info
uv run --env-file .env agents chat
uv run python -m unittest discover -s tests
```

L'agent lit Gmail avec votre connexion personnelle. La création d'un brouillon et l'envoi d'un e-mail nécessitent une approbation. Les modifications de libellés sont refusées.

## Déploiement

Le déploiement managé dans Mistral Studio nécessite une offre avec pay-as-you-go ou Enterprise, ainsi qu'un dépôt GitHub accessible au connecteur GitHub de Studio.
