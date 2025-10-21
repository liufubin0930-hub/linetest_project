import pymysql
from typing import List, Dict, Optional


def mysql_connect(host: str, user: str, password: str, db: str, port: int = 3306) -> pymysql.connections.Connection:
    """建立MySQL连接"""
    try:
        conn = pymysql.connect(
            host=host,  # 数据库地址（本地用localhost）
            user=user,  # 用户名
            password=password,  # 密码
            db=db,  # 数据库名
            port=port,  # 端口（默认3306）
            charset='utf8mb4',  # 支持中文（必加）
            cursorclass=pymysql.cursors.DictCursor  # 结果返回字典（按字段名取值）
        )
        return conn
    except Exception as e:
        print(f"MySQL连接失败：{str(e)}")
        return None


def mysql_execute(conn: pymysql.connections.Connection, sql: str, params: Optional[tuple] = None) -> List[Dict]:
    """执行SQL（查询返回结果，增删改自动提交）"""
    result = []
    if not conn:
        print("未建立数据库连接")
        return result

    cursor = None
    try:
        cursor = conn.cursor()
        cursor.execute(sql, params or ())  # params防SQL注入，必用！

        # 查：返回字典列表；增删改：提交事务
        if sql.strip().upper().startswith("SELECT"):
            result = cursor.fetchall()  # 所有结果
        else:
            conn.commit()
            print(f"执行成功，影响行数：{cursor.rowcount}")
    except Exception as e:
        conn.rollback()  # 出错回滚
        print(f"SQL执行失败：{str(e)}")
    finally:
        if cursor:
            cursor.close()
    return result
def line_mysql(select_sql: str):
    conn = mysql_connect(
        host="rm-3ns55w7816h6c4te6so.mysql.rds.aliyuncs.com",
        user="line_test",
        password="fanIne@rds&#1",
        db="line_info_test"
    )
    if conn:
        users = mysql_execute(conn,select_sql)
        return users
        conn.close()

# ------------------- 使用示例 -------------------
if __name__ == "__main__":
    # # 1. 建立连接
    # conn = mysql_connect(
    #     host="localhost",
    #     user="root",  # 替换你的用户名
    #     password="123456",  # 替换你的密码
    #     db="test_db"  # 替换你的数据库名
    # )
    #
    # # 2. 执行SQL
    # if conn:
    #     # 查：获取用户列表
    #     users = mysql_execute(conn, "SELECT id, name FROM users WHERE age > %s", (18,))
    #     print("用户列表：", users)
    #
    #     # 增：插入一条数据
    #     mysql_execute(conn, "INSERT INTO users (name, age) VALUES (%s, %s)", ("王五", 22))
    #
    #     # 3. 关闭连接
    #     conn.close()
    select_sql = "SELECT b.line_id,a.phone FROM tb_line_user a INNER JOIN tb_third_line b ON a.line_id = b.line_id WHERE a.phone = '964605691'"
    sql_result = line_mysql(select_sql)
    print(sql_result)
