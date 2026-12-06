# PetCare — Application de gestion d’une clinique vétérinaire

Projet universitaire du cours **Architecture SOA et Services Web**, niveau LSI3, Faculté des Sciences de Sfax.

## Présentation du projet

PetCare est une application Web qui rassemble les informations utiles à une clinique vétérinaire. Elle organise les dossiers des propriétaires, des animaux, des rendez-vous et des vaccinations.

Le projet met en pratique trois technologies de communication et de données :

- une API REST pour gérer les données de la clinique ;
- un service SOAP indépendant pour calculer les rappels vaccinaux ;
- un catalogue XML validé par XSD et interrogé avec XPath.

### Structure du projet

Le code Java se trouve dans `src/main/java/tn/petcare`, l’interface dans `src/main/webapp`, le script SQL dans `database` et les ressources XML/WSDL dans `src/main/resources`.

![Arborescence du projet PetCare dans IntelliJ IDEA](docs/screenshots/readme/00-structure-projet.png)

*Figure 1 — Organisation des packages Java et des ressources du projet.*

## Fonctionnalités

- Créer et consulter les propriétaires.
- Créer, consulter, modifier et supprimer les animaux.
- Demander et gérer les rendez-vous, avec les statuts `PENDING`, `CONFIRMED`, `REJECTED` et `COMPLETED`.
- Enregistrer et consulter les vaccinations.
- Rechercher les vaccins du catalogue XML par espèce.
- Valider le catalogue XML avec son schéma XSD.
- Calculer la date du prochain rappel vaccinal avec le service SOAP.

> **Remarque :** le choix « propriétaire / vétérinaire » de l’interface est un mode de démonstration. L’application ne met pas en place de comptes utilisateurs ni d’authentification.

## Technologies utilisées

| Technologie | Version ou rôle |
| --- | --- |
| Java | Code serveur compilé pour Java 17 (`maven.compiler.release=17`) |
| Maven | Construction du projet et génération du fichier WAR |
| Apache Tomcat | 10.1.62 dans les scripts locaux ; héberge l’application sur le port 8090 |
| Jersey | 3.1.11 — API REST |
| Jakarta Servlet API | 6.0.0 — intégration Web avec Tomcat 10 |
| JPA / Hibernate ORM | Hibernate 6.6.59.Final — persistance des entités |
| MySQL Connector/J | 9.5.0 — connexion JDBC à MySQL |
| Metro JAX-WS | 4.0.5 — service SOAP et génération du client à partir du WSDL |
| JAXB | API 4.0.4 et runtime 4.0.9 — liaison entre les objets Java et XML |
| HTML, CSS, JavaScript | Interface Web et appels `fetch` vers les services |
| XML, XSD, XPath, JAXP | Catalogue, validation et recherche par espèce |
| XAMPP | Fournit le serveur MySQL du mode manuel ; version selon l’installation |
| MySQL Workbench | Client graphique facultatif pour exécuter du SQL et consulter les tables ; ce n’est pas le serveur |

## Prérequis

Pour le mode qui utilise XAMPP :

- Windows 10 ou 11.
- JDK 17 ou supérieur (`java -version`).
- Maven accessible dans le `PATH` (`mvn -version`). Si `mvn` n’est pas reconnu, utiliser le panneau Maven d’IntelliJ IDEA ou installer Maven et ajouter son dossier `bin` au `PATH`.
- XAMPP avec le module **MySQL** démarré, habituellement sur le port `3306`.
- Apache Tomcat 10.1.x configuré sur le port HTTP `8090`.
- MySQL Workbench, facultatif, pour manipuler la base visuellement.

Le module **Apache** de XAMPP n’est pas nécessaire : les pages de PetCare sont servies par **Tomcat**. XAMPP sert ici à démarrer le serveur MySQL.

## Installation

