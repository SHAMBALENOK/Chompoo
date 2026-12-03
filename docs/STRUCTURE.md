# STRUCTURE

| file                           | purpose                                                           |
|:-------------------------------|-------------------------------------------------------------------|
| `~/requirements.txt`           | dependecies list                                                  |
| `~README.md`                   | main information about service                                    |
| `~/LICENSE`                    | license                                                           |
| `~/docs/STRUCTURE.md`          | information about project structure and main info about each file |
| `~/app/main.py`                | main routes of service, initialization, and routes aggregation    |
| `~/app/schemas/main.py`        | validation schemas for `~/app/main.py`                            |
| `~/app/schemas/profile.py`     | validation schemas for `~/app/profile.py`                         |
| `~/app/routes/profile.py`      | routes related to profile                                         |
| `~/app/models/history.py`      | database models for history data                                  |
| `~/app/models/users.py`        | database models for users data                                    |
| `~/app/middlewares/browser.py` | functions for browsing data                                       |
| `~/app/middlewares/graphs.py`  | functions for making graphs of data                               |
| `~/app/database/history.py`    | functions in DB for interactions with history data                |
| `~/app/database/users.py`      | functions in DB for interactions with users data                  |
| `~/app/database/main.py`       | DB initialization, DB funcs aggregation and essentials            |
