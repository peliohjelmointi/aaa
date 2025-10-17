#sqlite3 tulee python-asennuksen mukana
import sqlite3

import re # regular expressions

_IDENTIFIER_RE = re.compile(r'^[A-Za-z_][A-Za-z0-9_]*$') 

#luo db-tiedoston, jos sitä ei ole
conn = sqlite3.connect("test.db") 

# luodaan kursori
cursor = conn.cursor()

def create_table():
    # annetaan kursorille sql-lause
    cursor.execute("""CREATE TABLE IF NOT EXISTS tyontekija ( 
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL)
                """)
    # COMMIT-tulee käyttää INSERT, UPDATE, DELETE
    # oletuksena sqlite:ssa auto-commit mode päällä
    conn.commit() # tallentaa muutoksen pysyvästi

def insert_to_table():
#region huono_tapa
    # huono tapa, mahdollistaa sql-injektion 
    # (jos käyttäjän nimeä vaikka kysytään,
    #  hän voi syöttää nimen sijaan vahingollistasql-syntaksia)
    #cursor.execute("INSERT INTO tyontekija (name) VALUES ('"+ username +"')")
#endregion
    # parempi tapa: (estää injektion)
    cursor.execute("INSERT INTO tyontekija (name) VALUES (?)",('RoopeAnkka',))
    conn.commit()
                   
def insert_to(conn, table, columns:list, values:list):
    if not _IDENTIFIER_RE.match(table):
        raise ValueError(f"Invalid table name")
    cols_sql = ",".join(columns)
    placeholders = ",".join(["?"]*len(values))
    sql =  f"""INSERT INTO {table} ({cols_sql}) VALUES ({placeholders}) """      
    cursor = conn.cursor() # tässä ei tarvittaisi, mutta jos olisi vaikka luokan metodi

    try:
        cursor.execute(sql,values)
        conn.commit()
    # except jos halutaan logata tiedostoon tai konsoliin jotain
    finally: # tänne mennään joka tapauksessa onnistui try tai ei
        cursor.close()
        # conn.close()

insert_to(conn,"tyontekija",["name"],["Superman"])
# jos olisi useamman kentän tietoja, mitä haluaisi lisätä funktiolla:
#insert_to(conn,"tyontekija",["address"],["Superman","Kotikuja 2","super@hotmail.com"])
conn.close()


# HARJOITUS:
# Luo repo haluamallasi tavalla 
# (komentorivi/GitHubDesktop tms. Git GUI Client tai suoraan GitHubista)
# ja vie main.py tiedosto ja test.db omaan githubiisi.
