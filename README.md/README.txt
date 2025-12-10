HELLO THERE, THIS PROJECT IS IN A NUTSHELL A BINARY CLASSIFICATION, APPLIED IN REAL LIFE SPORT CASE,
I HAVE USED DEAL LIFE DATASET WITH

>>6528 ROWS
>>118 COLUMNS

THE RESULT IS SIMPLE IN A MIXED MARTIAL ARTS CONTEST WHICH ATHLETE OUT OF TWO WINS, THE RESULT IS DERIVED BY UNDERLYING FACTORS ie, IN ML CONTEXT FEATURES.

///////////////////////  PROJECT OVERVIEW: ///////////////////////

This project formulates fight outcome prediction in Mixed Martial Arts (MMA) as a binary classification problem, using real-world historical fight data.

Task: Predict which athlete wins a fight (Red vs Blue corner)

Dataset: Real MMA fight data

Problem Type: Supervised Binary Classification

Domain: Sports Analytics / Applied Machine Learning


////////////////////////////////////////////////////////////////////////////////////////////////

//////////                 DATASET DESCRIPTION:                ////////////////
Rows: 6,528 fights

Initial Columns: 118 features

Final Columns (after preprocessing): 90 features

Each row corresponds to one fight, and features include:

Fighter metadata (age, reach, height)

Performance statistics (striking, takedowns, submissions)

Betting market information (odds)

Fight context (venue, rounds, etc.)

////////////////////////////////////////////////////////////////////////////////////////////////////////////////// 


EACH ROW IS ABOUT A SPECIFIC FIGHT, AND THE COLUMNS ARE FIGHTERS NAME,VENUE, ODDS, PHYSICALS STATS,PERFORMANCE STATS.

                   ////////      PHASE 1: PREPROCESSING:       //////////////

1.DROPPED DATA LEAKAGE FEATURES TO MAKE THE MODEL LEARN BETTER.

2.DROPPED NON-SIGNAL OR NOISY FEATURES.

3.SINCE IT IS A VERY SPARSE DATASET IN SOME FEATUTRES 99% OF ROWS MISS VALUES SO I HAVE CHECKED EACH FEATURES AND CHECKED THEIR PRESENT:MISS RATIO , FEATURES WITH MORE THAN 75% MISSING RATIOS HAS BEEN DROOPED, TO AVOID NOISE,UNWANTED COMPUTATION IN GENERAL.

4.AFTER NOISY OR NO SIGNAL FEATURES HAVE BEEN DROPPED I TREATED SIGNAL FEATURES,

  4.1>> FILLED NUMERICAL MISSING VALUES WITH MEDIAN.
  4.2>> FILLED CATEGORICAL MISSING VALUES WITH "unknown".




                   ////////      PHASE 2: ENCODING       //////////////

1.AS I ALREADY MENTIONED ITS A REALLY SPARSE DATASET EVN AFTER DROPPING MISSING VALUES, THE SIGNAL FEATURES ARE ALSO VERY SPARSE , SO ENCODE EFFICIENTLY IN TERMS OF COMPUTATION AND PERFORMANCE AND JUST TRYING TO PREVNT OVERKILL , I SEPEARTED FEATURES INTO LOW AND HIGH CARDINALITY.

2.ONLY THE LOW CARDINALITY FEATURES ARE ENCODED, SINCE ALMOST EVERY ROW IS UNIQUE ENCODING HIGH CARDINALITY COLUMNS CREATE ADDITIONS 3000 FEATURES.

3.MAKE SURE ANY DATA LEAKY COLUMNS ISNT ENCODED.


                   ////////      PHASE 3:DATA POST-PREPROCESSING       //////////////



1.SPLIT X AND Y, WITH X DENOTING THE PRE-PROCESSING DATASET EXCEPT THE TARGET FEATURE AND Y REPRESENTING THE TARGET FEATURE.

2.RATIO OF SPIT IS TEST:TRAIN==0.2:0.8, FOR MODEL PERFORMANCE AVOIDING OVERFITTING OR WEAKER GENERALIZATIONS PROBLEMS.

