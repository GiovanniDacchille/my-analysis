# Card check: 30 random cards against their slides (check 3)

Sample: 30 of 779 cards, drawn with random.Random(2026).sample over the sorted card_ids (all files in data/derived/cards/, incl. L25_extra).
For each card: read the slide text, then write **ok**, **wrong** (the answer contradicts the slide) or **outside** (the answer adds something the slide does not say) after Verdict.

## L05_C02 (slides 7)

**Q:** Which four key data properties should be considered in EDA?

**A:** Structure (the shape of a data file), granularity, temporality, and faithfulness.

Slide text:

> [slide 7] Structure -- the "shape" of a data file 4703861 Granularity -- how fine/coarse is each datum Temporality -- how is the data situated in time Key Data Faithfulness -- how well does the data Properties to capture "reality" Consider in EDA 7

Verdict: ok

## L11_C28 (slides 68)

**Q:** In the cat-age example with two features (length and weight) how many parameters does the model have?

**A:** Three: an intercept parameter, a parameter for length and a parameter for weight.

Slide text:

> [slide 68] Extending SLR to more than one input In SLR, we predict one output with one input. 3111292 In real prediction scenarios, we often want to account for more than one input. Example: Predict cat's ages as a linear model of 2 features: length and weight . intercept parameter parameter for length for weight 68

Verdict: ok

## L18_C05 (slides 9)

**Q:** Does a correlation of r=0 between X and Y guarantee that X and Y are independent?

**A:** No. r=0 does not guarantee independence, although if knowing X tells you nothing about Y then X and Y are independent and Cov(X,Y)=0.

Slide text:

> [slide 9] Covariance and Correlation: The Basics Covariance is the expected product of deviations from expectation. 2206449 . Think of covariance as unstandardized correlation (i.e., correlation on a raw scale, not [-1,1]) X in standard units If r=0 for X and Y, then Cov(X,Y) = 0. If knowing X tells you nothing about Y, then X and Y are independent, and Cov(X,Y) = 0. We want you to conceptually understand covariance. Don't worry about computing it by hand. 9 r=0 does not guarantee independence.

Verdict: ok

## L18_C15 (slides 36)

**Q:** What does the bias of an estimator measure?

**A:** On average, how close the estimator's values are to the true parameter μ across parallel sampling universes.

Slide text:

> [slide 36] Properties of the estimator Data-generating process (DGP): 2206449 There are infinite possible samples of size n we could have drawn! But, we observe just one sample. What is the behavior of across parallel sampling universes? Bias of : On average, how close are the 's to 𝜇? Variance of : How spread out are the 's from each other? MSE of : What's the expected squared difference between and 𝜇? 36

Verdict: ok

## L23_C03 (slides 8)

**Q:** What shape does the decision boundary of a logistic regression model take?

**A:** For logistic regression the decision boundary is a hyperplane, a linear combination of the features in p dimensions: a 1D point with one feature and a 2D line with two features.

Slide text:

> [slide 8] Decision Boundaries A decision boundary splits the data into predicted classes based on features. 4269615 ● For logistic regression, the decision boundary is a hyperplane: a linear combination of the features in p-dimensions. This side of boundary: Predict 1 This side of boundary: Predict 1 1 feature: Decision boundary is a 1D point 2 features: Decision boundary is a 2D line 8

Verdict: ok

## L04_C16 (slides 32)

**Q:** What does `groupby("year").size()` return?

**A:** A Series with the number of rows in each group. It is similar to `value_counts()`, though `size()` does not sort by number of rows.

Slide text:

> [slide 32] .size() 2063584 groupby("year") .size() 1992 3 ak 1992 3 ak 1992 mi NaN 1996 1 tx Series object with # of rows in each group. 2000 4 fl 1996 1 hi 1996 1 tx 1992 2 1992 mi 1996 1 hi 1996 2 NaN 2000 9 2000 4 NaN 2000 4 fl 2000 2 ca 2000 9 NaN Similar to value_counts() 2000 6 sd (though size() does not sort 2000 2 ca by # of rows). 2000 6 sd 32

Verdict: ok

## L08_C19 (slides 54)

**Q:** What tradeoff does the lecture point out about plotting percent change instead of number of procedures?

