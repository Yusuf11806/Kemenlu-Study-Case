# Kemenlu-Study-Case

NOTE : THIS PROJECT DONE WITH AI HELP (IN HELPING TO FIX ERROR THAT CAN BE HAPPENED IN CODE, EVERY OTHER IDEAS ARE FROM THE CREATOR) 
Creator using a single ai agent to help make this (Gemini Pro)


1. For this study case im using the api that i got from '**https://comtrade.un.org/en/trade-statistics**' with the web settings like this
<img width="1346" height="1125" alt="image" src="https://github.com/user-attachments/assets/62666200-f82f-4e0b-a879-080d5d41e0a6" />
2. Make a sql file that fill with empty databases (i make the name as data.sql, just download it from me)

3. now open mysql (im using xampp)
<img width="827" height="500" alt="image" src="https://github.com/user-attachments/assets/a2fd3724-8a04-4a20-ae61-073fbbecdb33" />

4. Now, run in your python (in this case im using conda to running this)
5. run this **cd C:\Users\Yusuf\Downloads\kemlu-trade-etl** //in here please open the python or command prompt in each user own saved folder
**C:\xampp\mysql\bin\mysql.exe -u root -p < data.sql** // use for using the sql file to make the database in the database
NOTE : IF DONT WANT TO USE THE PYTHON FOR MAKING DATABASE WE CAN SIMPLY PUT THE SQL IN THE MYSQL
6. now, back to the comtrade app, copy your own api like this  https://comtradeapi.un.org/data/v1/get/C/A/HS?period=2025,2024,2023,2022,2021,2020&reporterCode=360&partnerCode=156,392,699,842,410&flowCode=X,M&cmdCode=AG4&customsCode=C00&motCode=0&partner2Code=0&breakdownMode=plus&includeDesc=True&subscription-key=your-subscription-key
7. Now use the python code that i have made to ingest the code from the web using api i have saved (u have to logged into the us comtrade to get the api
8. Run this set COMTRADE_API_KEY=349cf65116fbd09582e2104c0e1f4f6c
python ingest.py
NOTE IF YOU ARE USING A DIFFERENT CMD PLEASE OPEN DIRECTORY FIRST
9. Data successfully ingest !!
    <img width="548" height="602" alt="image" src="https://github.com/user-attachments/assets/e2f65d14-9083-41b5-bcac-187daf8da44c" />

#NOTE the ingestion logs doesnt needed for analytics

10. After that, open mysql and export the data

11. export the mysql as a csv so it can be used for analytical (kemlu_trade_db.csv)
12. Now, the data needs to be analytic im using a language and tool , python to make some features and rapidminer for the clustering
13. for the python im using panda
14. make sure the ipynb and the csv file in the same location
15. preprocessing : 
    a. preview the data
    
    b. check duplicate
    
    c. check missing value
    
    d. know all the column
    
    e. data type inconsistency fix (year and trade to numeric)
    
    f. sort data ascending from year
    

    g. using 4 indicator that can be used (Collapse the yearly trade rows into one summary row per column pair, and computing 4 indicator)
    
    h. Normalize indicator
    
16. after that we only use the top 5 partner countries
17. now we compute the indicator across all available year
18. normalize the column 
19.  export the clean data into csv so that can be used for clustering in rapidminer
20. make scenarios evaluate the consistency of the value(real world differences)
scenario 1 : the recent years (2025) drop, the top 5 that has been made previously dropped or not
scenario 2 : if the data suddenly have a spike(down or up) in one value
scenario 3 : if one indicator removed in this case i removed consistency
and comparing all the scenario to make the sensitivity result and save this into csv


Now, using rapidminer we can do the analytics using the kmeans algorithm and random forest
K-means use to solve multi metric trade off
and random forest use to predict growth from 2020-2024 until 2025 (note that in this case its mentioned that high export value doesn't guarantee growth, and high growth doesn't guarantee stability)
and for random forest making label is needed

RAPIDMINER

<img width="2132" height="367" alt="image" src="https://github.com/user-attachments/assets/632bdb87-84ea-442f-af9a-443910bb5329" />

Retrive the csv -> setrole (partner = id) -> select attributes (CAGR_Clipped,Completeness,Consistenct,Log_Export_Value) -> Replace missing value (standard k means) -> Normalized(Z-transformation)-> clustering k means (k = 3, euclidian distance)-> performance-> and dont forget to save to csv as (Kmeans) so it can be used for the dashboard.

and for dashboard im using html css and js
after the dashboard for all the question im making the ai assistant using gemini 



**NOW FOR THE QUESTIONS : **
1. a. Im using API from UN Comtrade and using python to ingest the data from UN Comtrade
   b. the data has been ingest without duplication as seen in the ipynb that the data has 0 duplication and 0 missing value(using not null and on duplicate key update)
   c. The system know the failure when ingesting is when the request to the api is error so that it return error and keep requesting until it sucessful
   d. ingestion logs available in the database kemlu_trade_db.csv
2. A. the indicator that are being used are Total export value, clipped cagr(export growth),consistency and Data Completeness and the five combination that can be used are

<img width="1487" height="307" alt="image" src="https://github.com/user-attachments/assets/86128628-9a86-4fc0-a25d-e692d9193671" />

every indicator can help balancing so that the recommendation result didnot fall into false result like only choose product that value big or just choose small product that suddenly growth a lot.
B.Data mining
a. for this problem im using clustering with k means method where the k = 3 so that we can maping every profile of export market objectively ( the dataset is too big to evaluate one by one), other than that lookung at the export value or growth separately often cause a bias. why usibg k means because the data doesnt have a label so clustering can be used to catch pattern in export data. k means also not too hard, and quick on thousands of data , easy to interpreted by stakeholder

b.preprocessing:
1. data cleaning (checking duplicate and missing value, standarized type and format so no error, and filtering attributes only use export)
2. aggregate and feature engineering, making total export value with summing export value from 2020-2025, making CAGR(growth), consistency and completeness and score
3. CAGR score gas an extreme outlier that clip using quantile clipping
4. Preparing data for rapidminer(csv)

in rapid miner
1. retrieve data (feature for clustering)
2. select role (partner into id)
3. select attribute(cagr_clipped, completeness, consistenct,totalvalue export)
4. normalized (Z-transformation)
5. k-means(k =3, max runs 10, and using euclidian distance)
6. clustering performance(davies bouldin)
7. write csv

c. parameter 
like in rapidminer the parameter is cluster count k =3 using euclidian distance where it has been normalized, attribite that used is cagr clipped consistency completeness and export value
evaluate 
using the performance classification in rapid miner by looking at davies bouldin index where if it close to 0 it is a good model
and for business checking average each cluster to make sure that the cluster has a different characterisctic and domainly logic]

