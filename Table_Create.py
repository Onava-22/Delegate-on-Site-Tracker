import mysql.connector as ms
con=ms.connect(host='localhost',user='root',password="panav2209")
cur=con.cursor()
cur.execute("use AVMUN")
cur.execute("""
            CREATE TABLE Delegates (
            S_no INT AUTO_INCREMENT PRIMARY KEY,
            Full_Name VARCHAR(50),
            Contact_No VARCHAR(16),
            Mail_ID VARCHAR(50),
            Institution VARCHAR(50),
            Affiliation ENUM('Novice','Club','None','Teacher') DEFAULT'None',
            Committee ENUM('IPC','UNHRC','UNCSW','None'),
            Portfolio VARCHAR(50),
            Ticket_ID VARCHAR(20) UNIQUE,
            Entered ENUM('Entered','Not Entered') DEFAULT'Not Entered',
            UNIQUE (Full_Name, Contact_No, Mail_ID, Institution, Affiliation, Committee, Portfolio, Ticket_ID))
            """)
con.commit()
con.close()