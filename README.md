# Docker-basic-2

## Étape 0

**Vérification du health check**

➜ Vérifie http://127.0.0.1:8000/health . Arrête avec Ctrl+C et désactive le venv.

```json
{
  "status": "ok"
}
```

## Étape 1

**Observation de la taille des images**

Observe la taille de l'image ( `docker image ls todo-api` ). Compare avec une version single-stage (à construire en sous-tâche) et note la différence.

```bash
➜  docker-basic-2 git:(master) ✗ docker image ls todo-api 
REPOSITORY   TAG        IMAGE ID       CREATED          SIZE
todo-api     2.2.0      d70f990c50e7   8 minutes ago    292MB
todo-api     latest     d70f990c50e7   8 minutes ago    292MB
todo-api     2.1.0      e26617807397   9 minutes ago    272MB
todo-api     rollback   e26617807397   9 minutes ago    272MB
todo-api     2.0.0      919d34596f28   10 minutes ago   272MB
```

## Étape 2

**Observation des logs JSON et différence ENTRYPOINT vs CMD**

➜ Observe les logs JSON. Répertorie la différence entre ENTRYPOINT et CMD.

**Logs observés :**

```
[entrypoint] 2025-10-31T10:31:07Z - Démarrage de todo-api
{"timestamp":"2025-10-31 10:31:07,753","level":"INFO","logger":"uvicorn.error","message":"Started server process [1]"}
{"timestamp":"2025-10-31 10:31:07,753","level":"INFO","logger":"uvicorn.error","message":"Waiting for application startup."}
{"timestamp":"2025-10-31 10:31:07,753","level":"INFO","logger":"uvicorn.error","message":"Application startup complete."}
{"timestamp":"2025-10-31 10:31:07,757","level":"INFO","logger":"uvicorn.error","message":"Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)"}
```

**Différence ENTRYPOINT vs CMD :**

ENTRYPOINT lance toujours le script principal (entrypoint.sh), CMD fournit les arguments ou la commande par défaut exécutée ensuite.

## Étape 3

**Suivi des logs PostgreSQL**

➜ Suis les logs ( `docker logs -f todo-db` ) jusqu'au message prêt.

```
2025-10-31 10:23:38.777 UTC [1] LOG:  listening on IPv4 address "0.0.0.0", port 5432
2025-10-31 10:23:38.778 UTC [1] LOG:  listening on IPv6 address "::", port 5432
2025-10-31 10:23:38.779 UTC [1] LOG:  listening on Unix socket "/var/run/postgresql/.s.PGSQL.5432"
2025-10-31 10:23:38.783 UTC [28] LOG:  database system was shut down at 2025-10-31 10:23:38 UTC
2025-10-31 10:23:38.787 UTC [1] LOG:  database system is ready to accept connections
2025-10-31 10:28:38.815 UTC [26] LOG:  checkpoint starting: time
2025-10-31 10:28:39.044 UTC [26] LOG:  checkpoint complete: wrote 5 buffers (0.0%); 0 WAL file(s) added, 0 removed, 0 recycled; write=0.218 s, sync=0.002 s, total=0.230 s; sync files=4, longest=0.002 s, average=0.001 s; distance=0 kB, estimate=0 kB; lsn=0/1985F28, redo lsn=0/1985EF0
```

**Documentation des changements dans le TP**

➜ Documente clairement les changements dans le TP (pseudo-code accepté si manque de temps).

- Ajout d'un Dockerfile multi-stage pour réduire la taille de l'image.
- Création d'un entrypoint.sh et d'un log.ini pour les logs JSON.
- Mise en place d'un réseau Docker et d'un volume persistant.
- Connexion de l'API à une base PostgreSQL via la variable TODO_DB_URL.
- Ajout du tagging et d'un registre local pour le push et le rollback.

**Tests de l'API :**

```bash
curl -s http://127.0.0.1:8081/health | jq
curl -s -X POST http://127.0.0.1:8081/todos -H "Content-Type: application/json" -d '{"title":"Nouvelle tâche"}' | jq
curl -s http://127.0.0.1:8081/todos | jq
```

**Résultats :**

```json
{
  "status": "ok"
}
```

```json
{
  "id": "a507ba65-ec40-41c1-aaff-62206e1af547",
  "title": "Nouvelle tâche",
  "done": false
}
```

```json
{
  "a507ba65-ec40-41c1-aaff-62206e1af547": {
    "title": "Nouvelle tâche",
    "done": false
  }
}
```

**Rôle des réseaux et volumes créés manuellement**

➜ Explique le rôle des réseaux et volumes créés manuellement.

- Le réseau permet aux conteneurs (API et base de données) de communiquer entre eux par leur nom, sans passer par une IP.
- Le volume conserve les données de PostgreSQL même si le conteneur est supprimé, assurant la persistance des tâches.

## Étape 4

**Stratégie de tagging**

➜ Rédige quelques lignes sur la stratégie de tagging (ex. major.minor.patch , latest , rollback ).

On utilise le format major.minor.patch (ex : 2.2.0) pour versionner chaque build. Le tag latest désigne la version la plus récente, et rollback permet de revenir rapidement à une version précédente en cas de problème. (Cette notion a déjà été étudiée lors de nos cours de Github)

## Étape 5

**Attention :** Il ne faut pas supprimer une ressource si elle est utilisée ailleurs
