# Kemenlu-Study-Case
1. For this study case im using the api that i got from '**https://comtrade.un.org/en/trade-statistics**' with the web settings like this
<img width="1346" height="1125" alt="image" src="https://github.com/user-attachments/assets/62666200-f82f-4e0b-a879-080d5d41e0a6" />
2. Make a sql file that fill with empty databases (i make the name as data.sql, just download it from me)
3. now open mysql (im using xampp)
<img width="827" height="500" alt="image" src="https://github.com/user-attachments/assets/a2fd3724-8a04-4a20-ae61-073fbbecdb33" />

5. Now, run in your python (in this case im using conda to running this)
6. run this **cd C:\Users\Yusuf\Downloads\kemlu-trade-etl** //in here please open the python or command prompt in each user own saved folder
**C:\xampp\mysql\bin\mysql.exe -u root -p < data.sql** // use for using the sql file to make the database in the database
NOTE : IF DONT WANT TO USE THE PYTHON FOR MAKING DATABASE WE CAN SIMPLY PUT THE SQL IN THE MYSQL
7. now, back to the comtrade app, copy your own api like this  https://comtradeapi.un.org/data/v1/get/C/A/HS?period=2025,2024,2023,2022,2021,2020&reporterCode=360&partnerCode=156,392,699,842,410&flowCode=X,M&cmdCode=AG4&customsCode=C00&motCode=0&partner2Code=0&breakdownMode=plus&includeDesc=True&subscription-key=your-subscription-key
8. Now use the python code that i have made to ingest the code from the web using api i have saved (u have to logged into the us comtrade to get the api
9. Run this set COMTRADE_API_KEY=349cf65116fbd09582e2104c0e1f4f6c
python ingest.py
NOTE IF YOU ARE USING A DIFFERENT CMD PLEASE OPEN DIRECTORY FIRST
10. Data successfully ingest !!
    <img width="548" height="602" alt="image" src="https://github.com/user-attachments/assets/e2f65d14-9083-41b5-bcac-187daf8da44c" />

11. After that, open mysql and export the data (drop table ingestion_logs; first)
12. export the mysql as a csv so it can be used for analytical