3.SCALED THE REMAINING FEATURES WITH A RANGE , BY STANDARD ITS A PRE-PROCESSING STEP I HAVE DONE IT INTENTIONALLY IN LATER PHASE TO AVOID SCALING NOISY FEATURES, FEATURES LIKE WEIGHT ARE IN PUNDS RANGING FROM 125-265 AND RECORDS OR GENDER IN SINGLE DIGIT VALUE SO SCALING IS REQUIRED.

4.AFTER ALL THE PREPROCESSING I WAS LEFT WITH 

>>6528 ROWS 
>>90 COLUMS.


                   ////////      PHASE 4:DATA FITTING AND MODEL BUILDING       //////////////

1. I USED RANDOM FOREST CLASSIFIER FROM SKLEARN A ENSEMBER MODEL FOR BETTER PERFORMANCE, COMPARED TO SIMPLE CLASSIFIER LIKE LOGISTIC REGRESSION.

2.BECAUSE OF THE MODEL SELECTION I MADE , I HAVE ENCODE STRING FEATURES INTO NUMERICAL VALUES SO RANDOM FOREST MODEL CAN BE USED.

3.Class	    Precision	     Recall	      F1	   Support
Red (0)	    0.62	           0.84	     0.71	   758
Blue (1)	0.57	           0.30	     0.39	   548

ABOVE ARE MY INITIAL PERFORMANCE METRICS, AS U CAN SEE THE RECALL VALUE FOR CLASS 1 IS LOW TO FIX THAT I HAVE
1. CHANGED THE THRESHOLD VALUE FOR CLASSIFICATION 
2. ADDED ANOTHER FEATURE WHICH I INITIALLY DIDNT USE 
3.USE TEST CLASS INSTANCE EXPOSURE FOR THE MODEL

BEFORE ODDS AND THRESHOLD CHANGE:

Accuracy ≈ 61%
Blue recall ≈ 30%
Model was badly biased toward Red

AFTER ODDS AND THRESHOLD CHANGE:

Accuracy: 0.65
Red recall: 0.77
Blue recall: 0.48  ✅ BIG jump
Blue precision: 0.60


✅ MODEL GAINED:

+4% accuracy
+18% Blue recall
More balanced predictions

//////////////////  TECHINAL INFO ////////////

CORRELATION VALUES OF FEATURES:


WinStreakDif              0.122525
RedAge                    0.118444
AvgTDDif                  0.114416
BlueAge                   0.109856
RedLosses                 0.104183
RedAvgSigStrPct           0.086994
RedCurrentWinStreak       0.084154
RedAvgTDLanded            0.082882
RedCurrentLoseStreak      0.081195
ReachDif                  0.073190
TotalRoundDif             0.071644
BlueAvgTDLanded           0.071102
RedWinsByDecisionSplit    0.070932
RedAvgTDPct               0.063663
BlueCurrentWinStreak      0.058828
BlueAvgSigStrPct          0.058723
AvgSubAttDif              0.055145
RedTotalRoundsFought      0.054059
HeightDif                 0.050900
LongestWinStreakDif       0.046871


IMPRTANCE OF EACH FEATURES IN DECISON MAKING:

RedExpectedValue       0.044600
RedOdds                0.043166
BlueExpectedValue      0.040743
BlueOdds               0.039594
BlueDecOdds            0.026782
SigStrDif              0.023053
BKOOdds                0.022937
RedDecOdds             0.022553
RSubOdds               0.022230
RKOOdds                0.022213
RedAvgSigStrLanded     0.021915
AvgTDDif               0.021914
BlueAvgSigStrPct       0.021799
BSubOdds               0.021607
RedAvgSigStrPct        0.021504
BlueAvgSigStrLanded    0.019767
RedAvgTDPct            0.018366
RedAvgTDLanded         0.018237
AvgSubAttDif           0.017957
AgeDif                 0.017886


