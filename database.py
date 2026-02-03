import pyodbc

def get_connection():
    return pyodbc.connect('DRIVER={SQL Server};SERVER=%s;DATABASE=%s;UID=%s;PWD=%s'%('172.25.28.202','test','test','test')) 
    # return pyodbc.connect(
        # 'DRIVER={ODBC Driver 17 for SQL Server};'
        # 'SERVER=172.25.28.202,1433;'  # hoặc IP: 192.168.x.x,1433
        # 'DATABASE=test;'
        # 'UID=test;'      # nếu dùng SQL Authentication
        # 'PWD=test;'     # nếu dùng SQL Authentication
    # )

def check_login(empno, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name, purview, Dept FROM WarehouseManager WHERE empno=? AND password=?", (empno, password))
    result = cursor.fetchone()
    conn.close()
    return result

def change_password(empno, old_pw, new_pw):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE WarehouseManager SET password=? WHERE empno=? AND password=?", (new_pw, empno, old_pw))
    conn.commit()
    rows = cursor.rowcount
    conn.close()
    return rows > 0

def search_all(table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"SELECT * FROM {table} order by INTIME desc"
    cursor.execute(sql)
    result = cursor.fetchall()
    conn.close()
    return result

def search_by_stor_pn(Storage, PN, table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"SELECT * FROM {table} WHERE Storage=? and PN=? order by INTIME desc"
    cursor.execute(sql, (Storage,PN))
    result = cursor.fetchall()
    conn.close()
    return result

def search_by_stor(Storage, table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"SELECT * FROM {table} WHERE Storage=? order by INTIME desc"
    cursor.execute(sql, (Storage,))
    result = cursor.fetchall()
    conn.close()
    return result

def search_by_pn(pn, table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"SELECT * FROM {table} WHERE PN=? order by INTIME desc"
    cursor.execute(sql, (pn,))
    result = cursor.fetchall()
    conn.close()
    return result

def update_record(Storage, PN, INPUT ,table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"UPDATE {table} SET Storage=?, PN=?, INPUT=? WHERE PN=?"
    cursor.execute(sql, (Storage, PN, INPUT))
    conn.commit()
    conn.close()

def IQC_update_record(pn,IQCStatus,table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"UPDATE {table} SET IQCStatus=? WHERE PN=?"
    cursor.execute(sql, (IQCStatus,PN))
    conn.commit()
    conn.close()

def output_record(Storage,table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"UPDATE {table} SET OUTPUT=1 WHERE Storage=?"
    cursor.execute(sql, (Storage))
    conn.commit()
    conn.close()

def upload_record(Storage, PN, INPUT, InputEMP, table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"INSERT INTO {table} (Storage, PN, INPUT, InputEMP)VALUES (?, ?, ?, ?)"
    cursor.execute(sql,(Storage, PN, INPUT, InputEMP))
    conn.commit()
    conn.close()

