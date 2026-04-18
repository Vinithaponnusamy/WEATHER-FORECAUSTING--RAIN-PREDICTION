Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> 
=== RESTART: C:/Users/ACER/AppData/Local/Programs/Python/Python313/sample2.py ==

✅ DATASET LOADED SUCCESSFULLY
Total Records: 60000
Columns: Index(['time', 'tavg', 'tmin', 'tmax', 'prcp', 'snow', 'wdir', 'wspd', 'wpgt',
       'pres', 'tsun', 'station', 'latitude', 'longitude', 'region',
       'country'],
      dtype='str')

✅ Missing values handled

✅ Target column Rain created

✅ Encoding completed
Total Features: 344

✅ Scaling Completed

==============================
DECISION TREE MODEL
==============================
Accuracy: 0.7705
[[7369 1382]
 [1372 1877]]
              precision    recall  f1-score   support

           0       0.84      0.84      0.84      8751
           1       0.58      0.58      0.58      3249

    accuracy                           0.77     12000
   macro avg       0.71      0.71      0.71     12000
weighted avg       0.77      0.77      0.77     12000


==============================
KNN MODEL
==============================
Accuracy: 0.80975
[[7912  839]
 [1444 1805]]
              precision    recall  f1-score   support

           0       0.85      0.90      0.87      8751
           1       0.68      0.56      0.61      3249

    accuracy                           0.81     12000
   macro avg       0.76      0.73      0.74     12000
weighted avg       0.80      0.81      0.80     12000


==============================
NAIVE BAYES MODEL
==============================
Accuracy: 0.4454166666666667
[[2247 6504]
 [ 151 3098]]
              precision    recall  f1-score   support

           0       0.94      0.26      0.40      8751
           1       0.32      0.95      0.48      3249

    accuracy                           0.45     12000
   macro avg       0.63      0.61      0.44     12000
weighted avg       0.77      0.45      0.42     12000


==============================
MODEL COMPARISON
==============================
Decision Tree Accuracy: 0.7705
KNN Accuracy: 0.80975
Naive Bayes Accuracy: 0.4454166666666667

==============================
BEST MODEL RESULT
==============================
✅ Best Model: KNN
✅ Best Accuracy: 0.80975

=== RESTART: C:/Users/ACER/AppData/Local/Programs/Python/Python313/sample2.py ==

✅ DATASET LOADED SUCCESSFULLY
Total Records: 60000
Columns: Index(['time', 'tavg', 'tmin', 'tmax', 'prcp', 'snow', 'wdir', 'wspd', 'wpgt',
       'pres', 'tsun', 'station', 'latitude', 'longitude', 'region',
       'country'],
      dtype='str')

 Missing values handled

 Target column Rain created

 Encoding completed
Total Features: 344

 Scaling Completed

==============================
DECISION TREE MODEL
==============================
Accuracy: 0.7705
[[7369 1382]
 [1372 1877]]
              precision    recall  f1-score   support

           0       0.84      0.84      0.84      8751
           1       0.58      0.58      0.58      3249

    accuracy                           0.77     12000
   macro avg       0.71      0.71      0.71     12000
weighted avg       0.77      0.77      0.77     12000


==============================
KNN MODEL
==============================
Accuracy: 0.80975
[[7912  839]
 [1444 1805]]
              precision    recall  f1-score   support

           0       0.85      0.90      0.87      8751
           1       0.68      0.56      0.61      3249

    accuracy                           0.81     12000
   macro avg       0.76      0.73      0.74     12000
weighted avg       0.80      0.81      0.80     12000


==============================
NAIVE BAYES MODEL
==============================
Accuracy: 0.4454166666666667
[[2247 6504]
 [ 151 3098]]
              precision    recall  f1-score   support

           0       0.94      0.26      0.40      8751
           1       0.32      0.95      0.48      3249

    accuracy                           0.45     12000
   macro avg       0.63      0.61      0.44     12000
weighted avg       0.77      0.45      0.42     12000


==============================
MODEL COMPARISON
==============================
Decision Tree Accuracy: 0.7705
KNN Accuracy: 0.80975
Naive Bayes Accuracy: 0.4454166666666667

==============================
BEST MODEL RESULT
==============================
 Best Model: KNN
 Best Accuracy: 0.80975
