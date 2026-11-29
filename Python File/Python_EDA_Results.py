Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

= RESTART: C:/Users/DELL/OneDrive/Desktop/Retail_Demand_Forecasting_Project1/retail_eda.py

===== DATASET LOADED SUCCESSFULLY =====

First 5 Rows:
         date  store  item  sales
0  2013-01-01      1     1     13
1  2013-01-02      1     1     11
2  2013-01-03      1     1     14
3  2013-01-04      1     1     13
4  2013-01-05      1     1     10

Dataset Shape:
(913000, 4)

Column Names:
['date', 'store', 'item', 'sales']

Dataset Information:
<class 'pandas.DataFrame'>
RangeIndex: 913000 entries, 0 to 912999
Data columns (total 4 columns):
 #   Column  Non-Null Count   Dtype
---  ------  --------------   -----
 0   date    913000 non-null  str  
 1   store   913000 non-null  int64
 2   item    913000 non-null  int64
 3   sales   913000 non-null  int64
dtypes: int64(3), str(1)
memory usage: 27.9 MB
None

Statistical Summary:
               store           item          sales
count  913000.000000  913000.000000  913000.000000
mean        5.500000      25.500000      52.250287
std         2.872283      14.430878      28.801144
min         1.000000       1.000000       0.000000
25%         3.000000      13.000000      30.000000
50%         5.500000      25.500000      47.000000
75%         8.000000      38.000000      70.000000
max        10.000000      50.000000     231.000000

================================ RESTART: C:/Users/DELL/OneDrive/Desktop/Retail_Demand_Forecasting_Project1/retail_eda.py ===============================

===== DATASET LOADED SUCCESSFULLY =====

First 5 Rows:
         date  store  item  sales
0  2013-01-01      1     1     13
1  2013-01-02      1     1     11
2  2013-01-03      1     1     14
3  2013-01-04      1     1     13
4  2013-01-05      1     1     10

Dataset Shape:
(913000, 4)

Column Names:
['date', 'store', 'item', 'sales']

Dataset Information:
<class 'pandas.DataFrame'>
RangeIndex: 913000 entries, 0 to 912999
Data columns (total 4 columns):
 #   Column  Non-Null Count   Dtype
---  ------  --------------   -----
 0   date    913000 non-null  str  
 1   store   913000 non-null  int64
 2   item    913000 non-null  int64
 3   sales   913000 non-null  int64
dtypes: int64(3), str(1)
memory usage: 27.9 MB
None

Statistical Summary:
               store           item          sales