**A:** Percent change highlights change in the relative share of all procedures but obscures the change in number of procedures; number of procedures highlights # procedures but obscures the abortion increase.

Slide text:

> [slide 54] Tradeoffs - What does each plot obscure or highlight? 3976952 Highlights # procedures. Highlights percent change. Obscures abortion increase. Obscures total # of procedures. Highlights change in relative share of all procedures. Obscures change in # procedures. 54

Verdict: outside (slide lists percent change and relative share separately; it does not establish that plotting percent change highlights changes in relative share)

## L21_C16 (slides 34)

**Q:** What is the difference between a fact table and a dimension table?

**A:** A fact table is the central table with information linking its entries to the dimension tables — few columns, many records; a dimension table holds more detailed information about each type of fact — more columns, fewer records.

Slide text:

> [slide 34] Multidimensional Data To minimize redundant storage, DBs store data across fact and dimension tables. 3347702 Fact table: Central table w/ info to link its entries to other dimension tables. Few columns, many records. Dimension table: More detailed information about each type of fact. More columns and fewer records. . . . . . . . . . Granularity: Every possible drink+topping combinations across all stores. Lots of rows! 34

Verdict: ok

## L22_C07 (slides 22)

**Q:** What is the modeling goal when the response is binary?

**A:** Model the probability that a datapoint belongs to Class 1, so predictions are probability estimates between 0 and 1.

Slide text:

> [slide 22] Predicting Probabilities Our curve models the probability that Y = 1 for a particular value of x. 3442548 This is consistent with our observation that all predictions should be between 0 and 1. ● The predictions represent probability estimates. New modeling goal: Model the probability of a datapoint belonging to Class 1. 22

Verdict: ok

## L19_C30 (slides 40)

**Q:** How can uncertainty in the fitted coefficient of the earnings regression be measured?

**A:** With the bootstrap.

Slide text:

> [slide 40] Correlational inference as regression Let's return to our original regression: 1897027 is our "best guess" of the association between earnings and degrees, without adjusting for any other variable. How could we measure uncertainty in ? Once again, the bootstrap! 40

Verdict: ok

## L15_C11 (slides 32;33)

**Q:** Which gets closer to the minimum within one epoch: gradient descent or mini-batch gradient descent?

**A:** Mini-batch gradient descent, because one epoch contains many updates and is more efficient per epoch, even though each update is only approximate.

Slide text:

> [slide 32] Efficiency of Gradient Descent 4168159 In general, which of these will get you closer to a minimum of a function? A. One epoch of gradient descent updates. B. One epoch of mini-batch gradient descent updates. C. They are about the same. Solution: Even though each update of mini-batch gradient descent is only approximate, mini-batch gradient descent is more efficient per epoch. See next slide! 32
>
> [slide 33] Mini-batch Gradient Descent is More Efficient Per Epoch 4168159 Gradient Descent Mini-batch Gradient Descent One Epoch, One Exact Update of Parameters One Epoch, Many Approximate Updates Image Credit: Narges Norouzi One epoch of mini-batch GD gets us closer to the minimum! 33

Verdict: ok

## L20_C17 (slides 33)

**Q:** What does the OFFSET keyword do?

**A:** It tells SQL to skip the first N rows of the output, then apply LIMIT.

Slide text:

> [slide 33] OFFSET and LIMIT The LIMIT keyword lets you retrieve N rows (like df.head(n)). 4071439 SELECT * FROM Dragon LIMIT 2 ; Dragon The OFFSET keyword tells SQL to skip the first N rows of the output, then apply LIMIT. SELECT * FROM Dragon LIMIT 2 OFFSET 1; ⚠ Unless you use ORDER BY, there is no guaranteed order of rows in the table! 33

Verdict: ok

## L19_C21 (slides 28)

**Q:** In the earnings regression that also adjusts for family wealth, what does the coefficient on degree status represent?

**A:** How much higher predicted earnings are for a degree holder relative to someone without a degree, holding family wealth constant.

Slide text:

> [slide 28] Correlational inference as regression 1897027 It looks like wealth is a potential confounder. So, let's adjust for it in our OLS model: : What are the predicted lifetime earnings for someone without a college degree and with zero family wealth? : How much higher are predicted earnings for a degree-holder, relative to someone without a degree, holding family wealth constant? : Slido! 28

