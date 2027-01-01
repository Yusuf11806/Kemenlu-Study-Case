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

#NOTE the ingestion logs doesnt needed for analytics

11. After that, open mysql and export the data (drop table ingestion_logs; first)

12. export the mysql as a csv so it can be used for analytical (kemlu_trade_db.csv)
13. Now, the data needs to be analytic im using a language and tool , python to make some features and rapidminer for the classifier
14. for the python im using panda
15. make sure the ipynb and the csv file in the same location
16. preprocessing : 
    a. preview the data
    
    b. check duplicate
    
    c. check missing value
    
    d. know all the column
    
    e. data type inconsistency fix (year and trade to numeric)
    
    f. sort data ascending from year
    
    g. normalize data

    h. using 4 indicator that can be used (Collapse the yearly trade rows into one summary row per column pair, and computing 4 indicator)
    
    i. Normalize indicator
    
18. after that we only use the top 5 data 
19. now we compute the indicator across all available year
20. normalize the column 
21.  export the clean data into csv so that can be used for clustering in rapidminer
22. make scenarios evaluate the consistency of the value(real world differences)
scenario 1 : the recent years (2025) drop, the top 5 that has been made previously dropped or not
scenario 2 : if the data suddenly have a spike(down or up) in one value
scenario 3 : if one indicator removed in this case i removed consistency
and comparing all the scenario to make the sensitivity result and save this into csv (gonna be used for the clustering in rapidminer)


Now, using rapidminer we can do the analytics using the kmeans algorithm and random forest
K-means use to solve multi metric trade off
and random forest use to predict growth from 2020-2024 until 2025 (note that in this case its mentioned that high export value doesn't guarantee growth, and high growth doesn't guarantee stability)
and for random forest making label is needed

RAPIDMINER

<img width="1128" height="322" alt="image" src="https://github.com/user-attachments/assets/676a4860-c47a-4311-a731-808e4449fb75" />


Retrive the csv -> select attributes ( CAGR,Completeness,Consistenct,Total Export Value) -> Replace missing value (average, to prevent leakage) -> Normalized(Z-transformation)-> clustering k means (k = 3, euclidian distance)-> performance-> and dont forget to save to csv as (Kmeans) so it can be used for the dashboard.









i want to do this full in rapid miner (SOON!!)