count  913000.000000  913000.000000  913000.000000
mean        5.500000      25.500000      52.250287
std         2.872283      14.430878      28.801144
min         1.000000       1.000000       0.000000
25%         3.000000      13.000000      30.000000
50%         5.500000      25.500000      47.000000
75%         8.000000      38.000000      70.000000
max        10.000000      50.000000     231.000000
Traceback (most recent call last):
  File "C:/Users/DELL/OneDrive/Desktop/Retail_Demand_Forecasting_Project1/retail_eda.py", line 49, in <module>
    df = pd.read_csv(file_path)
  File "C:\Users\DELL\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\io\parsers\readers.py", line 873, in read_csv
    return _read(filepath_or_buffer, kwds)
  File "C:\Users\DELL\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\io\parsers\readers.py", line 300, in _read
    parser = TextFileReader(filepath_or_buffer, **kwds)
  File "C:\Users\DELL\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\io\parsers\readers.py", line 1645, in __init__
    self._engine = self._make_engine(f, self.engine)
  File "C:\Users\DELL\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\io\parsers\readers.py", line 1904, in _make_engine
    self.handles = get_handle(
  File "C:\Users\DELL\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\io\common.py", line 930, in get_handle
    handle = open(
FileNotFoundError: [Errno 2] No such file or directory: ''

================================ RESTART: C:/Users/DELL/OneDrive/Desktop/Retail_Demand_Forecasting_Project1/retail_eda.py ===============================

===== DATASET LOADED SUCCESSFULLY =====

First 5 Rows:
         date  store  item  sales
0  2013-01-01      1     1     13
1  2013-01-02      1     1     11
2  2013-01-03      1     1     14
3  2013-01-04      1     1     13
4  2013-01-05      1     1     10

Dataset Shape:
(913000, 4)

Column Names:
['date', 'store', 'item', 'sales']

Dataset Information:
<class 'pandas.DataFrame'>
RangeIndex: 913000 entries, 0 to 912999
Data columns (total 4 columns):
 #   Column  Non-Null Count   Dtype
---  ------  --------------   -----
 0   date    913000 non-null  str  
 1   store   913000 non-null  int64
 2   item    913000 non-null  int64
 3   sales   913000 non-null  int64
dtypes: int64(3), str(1)
memory usage: 27.9 MB
None

Statistical Summary:
               store           item          sales
count  913000.000000  913000.000000  913000.000000
mean        5.500000      25.500000      52.250287
std         2.872283      14.430878      28.801144
min         1.000000       1.000000       0.000000
25%         3.000000      13.000000      30.000000
50%         5.500000      25.500000      47.000000
75%         8.000000      38.000000      70.000000
max        10.000000      50.000000     231.000000

========== DATA CLEANING & VALIDATION ==========

1. Data Types:
date     datetime64[us]
store             int64
item              int64
sales             int64
dtype: object

2. Missing Values:
date     0
store    0
item     0
sales    0
dtype: int64

3. Duplicate Records:
0

4. Duplicate Date-Store-Item Records:
0

5. Negative Sales:
0

6. Zero Sales Records:
1

7. Date Range:
Start Date: 2013-01-01 00:00:00
End Date: 2017-12-31 00:00:00

8. Unique Stores: 10
Unique Items: 50

========== VALIDATION COMPLETED ==========

================================ RESTART: C:/Users/DELL/OneDrive/Desktop/Retail_Demand_Forecasting_Project1/retail_eda.py ===============================

===== DATASET LOADED SUCCESSFULLY =====

First 5 Rows:
         date  store  item  sales
0  2013-01-01      1     1     13
1  2013-01-02      1     1     11
2  2013-01-03      1     1     14
3  2013-01-04      1     1     13
4  2013-01-05      1     1     10

Dataset Shape:
(913000, 4)

Column Names:
['date', 'store', 'item', 'sales']

Dataset Information:
<class 'pandas.DataFrame'>
RangeIndex: 913000 entries, 0 to 912999
Data columns (total 4 columns):
 #   Column  Non-Null Count   Dtype
---  ------  --------------   -----
 0   date    913000 non-null  str  
 1   store   913000 non-null  int64
 2   item    913000 non-null  int64
 3   sales   913000 non-null  int64
dtypes: int64(3), str(1)
memory usage: 27.9 MB
None

Statistical Summary:
               store           item          sales
count  913000.000000  913000.000000  913000.000000
mean        5.500000      25.500000      52.250287
std         2.872283      14.430878      28.801144
min         1.000000       1.000000       0.000000
25%         3.000000      13.000000      30.000000
50%         5.500000      25.500000      47.000000
75%         8.000000      38.000000      70.000000
max        10.000000      50.000000     231.000000

========== DATA CLEANING & VALIDATION ==========

1. Data Types:
date     datetime64[us]
store             int64
item              int64
sales             int64
dtype: object

2. Missing Values:
date     0
store    0
item     0
sales    0
dtype: int64

3. Duplicate Records:
0

4. Duplicate Date-Store-Item Records:
0

5. Negative Sales:
0

6. Zero Sales Records:
1

7. Date Range:
Start Date: 2013-01-01 00:00:00
End Date: 2017-12-31 00:00:00

8. Unique Stores: 10
Unique Items: 50

========== VALIDATION COMPLETED ==========

========== DATASET LOADED ==========
Total Records: 913000
Columns: ['date', 'store', 'item', 'sales']

========== DATA VALIDATION ==========

Missing Values:
date     0
store    0
item     0
sales    0
dtype: int64

Duplicate Records:
0

Negative Sales:
0

Zero Sales:
1

========== STATISTICAL ANALYSIS ==========

Sales Statistics:
count    913000.000000
mean         52.250287
std          28.801144
min           0.000000
25%          30.000000
50%          47.000000
75%          70.000000
max         231.000000
Name: sales, dtype: float64

Total Sales: 47704512
Average Sales: 52.25
Median Sales: 47.0
Maximum Sales: 231
Minimum Sales: 0
Sales Standard Deviation: 28.8

========== STORE-WISE ANALYSIS ==========
   store  total_sales  average_sales  max_sales  min_sales
1      2      6120128      67.033165        231          3
7      8      5856169      64.142048        204          4
2      3      5435144      59.530602        196          3
9     10      5360158      58.709288        187          3
8      9      5025976      55.049025        195          4
3      4      5012639      54.902946        186          4
0      1      4315603      47.268379        155          1
4      5      3631016      39.770164        130          2
5      6      3627670      39.733516        134          0
6      7      3320009      36.363735        122          1

========== ITEM-WISE ANALYSIS ==========


========== TOP 10 ITEMS ==========
    item  total_sales  average_sales  max_sales  min_sales
14    15      1607442      88.030778        231         17
27    28      1604713      87.881325        206         16
12    13      1539621      84.316594        210         20
17    18      1538876      84.275794        208         18
24    25      1473334      80.686418        193         18
44    45      1471467      80.584173        205         18
37    38      1470330      80.521906        188         15
21    22      1469971      80.502245        214         14
35    36      1406548      77.028916        188         16
7      8      1405108      76.950055        181         15

========== BOTTOM 10 ITEMS ==========
    item  total_sales  average_sales  max_sales  min_sales
36    37       534258      29.258379         74          3
39    40       534094      29.249398         74          3
33    34       469935      25.735761         79          2
15    16       468480      25.656079         70          2
26    27       402628      22.049726         59          1
3      4       401907      22.010241         66          0
46    47       401781      22.003341         61          2
40    41       401759      22.002136         60          2
0      1       401384      21.981599         59          1
4      5       335230      18.358708         50          1

========== MONTHLY SALES ==========


========== YEARLY SALES ==========
   year     sales
0  2013   7941243
1  2014   9135482
2  2015   9536887
3  2016  10357160
4  2017  10733740

========== MONTH-WISE PATTERN ==========
    month  total_sales  average_sales
0       1      2753149      35.524503
1       2      2776177      39.378397
2       3      3666182      47.305574
3       4      4136467      55.152893
4       5      4582437      59.128219
5       6      4726911      63.025480
6       7      5192393      66.998619
7       8      4580655      59.105226
8       9      4130457      55.072760
9      10      3967520      51.193806
10     11      4141356      55.218080
11     12      3050808      39.365265

========== STORE-ITEM ANALYSIS ==========
     store  item   sales
77       2    28  205677
64       2    15  205569
67       2    18  197422
364      8    15  197295
62       2    13  197031
377      8    28  196867
367      8    18  189576
362      8    13  189575
74       2    25  188856
94       2    45  188774
87       2    38  188533
71       2    22  188096
114      3    15  183373
127      3    28  182862
374      8    25  181221
57       2     8  180939
464     10    15  180757
387      8    38  180679
394      8    45  180667
371      8    22  180618

================================ RESTART: C:/Users/DELL/OneDrive/Desktop/Retail_Demand_Forecasting_Project1/retail_eda.py ===============================

===== DATASET LOADED SUCCESSFULLY =====

First 5 Rows:
         date  store  item  sales
0  2013-01-01      1     1     13
1  2013-01-02      1     1     11
2  2013-01-03      1     1     14
3  2013-01-04      1     1     13
4  2013-01-05      1     1     10

Dataset Shape:
(913000, 4)

Column Names:
['date', 'store', 'item', 'sales']

Dataset Information:
<class 'pandas.DataFrame'>
RangeIndex: 913000 entries, 0 to 912999
Data columns (total 4 columns):
 #   Column  Non-Null Count   Dtype
---  ------  --------------   -----
 0   date    913000 non-null  str  
 1   store   913000 non-null  int64
 2   item    913000 non-null  int64
 3   sales   913000 non-null  int64
dtypes: int64(3), str(1)
memory usage: 27.9 MB
None

Statistical Summary:
               store           item          sales
count  913000.000000  913000.000000  913000.000000
mean        5.500000      25.500000      52.250287
std         2.872283      14.430878      28.801144
min         1.000000       1.000000       0.000000
25%         3.000000      13.000000      30.000000
50%         5.500000      25.500000      47.000000
75%         8.000000      38.000000      70.000000
max        10.000000      50.000000     231.000000

========== DATA CLEANING & VALIDATION ==========

1. Data Types:
date     datetime64[us]
store             int64
item              int64
sales             int64
dtype: object

2. Missing Values:
date     0
store    0
item     0
sales    0
dtype: int64

3. Duplicate Records:
0

4. Duplicate Date-Store-Item Records:
0

5. Negative Sales:
0

6. Zero Sales Records:
1

7. Date Range:
Start Date: 2013-01-01 00:00:00
End Date: 2017-12-31 00:00:00

8. Unique Stores: 10
Unique Items: 50

========== VALIDATION COMPLETED ==========

========== DATASET LOADED ==========
Total Records: 913000
Columns: ['date', 'store', 'item', 'sales']

========== DATA VALIDATION ==========

Missing Values:
date     0
store    0
item     0
sales    0
dtype: int64

Duplicate Records:
0

Negative Sales:
0

Zero Sales:
1

========== STATISTICAL ANALYSIS ==========

Sales Statistics:
count    913000.000000
mean         52.250287
std          28.801144
min           0.000000
25%          30.000000
50%          47.000000
75%          70.000000
max         231.000000
Name: sales, dtype: float64

Total Sales: 47704512
Average Sales: 52.25
Median Sales: 47.0
Maximum Sales: 231
Minimum Sales: 0
Sales Standard Deviation: 28.8

========== STORE-WISE ANALYSIS ==========
   store  total_sales  average_sales  max_sales  min_sales
1      2      6120128      67.033165        231          3
7      8      5856169      64.142048        204          4
2      3      5435144      59.530602        196          3
9     10      5360158      58.709288        187          3
8      9      5025976      55.049025        195          4
3      4      5012639      54.902946        186          4
0      1      4315603      47.268379        155          1
4      5      3631016      39.770164        130          2
5      6      3627670      39.733516        134          0
6      7      3320009      36.363735        122          1

========== ITEM-WISE ANALYSIS ==========


========== TOP 10 ITEMS ==========
    item  total_sales  average_sales  max_sales  min_sales
14    15      1607442      88.030778        231         17
27    28      1604713      87.881325        206         16
12    13      1539621      84.316594        210         20
17    18      1538876      84.275794        208         18
24    25      1473334      80.686418        193         18
44    45      1471467      80.584173        205         18
37    38      1470330      80.521906        188         15
21    22      1469971      80.502245        214         14
35    36      1406548      77.028916        188         16
7      8      1405108      76.950055        181         15

========== BOTTOM 10 ITEMS ==========
    item  total_sales  average_sales  max_sales  min_sales
36    37       534258      29.258379         74          3
39    40       534094      29.249398         74          3
33    34       469935      25.735761         79          2
15    16       468480      25.656079         70          2
26    27       402628      22.049726         59          1
3      4       401907      22.010241         66          0
46    47       401781      22.003341         61          2
40    41       401759      22.002136         60          2
0      1       401384      21.981599         59          1
4      5       335230      18.358708         50          1

========== MONTHLY SALES ==========


========== YEARLY SALES ==========
   year     sales
0  2013   7941243
1  2014   9135482
2  2015   9536887
3  2016  10357160
4  2017  10733740

========== MONTH-WISE PATTERN ==========
    month  total_sales  average_sales
0       1      2753149      35.524503
1       2      2776177      39.378397
2       3      3666182      47.305574
3       4      4136467      55.152893
4       5      4582437      59.128219
5       6      4726911      63.025480
6       7      5192393      66.998619
7       8      4580655      59.105226
8       9      4130457      55.072760
9      10      3967520      51.193806
10     11      4141356      55.218080
11     12      3050808      39.365265

========== STORE-ITEM ANALYSIS ==========
     store  item   sales
77       2    28  205677
64       2    15  205569
67       2    18  197422
364      8    15  197295
62       2    13  197031
377      8    28  196867
367      8    18  189576
362      8    13  189575
74       2    25  188856
94       2    45  188774
87       2    38  188533
71       2    22  188096
114      3    15  183373
127      3    28  182862
374      8    25  181221
57       2     8  180939
464     10    15  180757
387      8    38  180679
394      8    45  180667
371      8    22  180618

================================ RESTART: C:/Users/DELL/OneDrive/Desktop/Retail_Demand_Forecasting_Project1/retail_eda.py ===============================

===== DATASET LOADED SUCCESSFULLY =====

First 5 Rows:
         date  store  item  sales
0  2013-01-01      1     1     13
1  2013-01-02      1     1     11
2  2013-01-03      1     1     14
3  2013-01-04      1     1     13
4  2013-01-05      1     1     10

Dataset Shape:
(913000, 4)

Column Names:
['date', 'store', 'item', 'sales']

Dataset Information:
<class 'pandas.DataFrame'>
RangeIndex: 913000 entries, 0 to 912999
Data columns (total 4 columns):
 #   Column  Non-Null Count   Dtype
---  ------  --------------   -----
 0   date    913000 non-null  str  
 1   store   913000 non-null  int64
 2   item    913000 non-null  int64
 3   sales   913000 non-null  int64
dtypes: int64(3), str(1)
memory usage: 27.9 MB
None

Statistical Summary:
               store           item          sales
count  913000.000000  913000.000000  913000.000000
mean        5.500000      25.500000      52.250287
std         2.872283      14.430878      28.801144
min         1.000000       1.000000       0.000000
25%         3.000000      13.000000      30.000000
50%         5.500000      25.500000      47.000000
75%         8.000000      38.000000      70.000000
max        10.000000      50.000000     231.000000

========== DATA CLEANING & VALIDATION ==========

1. Data Types:
date     datetime64[us]
store             int64
item              int64
sales             int64
dtype: object

2. Missing Values:
date     0
store    0
item     0
sales    0
dtype: int64

3. Duplicate Records:
0

4. Duplicate Date-Store-Item Records:
0

5. Negative Sales:
0

6. Zero Sales Records:
1

7. Date Range:
Start Date: 2013-01-01 00:00:00
End Date: 2017-12-31 00:00:00

8. Unique Stores: 10
Unique Items: 50

========== VALIDATION COMPLETED ==========

========== DATASET LOADED ==========
Total Records: 913000
Columns: ['date', 'store', 'item', 'sales']

========== DATA VALIDATION ==========

Missing Values:
date     0
store    0
item     0
sales    0
dtype: int64

Duplicate Records:
0

Negative Sales:
0

Zero Sales:
1

========== STATISTICAL ANALYSIS ==========

Sales Statistics:
count    913000.000000
mean         52.250287
std          28.801144
min           0.000000
25%          30.000000
50%          47.000000
75%          70.000000
max         231.000000
Name: sales, dtype: float64

Total Sales: 47704512
Average Sales: 52.25
Median Sales: 47.0
Maximum Sales: 231
Minimum Sales: 0
Sales Standard Deviation: 28.8

========== STORE-WISE ANALYSIS ==========
   store  total_sales  average_sales  max_sales  min_sales
1      2      6120128      67.033165        231          3
7      8      5856169      64.142048        204          4
2      3      5435144      59.530602        196          3
9     10      5360158      58.709288        187          3
8      9      5025976      55.049025        195          4
3      4      5012639      54.902946        186          4
0      1      4315603      47.268379        155          1
4      5      3631016      39.770164        130          2
5      6      3627670      39.733516        134          0
6      7      3320009      36.363735        122          1

========== ITEM-WISE ANALYSIS ==========


========== TOP 10 ITEMS ==========
    item  total_sales  average_sales  max_sales  min_sales
14    15      1607442      88.030778        231         17
27    28      1604713      87.881325        206         16
12    13      1539621      84.316594        210         20
17    18      1538876      84.275794        208         18
24    25      1473334      80.686418        193         18
44    45      1471467      80.584173        205         18
37    38      1470330      80.521906        188         15
21    22      1469971      80.502245        214         14
35    36      1406548      77.028916        188         16
7      8      1405108      76.950055        181         15

========== BOTTOM 10 ITEMS ==========
    item  total_sales  average_sales  max_sales  min_sales
36    37       534258      29.258379         74          3
39    40       534094      29.249398         74          3
33    34       469935      25.735761         79          2
15    16       468480      25.656079         70          2
26    27       402628      22.049726         59          1
3      4       401907      22.010241         66          0
46    47       401781      22.003341         61          2
40    41       401759      22.002136         60          2
0      1       401384      21.981599         59          1
4      5       335230      18.358708         50          1

========== MONTHLY SALES ==========


========== YEARLY SALES ==========
   year     sales
0  2013   7941243
1  2014   9135482
2  2015   9536887
3  2016  10357160
4  2017  10733740

========== MONTH-WISE PATTERN ==========
    month  total_sales  average_sales
0       1      2753149      35.524503
1       2      2776177      39.378397
2       3      3666182      47.305574
3       4      4136467      55.152893
4       5      4582437      59.128219
5       6      4726911      63.025480
6       7      5192393      66.998619
7       8      4580655      59.105226
8       9      4130457      55.072760
9      10      3967520      51.193806
10     11      4141356      55.218080
11     12      3050808      39.365265

========== STORE-ITEM ANALYSIS ==========
     store  item   sales
77       2    28  205677
64       2    15  205569
67       2    18  197422
364      8    15  197295
62       2    13  197031
377      8    28  196867
367      8    18  189576
362      8    13  189575
74       2    25  188856
94       2    45  188774
87       2    38  188533
71       2    22  188096
114      3    15  183373
127      3    28  182862
374      8    25  181221
57       2     8  180939
464     10    15  180757
387      8    38  180679
394      8    45  180667
371      8    22  180618

========== EDA COMPLETED SUCCESSFULLY ==========
Total Records: 913000
Total Stores: 10
Total Items: 50
Total Sales: 47704512

Results saved in:
C:/Users/DELL/OneDrive/Desktop/Retail_Demand_Forecasting_Project1/DataSet\Python_EDA_Results

Generated files:
- store_analysis.csv
- item_analysis.csv
- top_10_items.csv
- bottom_10_items.csv
- monthly_sales_analysis.csv
- yearly_sales_analysis.csv
- month_pattern_analysis.csv
- store_item_analysis.csv
- yearly_sales_trend.png
- monthly_sales_trend.png
- store_sales_comparison.png
- top_10_items_chart.png
- monthly_seasonality_pattern.png

========== PROGRAM FINISHED ==========