1. Ouvrir ou extraire le projet, par exemple dans `C:\Users\ASUS TUF\Desktop\project`.
2. Démarrer le module **MySQL** dans le panneau XAMPP. Si le port `3306` est occupé ou a été modifié, vérifier le port dans `Config > my.ini`.
3. Installer et configurer un JDK 17 ou supérieur ainsi que Maven, puis ouvrir CMD dans le dossier du projet.
4. Créer et remplir la base en suivant la section [Base de données](#base-de-données).
5. Compiler le projet :

   ```cmd
   mvn clean package
   ```

6. Vérifier que la compilation affiche `BUILD SUCCESS` et que `target\petcare.war` existe.

![Compilation Maven terminée avec BUILD SUCCESS](docs/screenshots/readme/02-build-success.png)

*Figure 2 — Tâche `package` exécutée depuis le panneau Maven d’IntelliJ IDEA.*



## Configuration

### Connexion à MySQL avec XAMPP

L’application lit les variables d’environnement suivantes. Avec le XAMPP local habituel, la base est accessible sur `127.0.0.1:3306` :

```text
PETCARE_DB_URL=jdbc:mysql://127.0.0.1:3306/petcare?serverTimezone=UTC
PETCARE_DB_USER=root
PETCARE_DB_PASSWORD=
```

Le mot de passe est vide seulement si le compte `root` de XAMPP n’en possède pas. Sinon, renseigner le mot de passe dans `PETCARE_DB_PASSWORD`.

La connexion par défaut est définie dans `src/main/java/tn/petcare/config/Jpa.java`. Sans variables d’environnement, cette classe utilise `localhost:3306`, la base `petcare`, l’utilisateur `root` et un mot de passe vide.

Le fichier `src/main/resources/META-INF/persistence.xml` demande à Hibernate de valider le schéma existant (`hibernate.hbm2ddl.auto=validate`) : il ne crée pas les tables. Il faut donc exécuter le script SQL avant de démarrer l’application.

### Connexion de MySQL Workbench à XAMPP

Dans Workbench, créer une connexion avec ces paramètres :

- **Hostname** : `127.0.0.1`
- **Port** : `3306` (ou celui indiqué dans `my.ini`)
- **Username** : `root`
- **Password** : vide si aucun mot de passe n’a été défini

Cliquer sur **Test Connection**, puis ouvrir la connexion. Workbench est le client graphique ; c’est XAMPP qui exécute le serveur MySQL.

Le projet fournit aussi un mode local facultatif qui lance son propre MySQL sur le port `3307`. Dans ce mode, Workbench doit se connecter au port `3307` au lieu du port `3306`.

### Tomcat

Le port HTTP de Tomcat doit correspondre aux URL utilisées plus bas : `8090`. Il se configure dans `conf\server.xml`, dans le dossier de Tomcat. Le chemin utilisé dans les exemples est :

```text
C:\server\tomcat-10.1.62\apache-tomcat-10.1.62

![tomcat](docs/screenshots/readme/07-tomcat-10.1.62.png)

```

Adapter ce chemin si Tomcat est installé ailleurs.

## Base de données

Le script [`database/petcare.sql`](database/petcare.sql) crée la base `petcare`, ses tables, les clés étrangères et les contraintes. Il doit être exécuté sur le serveur MySQL démarré par XAMPP.

### Exécuter le script avec MySQL Workbench

1. Démarrer **MySQL** dans XAMPP et se connecter à ce même serveur dans Workbench.
2. Ouvrir `database/petcare.sql` avec **File > Open SQL Script**.
3. Cliquer sur l’icône éclair pour exécuter le script.
4. Vérifier le panneau **Output** et actualiser la liste **SCHEMAS** : le schéma `petcare` doit apparaître.

![Exécution du script SQL dans MySQL Workbench](docs/screenshots/readme/01a-sql-execution-workbench.png)

*Figure 3 — Le panneau Output indique que les instructions SQL se sont exécutées sans erreur.*

> **À vérifier dans cette capture :** la liste des schémas affiche aussi `petcare_db`, alors que le script crée et utilise `petcare` (`USE petcare;`). Après avoir actualisé **SCHEMAS**, vérifie que `petcare` apparaît. Tu peux confirmer la base sélectionnée en exécutant `SELECT DATABASE();`. L’application doit se connecter à `petcare`.

### Exécuter le script depuis CMD

Depuis la racine du projet, si XAMPP est installé dans `C:\server` et que `root` n’a pas de mot de passe :

```cmd
C:\server\mysql\bin\mysql.exe -h 127.0.0.1 -P 3306 -u root < database\petcare.sql
```

Si `root` possède un mot de passe, ajouter `-p` ; le client le demandera :

```cmd
C:\server\mysql\bin\mysql.exe -h 127.0.0.1 -P 3306 -u root -p < database\petcare.sql
```

Adapter `C:\server` et le port si XAMPP est installé ailleurs ou configuré différemment.

## Jeu de données de test

Le script insère quelques lignes d’exemple avec `INSERT IGNORE` :

| Table | Données initiales |
| --- | --- |
| `owner` | Amira Ben Ali (ID 1) et Youssef Trabelsi (ID 2) |
| `animal` | Luna, chatte de 3 ans (propriétaire 1) ; Max, chien de 5 ans (propriétaire 2) |
| `appointment` | Visite de contrôle de Luna, statut `PENDING`, le 12 janvier 2027 à 10 h |
| `vaccination` | Vaccin trivalent félin de Luna, le 10 janvier 2026 |

Pour afficher les données dans Workbench, exécuter :

```sql
USE petcare;
SELECT * FROM owner;
SELECT * FROM animal;
SELECT * FROM appointment;
SELECT * FROM vaccination;
```

![Requêtes SELECT des quatre tables](docs/screenshots/readme/01b-select-all-tables.png)

*Figure 4 — Les quatre requêtes `SELECT` exécutées dans Workbench.*

Les captures suivantes montrent les résultats des requêtes :

![Résultat de la table owner](docs/screenshots/readme/01c-table-owner.png)

![Résultat de la table animal](docs/screenshots/readme/01d-table-animal.png)

![Résultat de la table appointment](docs/screenshots/readme/01e-table-appointment.png)

![Résultat de la table vaccination](docs/screenshots/readme/01f-table-vaccination.png)

*Figure 5 — Propriétaires, animaux, rendez-vous et vaccination de démonstration dans Workbench.*

Les mêmes données sont consultables avec phpMyAdmin :

![Jeu de données de test affiché dans phpMyAdmin](docs/screenshots/readme/01-base-donnees-test.jpg)

*Figure 6 — Propriétaires du jeu de test affichés dans phpMyAdmin.*

![Structure de la base PetCare dans phpMyAdmin](docs/screenshots/readme/01g-phpmyadmin-schema.png)

*Figure 7 — Les quatre tables de la base `petcare` dans phpMyAdmin.*

Le script ne vide pas les tables. Grâce à `INSERT IGNORE`, les lignes dont l’identifiant ou la valeur unique existe déjà ne sont pas réinsérées ; le script ne remet donc pas la base à zéro.

## Lancement du projet

> Choisir **un seul** mode de lancement à la fois. La méthode principale ci-dessous utilise MySQL de XAMPP sur le port `3306`.

### Démarrer PetCare avec XAMPP et Tomcat

Ouvrir CMD à la racine du projet, définir la connexion MySQL, puis compiler et déployer le fichier WAR :

```cmd
cd /d "C:\Users\ASUS TUF\Desktop\project"
set "PETCARE_DB_URL=jdbc:mysql://127.0.0.1:3306/petcare?serverTimezone=UTC"
set "PETCARE_DB_USER=root"
set "PETCARE_DB_PASSWORD="
set "CATALINA_HOME=C:\server\tomcat-10.1.62\apache-tomcat-10.1.62"
set "CATALINA_BASE=%CATALINA_HOME%"
mvn clean package
copy /Y "target\petcare.war" "%CATALINA_HOME%\webapps\petcare.war"
call "%CATALINA_HOME%\bin\startup.bat"
```

Si `root` a un mot de passe, renseigner `PETCARE_DB_PASSWORD`. Si Tomcat est installé ailleurs, remplacer `CATALINA_HOME` par son chemin réel. Attendre le déploiement de `petcare.war` avant d’ouvrir le navigateur.

Pour afficher les journaux dans CMD au premier plan, utiliser cette commande à la place de `startup.bat` :

```cmd
call "%CATALINA_HOME%\bin\catalina.bat" run
```

Attendre la ligne `Server startup in ... ms`.

Pour arrêter Tomcat :

- avec `catalina.bat run`, appuyer sur `Ctrl+C` ;
- avec `startup.bat`, exécuter dans la même fenêtre CMD :

  ```cmd
  call "%CATALINA_HOME%\bin\shutdown.bat"
  ```

Arrêter ensuite le module MySQL de XAMPP si tu as terminé.

![Console de lancement de Tomcat](docs/screenshots/readme/03-demarrage-tomcat.png)

*Figure 8 — Capture de la commande de démarrage de Tomcat.*

![Journaux de démarrage de Tomcat](docs/screenshots/readme/03-tomcat-webapps.png)

*Figure 9 — Les journaux confirment le démarrage de Tomcat sur le port 8090. La capture du script `start-local.ps1` ci-dessous montre les adresses PetCare annoncées par ce mode.*

### Mode alternatif : `scripts/start-local.ps1`

Ce script facultatif démarre son propre MySQL sur le port `3307` et Tomcat sur le port `8090`. Il n’utilise pas le MySQL XAMPP sur le port `3306`.

![Lancement alternatif avec start-local.ps1](docs/screenshots/readme/03-start-local-command.png)

*Figure 10 — Le script annonce les adresses de l’application ; ce mode utilise sa base locale sur le port 3307.*

## Utilisation et tests manuels

Après le lancement, ouvrir :

- Interface PetCare : [http://localhost:8090/petcare/](http://localhost:8090/petcare/)
- Propriétaires via REST : [http://localhost:8090/petcare/api/owners](http://localhost:8090/petcare/api/owners)
- Contrat SOAP (WSDL) : [http://localhost:8090/petcare/soap/vaccination?wsdl](http://localhost:8090/petcare/soap/vaccination?wsdl)

L’écran propriétaire permet de consulter les animaux, demander un rendez-vous et afficher les vaccinations. L’espace vétérinaire présente la gestion des dossiers. Le changement de rôle est une vue de démonstration, pas une authentification.

![Interface propriétaire de PetCare](docs/screenshots/readme/04-interface-proprietaire.png)

*Figure 11 — Écran propriétaire avec la liste des animaux et le formulaire d’ajout.*

### Vérifier l’API REST dans Postman

1. Créer une requête `GET` vers `http://localhost:8090/petcare/api/owners`.
2. Cliquer sur **Send**.
3. Vérifier le statut `200 OK` et la liste JSON contenant Amira Ben Ali et Youssef Trabelsi.

![Réponse JSON de GET /api/owners dans Postman](docs/screenshots/readme/05-api-rest-proprietaires.png)

*Figure 12 — Réponse HTTP `200` de `GET /petcare/api/owners`.*

Un contrôle d’erreur utile consiste à demander un animal inexistant : `GET /petcare/api/animals/999`. La réponse attendue est `404 Not Found`. Il est également possible d’ouvrir le WSDL SOAP et de valider le catalogue XML depuis l’interface. Si Postman affiche `ECONNREFUSED`, vérifier que Tomcat est démarré sur le port utilisé dans l’URL.

![Réponse 404 pour un animal inexistant](docs/screenshots/readme/06-api-animal-404.png)

*Figure 13 — `GET /petcare/api/animals/999` renvoie `404 Not Found` avec un message JSON.*

## Auteurs

- Nour Elhouda Hawem
- Mariem Hammouda
