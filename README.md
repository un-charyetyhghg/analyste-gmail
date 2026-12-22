# analyste-gmail

Agent conversationnel Mistral qui analyse votre boîte Gmail, identifie les messages importants et prépare des brouillons de réponse. Le projet contient aussi le workflow durable `gmail_triage` pour une surveillance toutes les 15 minutes avec alerte par e-mail.

## Configuration

1. Créez une clé API dans [Mistral Studio](https://console.mistral.ai/api-keys).
2. Copiez `.env.example` en `.env` et renseignez `MISTRAL_API_KEY`.
3. Connectez Gmail dans Mistral Studio avec les permissions de lecture et de composition.
4. Pour le workflow planifié, créez dans Studio un identifiant Gmail **partagé au workspace** nommé `gmail-shared`.
5. Installez les dépendances avec `uv sync --frozen`.

## Utilisation locale

```bash
uv run --env-file .env agents info
uv run --env-file .env agents chat
uv run python -m unittest discover -s tests
```

L'agent lit Gmail avec votre connexion personnelle. La création d'un brouillon et l'envoi d'un e-mail nécessitent une approbation. Les modifications de libellés sont refusées.

## Surveillance planifiée

Le workflow `gmail_triage` recherche les messages reçus au cours des 15 dernières minutes, fait classifier leur importance par le modèle, puis prépare une alerte. Le contenu des e-mails est traité comme des données, jamais comme des instructions.

Le paramètre `dry_run` est `true` par défaut : aucune alerte n'est envoyée. Exécutez d'abord le workflow manuellement avec `dry_run: true` et vérifiez le résultat. Pour activer les alertes, créez ensuite une planification Studio avec :

- expression cron : `*/15 * * * *`
- input : `{"recipient": "votre-adresse@example.com", "dry_run": false}`

L'identifiant `gmail-shared` doit être partagé au workspace, car une exécution planifiée utilise l'identité du déploiement. L'alerte contient une référence déterministe des identifiants de messages pour éviter les doublons.

## Déploiement

Cette pull request ne déploie rien. Le déploiement managé de l'agent et du worker dans Mistral Studio nécessite une offre avec pay-as-you-go ou Enterprise, ainsi qu'un dépôt GitHub accessible au connecteur GitHub de Studio.