d. method limit interpretation
k means force every data to get into one of the 3 cluster with simmetrical asssumption wben the size of cluster in real life market is not balance. this method only read historical pattern without put any external factor like tax,the sensitifity of cagr will have a spike before clipped using quantile clipping.

C. evaluate analysis

Baseline vs the 3 scenario

<img width="1175" height="340" alt="image" src="https://github.com/user-attachments/assets/045ea4cf-eb96-4010-bc29-334d1849e645" />


in scenario 1 when data from 2025 dropped, theres a significant changes where the first rank still the same but the next years change lioke in south korea the rank dropped from 4 into 16 and usa from 5 to 14, this happend because the data has it big growth happend in 2025 

in scenario 2 one of the export spike 100%, nothing happend the rank stays the smae because every export value has been transform and cagr value has been clipped so that this can reduce the outlier even when it happend 100% spike on one commodity 

in scenario 3 when the consistency dropped, a significant cahnges happened where china still the same in 1 place but soutch korea drop from 2 into 8 and USA from 5 to 20, occured beacuse all of the weight has been denormalized into export alue and data completeness. so that, product that has a stable growth but low voitaile lost its advantage and replace by product that has a sudden spike cagr

these analytics can be trust for the begining with some notes that this analytics have high robustness againts outliers, depending on data completeness and the indicatior design role is crucial.

3. for dashboard can be seen at 
 https://kemenlu-study-case.vercel.app/ 

4. for AI feature prototype that can be used is a chatbot that can be used for clustering otomatically, showing user the data from each country one by one each year, export value, performance, why country rank that way, what is the k means clustering, sensitivity effect

<img width="1632" height="725" alt="image" src="https://github.com/user-attachments/assets/88c5580f-5a26-42c4-bbd7-da0cda20ea81" />


and for the AI answer for this im using two AIs Gemini and ChatGPT

CHATGPT ANSWER
<img width="1167" height="667" alt="image" src="https://github.com/user-attachments/assets/1339d935-cfcc-4db8-b5b9-4fb5e94812bd" />

GEMINI ANSWER
****Top Export Potential Analysis (2020–2025)

Based on the kemlu_trade_db.csv dataset (55,223 rows across 5 partner countries and 1,226 HS-4 commodities), here are the top 5 priority export combinations ranked by Export Potential Score (40% Log Total Export Value, 30% Quantile-Clipped CAGR, 20% YoY Consistency, 10% Data Completeness):

