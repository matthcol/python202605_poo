
## Lancer la base de données en mode docker
```shell
cd db-movie
docker compose up -d
```

## Informations de connexion web
- localhost:8080
- login : admin@example.org
- password : admin

## Informations de connexion bdd
- password : movies

## Dépendances Python
```shell
conda install psycopg2 sqlalchemy fastapi
```

NB:
- PostgreSQL : psycopg2 ou psycopg2-binary (pip)
- SQL vs Objet : SQLAlchemy
- Api : fastapi