Verdict: ok

## L25_C29 (slides 132)

**Q:** Geometrically, what does PCA do to the data matrix?

**A:** It first centers the data, then rotates it so that the direction with the greatest variance is aligned with the x-axis.

Slide text:

> [slide 132] How PCA Transforms Data, Visually PCA first centers the data matrix, then rotates it so that the direction with the greatest 4077388 variance is aligned with the x-axis. [ We saw this "changing frame of reference" earlier. ] center V Rotate by 132

Verdict: ok

## L17_C23 (slides 67;71)

**Q:** What is Var(X + Y) in terms of Var(X), Var(Y) and Cov(X, Y)?

**A:** Var(X) + Var(Y) + 2Cov(X, Y). The covariance term is 0 when X and Y are independent so then Var(X + Y) = Var(X) + Var(Y).

Slide text:

> [slide 67] Properties of Variance [2/2] Recall definition of variance: 4130068 Properties: 1. Variance is non-linear: 2. Variance of sums of RVs is affected by the independence of the RVs: Formula intuition in skipped slides. Covariance of X and Y. "Unscaled" correlation. "How much do X and Y tend to move in the same direction?" Cov(X,Y)=0 if X and Y are independent 67
>
> [slide 71] Variance of 2X vs X + X 1 1 2 Let X and X be numbers on two independent dice rolls. 4130068 1 2 2 Var(2X ) = 22Var(X ) = 4Var(X ) 1 1 1 0 Var(X +X ) = Var(X ) + Var(X ) + 2Cov(X , X ) = 2Var(X ) 1 2 1 2 1 2 1 X , X independent 1 2 Alternate Solution: Var(X + X ) = Var(X ) + Var(X ) + 2Cov(X ,X ) = 4Var(X ). 1 1 1 1 1 1 1 Note that Cov(X,X) = E[(X - 𝜇)(X - 𝜇)] = E[(X - 𝜇)2] = Var(X) 71 Var(X )=Var(X )=35/12. See appendix. 1 2

Verdict: ok

## L25_C50 (slides 104)

**Q:** In the derivation, why is a Lagrange multiplier λ introduced when optimizing for w?

**A:** Without the constraint the loss could be reduced by making w really big (to infinity), so λ adds the orthonormality constraint ww^T = 1 to the optimization problem.

Slide text:

> [slide 104] d 1 Wd Simplified Derivation: Optimizing for w * 1 X Z n - n Minimize the loss with respect to w: 4077388 Make w really big (to infinity) … but we have the orthonormality constraint wwT=1 Use Lagrange multiplier 𝜆 to introduce the constraint wwT=1 to our optimization problem: Intuition for Lagrange multiplier: When we take partial derivative with respect to λ and set equal to 0 to minimize L, we will recover the constraint: 104

Verdict: ok

## L21_C01 (slides 4)

**Q:** What does a primary key constraint require of a column?

**A:** That the values in that column must uniquely identify rows of the table.

Slide text:

> [slide 4] Clarification: Primary keys and foreign keys A primary key constraint tells SQL that the values in a column must uniquely identify rows. 3347702 A foreign key constraint tells SQL that all values in a column of a child table must exist in a primary key column of a parent table. No orphan records! name spotted name born cute TEXT , Foreign Key DATE TEXT , Primary Key INT , >=2000 INT hiccup 2011-01-01 hiccup 2010 10 drogon 2012-12-28 drogon 2011 -100 Duplicates dragon 2 2020-09-01 OK here! dragon 2 2019 0 drogon 2017-12-12 charizard 4 Not allowed!

Verdict: ok

## L16_C02 (slides 9)

**Q:** Besides regularizing, what two options resolve the linear dependence caused by using all one-hot encoded columns with a bias column?

**A:** Designate one one-hot encoded column as a reference level and remove it from the design matrix, or do not include a bias column (remove the intercept).

Slide text:

> [slide 9] One-hot Encode Wisely! How to resolve? 2649291 1. Designate a one-hot encoded column as a reference level and remove the column from X. 2. Do not include a bias column (i.e., remove the intercept). 3. Regularize. More later today 🙂. or No information is lost. The omitted column is a linear combination of the remaining columns. This choice is about interpretation. Predictions are always the same for Options 1 and 2. 9

