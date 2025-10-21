import mysql

# 连接到MySQL数据库
conn = mysql.connector.connect(
    host="localhost",
    user="yourusername",
    password="yourpassword",
    database="mydatabase"
)

# 创建一个Cursor对象并使用它来执行SQL命令
cursor = conn.cursor()

# 查询数据并打印结果
cursor.execute("SELECT * FROM mytable")
for row in cursor:
    print(row)

# 关闭连接
conn.close()