## INSTALACIÓN

Para empezar, van a necesitar PostgreSQL. Si necesitan un indicativo de como instalarlo lo dejo aquí: https://www.youtube.com/watch?v=w9ax9-s2jbE 
Pueden crear la base de datos con contraseña y nombre que quieran. Al hacerlo, busquen el archivo database.py (config/db/database) y modifiquen el DATABASE_URL según se indica.

Una vez clonado el proyecto, deberán abrir  una consola en la raíz del mismo y ejecutEN el comando python -m src.config.db.init_database. Esto creara la tabla en la base de datos con los datos de los jugadores.

Para efectivamente crear los jugadores, levantar la aplicación con el comando uvicorn src.main:app y desde postman u otra aplicación que permita mandar petición http mandar la peticion http://127.0.0.1:8000/players/random-players (claramente un POST) . Esto deberia crear en la db y retornarle 98 jugadores.

## FUNCIONAMIENTO
Salteando el resto de componentes tipicos de una API normal. Lo fuerte esta en el service, mas en concreto en el create_random_players(). Desde ahi se llama al resto de las funcionalidades que permiten la creación de los jugadores de la db y el cargado de vector en FAISS. Lo siguiente es el contenido de la carpeta utilities, la que contiene cada parte de este proceso.

- players_generation.py: Es un generador automatico de jugadores. Cualquier cambio respecto a la cantidad y propiedades de cada jugador, debemos hacerlo desde aqui (y desde el orm en la carpeta models/orm)
- embedding_model.py: Encargado de crear una representación de texto con los datos de cada jugador.
- vector_index.py: Contiene la lógica para guardar los vectores creados por el embedding_model.py en FAISS.