Verdict: ok

## L09_C06 (slides 18)

**Q:** What does Gallup's smaller 1936 poll suggest about the importance of sample size?

**A:** A huge sample size does not fix a bad sampling method: Gallup's more representative random sample of 50,000 estimated 56% for Roosevelt, much closer to the actual 61%, than the Literary Digest poll of 10,000,000.

Slide text:

> [slide 18] George Gallup's Poll: Election Prediction George Gallup, a rising statistician, also 2140781 % Roosevelt # surveyed made predictions about the 1936 elections. The Literary Digest 43% 10,000,000 His estimate was much closer despite poll having a smaller sample size of 50,000. Actual election 61% All voters (~45,000,000) Gallup's secret sauce: A more representative random sample. George Gallup's 56% 50,000 poll A huge sample size does not fix a bad sampling method ! But, in the last part of the lecture, we will discuss how to salvage the non-representative Literary Digest sample. The payoff is coming, be patient! 18 Adapted from Statistics by Freedman, Pisani, and Purves, W.W. Norton NY

Verdict: ok

## L01_C03 (slides 14)

**Q:** Why was obtaining the audit data itself a lesson in collaboration?

**A:** The data on who was audited came from the IRS, obtained through a partnership between researchers and the IRS. The slide notes such collaboration, whether across agencies or industry teams, is often messy.

Slide text:

> [slide 14] Calculating Audit Rates Across Race How do we know who was audited? Data from the IRS. 8839531 - Obtained from partnership between researchers and the IRS. - 📊💡 Collaboration, whether across agencies or industry teams. Often messy! Audited? Not audited? 14

Verdict: ok

## L21_C29 (slides 50)

**Q:** What do common table expressions (CTEs) allow you to do?

**A:** Compose multiple queries: each is defined with `WITH name AS ( SELECT ... )` and the named results can then be listed in the main `FROM` clause.

Slide text:

> [slide 50] Common Table Expression (CTE) Common table expressions (CTEs) allow you to compose multiple queries. 3347702 WITH WITH good_action_movies AS ( table_name1 AS ( SELECT * FROM Title T JOIN Rating R ON T.tconst = R.tconst SELECT ... WHERE genres LIKE '%Action%' AND averageRating > 7 AND numVotes > 5000 ), ), table_name2 AS ( prolific_actors AS ( SELECT N.nconst, primaryName, COUNT(*) as numRoles SELECT ... FROM Name N JOIN Principal P ON N.nconst = P.nconst ) WHERE category = 'actor' SELECT ... GROUP BY N.nconst, primaryName ) FROM SELECT primaryTitle, primaryName, numRoles, ROUND(averageRating) AS rating table_name1, FROM good_action_movies m, prolific_actors a, principal p WHERE p.tconst = m.tconst AND p.nconst = a.nconst table_name2, ... ORDER BY rating DESC, numRoles DESC LIMIT 10 50

Verdict: ok

## L03_C23 (slides 36)

**Q:** What does the Series.unique method return?

**A:** An array of every unique value in a Series.

Slide text:

> [slide 36] .unique() The Series. unique method returns an array of every unique value in a Series. 4291085 babynames[ "Name" ]. unique () 36

Verdict: ok

## L04_C24 (slides 47)

**Q:** What does the index of `babynames.groupby(["Year", "Sex"])[["Count"]].agg("sum")` look like?

**A:** It is multi-indexed: the index has multiple dimensions, with one level per grouping column (Year and Sex).

Slide text:

> [slide 47] Grouping by Multiple Columns We want the total # of babies born of each sex in each year. One way is to group both 2063584 columns of interest: babynames. groupby ([ "Year" , "Sex" ])[[ "Count" ]]. agg ( "sum" ) Note: Resulting DataFrame is multi-indexed. That is, its index has multiple dimensions. … 47 Why [["Count"]] and not ["Count"]? Both will work! ["Count"] returns a Series.

Verdict: outside (slide says the index has multiple dimensions but does not state one level per grouping column)

## L10_C25 (slides 43)

