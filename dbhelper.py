import sqlite3
from sqlite3 import connect, Row

database = "election.db"

def get_process(sql: str, params=()) -> list:
    db = connect(database)
    db.row_factory = Row
    cursor = db.cursor()
    cursor = cursor.execute(sql, params)
    data = cursor.fetchall()
    db.close()
    return [dict(row) for row in data]
    
def post_process(sql: str, params=()) -> bool:
    try:
        db = connect(database)
        cursor = db.cursor()
        cursor = cursor.execute(sql, params)
        db.commit()
        return cursor.rowcount > 0
    except Exception as e:
        print(f"Data error: {e}")
        return False
    finally:
        db.close()
       
def initialize_db():
    db = connect(database)
    cursor = db.cursor()
    
    cursor.execute("""
        Create table if not exists position (
            posID integer primary key,
            posName text not null,
            numOfPositions integer not null,
            posStat text not null -- "open" or "close"
        )
    """)
    
    cursor.execute("""
        Create table if not exists voters (
            voterID integer primary key,
            voterPass text not null, 
            voterFname text not null,
            voterMname text,
            voterLname text not null,
            voterStats text not null,   -- "active" or "inactive"
            voted text not null         -- "y" or "no"
        )
    """)
    
    cursor.execute("""
        Create table if not exists candidate (
            candID integer primary key,
            candFName text not null,
            candMname text,
            candLName text not null,
            posID integer not null,
            candStat text not null,
            foreign key (posID) references position(posID)
        )
    """)
    
    cursor.execute("""
        Create table if not exists votes (
            posID integer,
            voterID integer,
            candID integer,
            foreign key (posID) references position(posID),
            foreign key (voterID) references voters(voterID),
            foreign key (candID) references candidate(candID)
        )
    """)


#Position Function    
def add_position(posID, posName, numOfPositions, posStat):
    sql = "insert into position (posID, posName, numOfPositions, posStat) values (?,?,?,?)"
    return post_process(sql, (posID, posName, numOfPositions, posStat))
    
def get_all_positions():
    return get_process("select * from position order by posID")
    
def search_position(posID):
    return get_process("select * from position where posID = ?", (posID,))

def update_positions(posID, posName, numOfPositions, posStat):
    sql = """
        UPDATE position
        SET posName = ?, numOfPositions = ?, posStat = ?
        WHERE posID = ?
    """
    return post_process(sql, (posName, numOfPositions, posStat, posID))
    
def delete_positions(posID):
    return post_process("delete from position where posID = ?", (posID,))


#Voters
def add_voters(voterID, voterPass, voterFname, voterMname, voterLname, voterStats, voted):
    sql = "insert into voters (voterID, voterPass, voterFname, voterMname, voterLname, voterStats, voted) values (?,?,?,?,?,?,?)"
    return post_process(sql, (voterID, voterPass, voterFname, voterMname, voterLname, voterStats, voted))
    
def get_all_voters():
    return get_process("select * from voters order by voterID")
    
def search_voters(voterID):
    return get_process("select * from voters where voterID = ?", (voterID,))
    
def update_voters(voterID, voterPass, voterFname, voterMname, voterLname, voterStats, voted):
    sql = """
        UPDATE voters
        SET voterPass = ?, voterFname = ?, voterMname = ?, voterLname = ?, voterStats = ?, voted = ?
        where voterID = ?
    """
    return post_process(sql, (voterPass, voterFname, voterMname, voterLname, voterStats, voted, voterID))
    
def delete_voters(voterID):
    return post_process("delete from voters where voterID = ?", (voterID,))
    
if __name__=="__main__":
    initialize_db()
    print("Database initialzie succesfully!")