import mysql.connector as ms
con=ms.connect(host='localhost',user='root',password="panav2209")
cur=con.cursor()
cur.execute("use AVMUN")
cur.execute("delete from Delegates")
con.commit()
cur.close()
con.close()