**Q:** How are the optimality conditions for the SLR parameters obtained?

**A:** By setting the derivatives equal to zero; solving the resulting estimating equations gives the best parameter values.

Slide text:

> [slide 43] Estimating Equations To find the best values, we set derivatives equal to zero to obtain the optimality conditions: 1978029 “Equivalent” Estimating equations To find the best , we need to solve the estimating equations on the right. Lots of algebra! No advanced math required. See skipped slides. 43

Verdict: ok

## L04_C11 (slides 23)

**Q:** How can RTP be computed for all names at once instead of one name at a time?

**A:** Define `ratio_to_peak(series)` and let `.agg()` apply it within each name's group: `f_babynames.groupby("Name")[["Year", "Count"]].agg(ratio_to_peak)`.

Slide text:

> [slide 23] Calculating RTP Using .groupby() . groupby () makes it easy to compute the RTP for all names at the same time! 2063584 def ratio_to_peak ( series ): return series. iloc [ -1 ] / max (series) rtp_table = f_babynames. groupby ( "Name" )[[ "Year" , "Count" ]]. agg (ratio_to_peak) 23

Verdict: ok

## L16_C11 (slides 34)

**Q:** As model complexity increases, how does error on the validation set typically change?

**A:** It decreases at first and then increases.

Slide text:

> [slide 34] Updating Our Understanding of Model Complexity 2649291 Typically, as model complexity increases: ● Training error decreases ● Variance increases ● Error on validation set decreases, then increases Our goal: Choose the model complexity that minimizes validation error. Variance: How much our model changes if fit to a new random sample of data. 34

Verdict: ok

## L01_C12 (slides 26)

**Q:** How did the algorithm's targeting produce higher audit rates for Black taxpayers?

**A:** Black taxpayers were more likely to file the kinds of returns targeted by the algorithm, so their audit rates were higher. With better policy the IRS may have recovered a lot more money with smaller racial disparities.

Slide text:

> [slide 26] Identifying a Potential Root Cause Black taxpayers were more likely to file the kinds of returns targeted by the algorithm. 8839531 - Thus, audit rates of Black taxpayers were higher. With better policy, IRS may have recovered a lot more money with smaller racial disparities. There’s a lot more to this story. See research paper and NYTimes article . Come discuss during office hours (i.e., help hours)! 26

Verdict: ok

## L24_C12 (slides 36)

**Q:** How can K-Means be viewed as two optimizers taking turns?

**A:** The first holds the centers fixed and optimizes the colors by assigning every point to its closest center; the second holds the colors fixed and optimizes the centers by moving each center to the average of its assigned points.

Slide text:

> [slide 36] K-Means and Inertia Can think of K-means as a pair of optimizers that take turns: 7062523 1. First optimizer: ○ Hold cluster centers constant, optimize colors. ○ Assign points to closest cluster center. 2. Second optimizer: ○ Hold colors constant, optimize centers. ○ Move center to average of assigned points. Why does the average of the assigned points minimize inertia? Same reason the mean minimizes the sum of squared errors in the constant model! 36

Verdict: ok

## L24_C06 (slides 27)

**Q:** When has K-Means converged?

**A:** Once cluster assignments stop changing, at which point the centers stop moving as well. Convergence is guaranteed except in very odd edge cases.

Slide text:

> [slide 27] K-Means Clustering 7062523 Iteration: 4 Iteration: 5 Above, we see the results after iteration 4 and 5: ● Centers moved slightly between iteration 4 and 5. ● But no points changed color. If we tried iteration 6, the centers won’t move at all. ● Once cluster assignments stop changing, k-means has converged. Convergence is guaranteed, except in very odd edge cases. 27

Verdict: ok

## L11_C22 (slides 57)

**Q:** Why does the SLR residual plot for the dugong data show a pattern?

**A:** Because the scatter plot is non-linear, so the pattern indicates a bad fit; the fix is to linearize the data with a transformation.

Slide text:

> [slide 57] Back to Least Squares Regression with Dugongs Age by Length Residual Plot 3111292 r = 0.83 The scatter plot is non-linear , so the SLR residual plot shows a pattern indicative of a bad fit. To improve the fit, we can linearize the data with a transformation. 57

Verdict: ok