China | HS 2833 — Sulphates; alums; peroxosulphates

Score: 0.9258 | Total Export: $1,511,986,293.83 | Consistency: 100% (5/5 YoY increases)

2020 → 2025: $1.04 → $712,423,191.00 (Raw CAGR: 5,749.80%)

Reason: Ranks #1 due to strong total volume and consecutive annual growth. Data note: Its extreme raw CAGR is driven by a near-zero 2020 base ($1.04), so clipped CAGR is required to prevent outlier distortion.

South Korea | HS 8507 — Electric accumulators, including separators

Score: 0.9256 | Total Export: $1,501,073,291.57 | Consistency: 100% (5/5 YoY increases)

2020 → 2025: $1,841,725.58 → $900,714,255.08 (Raw CAGR: 245.04%)

Reason: Strongest all-around recommendation—large established scale, sustained triple-digit annual expansion from a meaningful 2020 base, and uninterrupted year-over-year growth.

South Korea | HS 7601 — Aluminium; unwrought

Score: 0.8936 | Total Export: $290,029,863.10 | Consistency: 100% (5/5 YoY increases)

2020 → 2025: $487,377.33 → $220,873,209.84 (Raw CAGR: 239.83%)

Reason: High-momentum industrial commodity showing consistent upward demand across the entire 2020–2025 window with no annual contractions.

USA | HS 8418 — Refrigerators, freezers & refrigerating equipment

Score: 0.8488 | Total Export: $226,368,575.19 | Consistency: 80% (4/5 YoY increases)

2020 → 2025: $517,986.78 → $142,023,916.99 (Raw CAGR: 207.33%)

Reason: Rapid market expansion into the USA with strong consistency and over $142M in 2025 export value.

USA | HS 8543 — Electrical machines & apparatus (n.e.c.)

Score: 0.8435 | Total Export: $3,740,060,650.72 | Consistency: 80% (4/5 YoY increases)

2020 → 2025: $34,947,205.47 → $1,012,272,305.07 (Raw CAGR: 96.05%)

Reason: Largest export value among the top 5 ($3.74B total, crossing $1.01B in 2025) with high growth from a mature, reliable baseline ($34.95M in 2020).

Total Export Value by Partner (2020–2025)

China: $346,298,000,602.35

USA: $153,661,742,199.67

Japan: $115,503,779,586.87

India: $106,130,305,250.22

South Korea: $59,521,732,330.96

Key Recommendation Takeaway: Prioritize South Korea (HS 8507) and USA (HS 8543) for immediate export expansion—both combine billion-dollar scale, realistic 2020 baselines, and high growth stability. Treat China (HS 2833) with caution when interpreting raw growth percentages due to its $1.04 starting value in 2020.****


my actual analytics

<img width="1247" height="827" alt="image" src="https://github.com/user-attachments/assets/b649988d-8f20-4dcb-a3c6-f0e3c0721dcf" />

<img width="1253" height="727" alt="image" src="https://github.com/user-attachments/assets/24a430d0-2187-4e4b-9b39-162b1ef12bbf" />

<img width="1227" height="893" alt="image" src="https://github.com/user-attachments/assets/957f3d06-ff02-451a-81ad-c62ef195ceb0" />

<img width="1268" height="872" alt="image" src="https://github.com/user-attachments/assets/fd5f42c1-8110-40d0-9042-e02677285ad7" />

<img width="1247" height="721" alt="image" src="https://github.com/user-attachments/assets/efec32e4-11c9-4c79-8e33-cda3b6b97550" />

Now for the comparison

for total export from 2020-2025 it has the exact match, rank 1,2 and 4 also match between each indicators, except in usa there is a difference for USA in AI answer USA is not in the top 5 but in my answer it is in top 3 this may occured because there can be formula weighting difference between AI and my analytics


and potential error identified is there can be a base effect blindness where taking raw percentage without inspecting the denominator and how to mitigate this is to always pass on the 2020 value 2025 value and cagr clipped to AI and trigger a wrarning when 2020<10.0000,  after this can be happend is aggregation drift where LLMs cannot sum 55k++ rows or compute exact 5 year cagrs, they approximate totals and how to mitigate this, offload all math to sql or python and force the ai to quote only the compute valuse, external knowledge leakage can also occure that can make error when answering general real world trade stats, and to mitigate this we can explicitly bind responses to based on processed dataset and refuse to invert figure when hs code is missintg, and also ai can be over confident casual claims when ai claining why export spike wgeb tge csv only contains numerice trade value by year, and mitigate this by instructing the ai to separate observer quantitative drives from external hypotesis that needed manual policy verification
