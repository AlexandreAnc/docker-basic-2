# Liste d'images / container Docker intéressants

## Uptime Kuma

**Lien :** https://hub.docker.com/r/louislam/uptime-kuma

Outil de monitoring auto-hébergé, pour surveiller sites, services avec alertes Telegram/Discord/etc.

![Uptime Kuma](img/img1.png)

## Pterodactyl

**Lien :** https://hub.docker.com/r/ccarney16/pterodactyl-panel

Une interface de gestion de serveurs de jeux (panel open-source) fonctionnant avec Docker (permet de gérer la console, système de user simplifié, configurable pour ¾ des jeux existants, système de sftp automatique inclus dans le panel, pratique pour faire de l'hébergement).

![Pterodactyl](img/img2.png)

## Plex

**Lien :** https://hub.docker.com/r/linuxserver/plex

Serveur multimédia (vidéos, musique, photos) à héberger soi-même pour streaming personnel.

## N8N

**Lien :** https://hub.docker.com/r/n8nio/n8n

Plateforme d'automatisation des workflows (no-code + code) avec 400+ intégrations, à auto-héberger.

## Glances

**Lien :** https://hub.docker.com/r/nicolargo/glances

Outil de monitoring du système (CPU, mémoire, disques, containers…) accessible aussi via interface web/API.

## Navidrome

**Lien :** https://hub.docker.com/r/deluan/navidrome

Serveur de musique auto-hébergé (type "votre Spotify perso") pour accéder à vos fichiers audio de partout.

## Bluesky

**Lien :** https://hub.docker.com/r/sphen/bluesky/

Image Docker liée à Bluesky (via PDS/serveur personnel) pour héberger votre instance.

## Home-assistant

**Lien :** https://hub.docker.com/r/homeassistant/home-assistant

Plateforme libre pour la domotique, priorisant contrôle local et vie privée, parfaite pour smart-home.

## Mailpit

**Lien :** https://hub.docker.com/r/axllent/mailpit

Serveur SMTP de test + interface web pour développeurs, utile pour tester e-mails sans les envoyer réellement.

## Coolify

**Lien :** https://hub.docker.com/r/coollabsio/coolify

**Site web :** https://coolify.io/

À mes yeux c'est un projet super intéressant qui a de l'avenir, pour faire simple c'est une alternative à Vercel pour permettre de déployer n'importe quels projets, et qui fonctionne via Docker et est en self-host. Je m'en sers pour héberger mon portfolio sur ma machine ( https://alexanc.fr ) mais aussi les sites de certains de mes clients que je gère (j'ai une micro entreprise où j'ai déjà réalisé des prestations).

Le panel est assez intuitif, permet également de connecter plusieurs serveurs et faire du load-balancing si besoin, de relier des S3 pour faire des backups automatiques, aussi de faire du CI / CD via des deploy keys, système de plusieurs utilisateurs, d'avoir des notifications dans le cas où un projet à un soucis sur un déploiement avec différents systèmes que ce soit via bot discord, telegram etc.. également de faire des variables partagées par projet.

![Dashboard Coolify](img/img3.png)

Lors de la création d'un environnement on a une liste d'images de docker utilisable, et également le fait de pouvoir créer soit un docker-compose, un dockerfile etc..

![Création d'environnement](img/img4.png)

En tout cas à mes yeux c'est un gain de temps, permet de gérer plus facilement mes projets et leurs déploiements. Et c'est également ce système que j'ai implémenté de A à Z en alternance dans l'entreprise où je suis, ou je dois gérer le déploiement de nouveaux projets, ils m'ont demandé de voir quel serait une bonne alternative pour cela, et c'est de là que j'ai découvert Coolify il y a quelques mois..

### Exemple du dashboard d'un projet

![Dashboard projet](img/img5.png)

### Performances des serveurs reliés

![Performances serveurs](img/img6.png)
